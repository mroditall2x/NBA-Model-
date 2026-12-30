"""python3 pretip_backfill.py [MMDD ...]  -> slate/MMDD/lines_pretip.json + games_pretip.csv from git history (12/30/26).

Runs after tip pulled IN-GAME lines into lines.json / games.csv (12/29: DAL -20.25, IND +9.5, ORL@CHA total 182.5),
and ats_grade.py graded the model's spread / total leans against them. For each game this takes the last committed
version of lines.json and games.csv from BEFORE that game's tip. Needs full git history (run locally, not in the
shallow Actions checkout). From 12/30 fetch_lines.py writes lines_pretip.json itself on every pull."""
import sys, os, json, glob, io, subprocess, datetime as dt
import pandas as pd


def sh(*a): return subprocess.run(a, capture_output=True, text=True).stdout


def commits(path):
    out = []
    for l in sh('git', 'log', '--format=%H|%cI', '--', path).split('\n'):
        if l: h, t = l.split('|'); out.append((h, dt.datetime.fromisoformat(t)))
    return sorted(out, key=lambda x: x[1])


def backfill(D):
    if not os.path.exists(f'{D}/lines.json'): return None
    tips = {}
    for h, t in commits(f'{D}/lines.json'):
        try: games = json.loads(sh('git', 'show', f'{h}:{D}/lines.json'))['games']
        except Exception: continue
        for g in games:
            try: c = dt.datetime.fromisoformat(g['commence'].replace('Z', '+00:00'))
            except Exception: continue
            k = f"{g['away']}@{g['home']}"
            if t < c and g.get('home_spread') is not None: tips[k] = (g, c)     # latest version committed before tip
    if not tips: return None
    json.dump({'games': [g for g, _ in tips.values()]}, open(f'{D}/lines_pretip.json', 'w'), indent=1)
    rows = {}
    for h, t in commits(f'{D}/games.csv'):
        try: G = pd.read_csv(io.StringIO(sh('git', 'show', f'{h}:{D}/games.csv')))
        except Exception: continue
        for _, r in G.iterrows():
            if r['game'] in tips and t < tips[r['game']][1]: rows[r['game']] = r
    if rows: pd.DataFrame(list(rows.values())).to_csv(f'{D}/games_pretip.csv', index=False)
    return len(tips), len(rows)


if __name__ == '__main__':
    ds = [f'slate/{m}' for m in sys.argv[1:]] or sorted(glob.glob('slate/[01]*'))
    for D in ds:
        print(D, backfill(D))
