"""Line history (12/19, Deon: "be ahead of the lines").

  python3 line_history.py build      -> research/lines/history.csv.gz: every saved odds snapshot stacked
                                        (date, pull time, game, tip time, market, player, book, side, point, price)
Every slate/MMDD/odds_raw_HHMM.json pull is one row set; main markets only (no alternates / first basket).
Books: sportsbooks, Pinnacle (games, from 'sharp'), and the DFS apps the feed carries (prizepicks, underdog, ...).
"""
import json, glob, os, sys, gzip
import pandas as pd

OUT = 'research/lines/history.csv.gz'
DFS = {'prizepicks', 'underdog', 'dabble_us_dfs', 'parlayplay', 'pick6', 'betr_us_dfs'}
PROP = {'player_points': 'PTS', 'player_rebounds': 'REB', 'player_assists': 'AST', 'player_threes': '3PM',
        'player_points_rebounds_assists': 'PRA', 'player_points_rebounds': 'PR', 'player_points_assists': 'PA',
        'player_rebounds_assists': 'RA', 'player_steals': 'STL', 'player_blocks': 'BLK'}
def team_map():
    # build full-name -> abbreviation from lines.json files (away/home + id) and odds_raw games
    m = {}
    for f in glob.glob('slate/[0-9][0-9][0-9][0-9]/lines.json'):
        try:
            L = json.load(open(f))['games']
        except Exception:
            continue
        ids = {g['id']: g for g in L if 'id' in g}
        for r in glob.glob(os.path.join(os.path.dirname(f), 'odds_raw_*.json')):
            try:
                for g in json.load(open(r)).get('games', []):
                    if g['id'] in ids:
                        m[g['home_team']] = ids[g['id']]['home']; m[g['away_team']] = ids[g['id']]['away']
            except Exception:
                pass
            break
    return m


def rows_from(f, TM):
    try:
        j = json.load(open(f))
    except Exception:
        return []
    md = f.split('/')[1]
    pulled = j.get('pulled_at', '')
    out = []

    def gk(e):
        return f"{TM.get(e['away_team'], e['away_team'])}@{TM.get(e['home_team'], e['home_team'])}"

    for src, events in (('games', j.get('games', [])), ('sharp', j.get('sharp', []))):
        for e in events or []:
            g = gk(e)
            for b in e.get('bookmakers', []):
                for m in b.get('markets', []):
                    if m['key'] not in ('spreads', 'totals', 'h2h'): continue
                    for o in m['outcomes']:
                        side = o['name']
                        if m['key'] != 'totals':
                            side = 'home' if o['name'] == e['home_team'] else 'away'
                        out.append((md, pulled, g, e.get('commence_time'), m['key'], '', b['key'], side, o.get('point'), o.get('price'), b.get('last_update')))
    for g, e in (j.get('props') or {}).items():
        for b in e.get('bookmakers', []):
            for m in b.get('markets', []):
                st = PROP.get(m['key'])
                if not st: continue
                for o in m['outcomes']:
                    out.append((md, pulled, g, e.get('commence_time'), st, o.get('description', ''), b['key'], o['name'], o.get('point'), o.get('price'), b.get('last_update')))
    return out


def build():
    TM = team_map()
    R = []
    files = sorted(glob.glob('slate/[0-9][0-9][0-9][0-9]/odds_raw_*.json'))
    for f in files:
        R += rows_from(f, TM)
    H = pd.DataFrame(R, columns=['md', 'pulled_at', 'game', 'tip', 'market', 'player', 'book', 'side', 'point', 'price', 'book_update'])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    H.to_csv(OUT, index=False, compression='gzip')
    print(len(files), 'snapshots ->', len(H), 'rows', OUT)
    return H


if __name__ == '__main__':
    if sys.argv[1:] == ['build']:
        build()
