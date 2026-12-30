"""Pull NBA lines from The Odds API into the slate format the model uses.
  python3 fetch_lines.py YYYY-MM-DD [--props-teams HOU,BOS [--merge-props] | --props-all] [--snap]
Writes slate/MMDD/lines.json (consensus spread/total/ML per game), props_p1.txt + pp_compact.json (player props),
odds_raw.json (everything pulled, for line-movement history). --snap also saves *.open copies for line_moves.py.
Credits: game lines ~3 per pull (all games) + ~3 for Pinnacle (12/3); props = markets x regions per game (~24 since 12/16: steals + blocks added). 30k plan since 11/06: props_teams.json default = ALL.
Key comes from env ODDS_API_KEY (GitHub secret) - never hard-code it."""
import os, sys, json, statistics, urllib.request, shutil, datetime as dt
from zoneinfo import ZoneInfo

KEY = os.environ.get('ODDS_API_KEY') or sys.exit('ODDS_API_KEY not set')
BASE = 'https://api.the-odds-api.com/v4/sports/basketball_nba'
DATE = sys.argv[1]; D = f'slate/{DATE[5:7]}{DATE[8:10]}'; os.makedirs(D, exist_ok=True)
args = sys.argv[2:]
PROPS_ALL = '--props-all' in args
MERGE = '--merge-props' in args      # refresh only these teams' games, keep every other game's props and lines
_pt = json.load(open('props_teams.json')) if os.path.exists('props_teams.json') else {}   # per-date override, e.g. {"2026-11-01": "BOS,GS"}
PROPS_TEAMS = set(args[args.index('--props-teams') + 1].split(',')) if '--props-teams' in args else set((_pt.get(DATE) or _pt.get('default') or os.environ.get('PROPS_TEAMS', 'HOU')).split(','))
PROPS_ALL = PROPS_ALL or ('--props-teams' not in args and 'ALL' in PROPS_TEAMS)   # 'ALL' (per-date or 'default' in props_teams.json) = every game
ABB = {'Dallas Mavericks': 'DAL', 'Minnesota Timberwolves': 'MIN', 'San Antonio Spurs': 'SA', 'Denver Nuggets': 'DEN', 'Golden State Warriors': 'GS',
       'Los Angeles Clippers': 'LAC', 'LA Clippers': 'LAC', 'Los Angeles Lakers': 'LAL', 'Boston Celtics': 'BOS', 'Brooklyn Nets': 'BKN',
       'Cleveland Cavaliers': 'CLE', 'Miami Heat': 'MIA', 'New York Knicks': 'NY', 'Philadelphia 76ers': 'PHI', 'Washington Wizards': 'WSH',
       'New Orleans Pelicans': 'NO', 'Phoenix Suns': 'PHX', 'Sacramento Kings': 'SAC', 'Utah Jazz': 'UTAH', 'Houston Rockets': 'HOU',
       'Chicago Bulls': 'CHI', 'Oklahoma City Thunder': 'OKC', 'Atlanta Hawks': 'ATL', 'Charlotte Hornets': 'CHA', 'Indiana Pacers': 'IND',
       'Orlando Magic': 'ORL', 'Milwaukee Bucks': 'MIL', 'Portland Trail Blazers': 'POR', 'Memphis Grizzlies': 'MEM', 'Toronto Raptors': 'TOR',
       'Detroit Pistons': 'DET'}
PROP = {'player_points': ('PTS', 'Points'), 'player_rebounds': ('REB', 'Rebounds'), 'player_assists': ('AST', 'Assists'),
        'player_points_rebounds_assists': ('PRA', 'Pts + Reb + Ast'), 'player_points_assists': ('PA', 'Points + Assists'),
        'player_points_rebounds': ('PR', 'Points + Rebounds'), 'player_rebounds_assists': ('RA', 'Rebounds + Assists'),
        'player_threes': ('3PM', 'Three Pointers'), 'player_points_alternate': ('PTS_ALT', 'Points Alt'),
        'player_steals': ('STL', 'Steals'), 'player_blocks': ('BLK', 'Blocks'),          # 12/16: for soft_plus.py tracking; kept off the card
        'player_first_basket': ('FB', 'First Basket')}
DFS = {'prizepicks', 'underdog'}

def get(url):
    with urllib.request.urlopen(url, timeout=60) as r:
        print('credits left:', r.headers.get('x-requests-remaining'), '| used this call:', r.headers.get('x-requests-last'))
        return json.load(r)

def imp(o): return -o / (-o + 100) if o < 0 else 100 / (o + 100)
def med(x): return statistics.median(x) if x else None

ct = ZoneInfo('America/Chicago')
# no NBA games that day -> don't spend credits (free check against the schedule file / ESPN scoreboard)
try:
    import pandas as _pd
    _s = _pd.read_parquet(f"{os.environ.get('NBA_DATA', 'repo/nba')}/schedules/parquet/nba_schedule_2027.parquet", columns=['date'])
    _n = (_pd.to_datetime(_s['date'], utc=True).dt.tz_convert('America/Chicago').dt.date.astype(str) == DATE).sum()
except Exception:
    try:
        _j = json.load(urllib.request.urlopen(urllib.request.Request(f"https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates={DATE.replace('-', '')}", headers={'User-Agent': 'Mozilla/5.0'}), timeout=30))
        _n = len(_j.get('events', []))
    except Exception: _n = 1   # can't tell -> pull as usual
if _n == 0: print(f'no NBA games on {DATE} - skipping the odds pull (0 credits)'); sys.exit(0)
games = get(f'{BASE}/odds?apiKey={KEY}&regions=us&markets=h2h,spreads,totals&oddsFormat=american')
games = [g for g in games if dt.datetime.fromisoformat(g['commence_time'].replace('Z', '+00:00')).astimezone(ct).date().isoformat() == DATE]
raw = {'pulled_at': dt.datetime.now(ct).isoformat(), 'games': games, 'props': {}}
try:   # 12/3: Pinnacle (sharpest book, EU region) for sharp_ev.py - bookmakers= costs the same as 1 region (~3 credits)
    # 12/19 (Deon): + Kalshi and Novig (Odds API region us_ex), the apps he bets full games on. Up to 10 bookmakers
    # count as one region, so this costs the same ~3 credits as Pinnacle alone. Saved in raw['sharp'] next to Pinnacle.
    _ids = {g['id'] for g in games}
    try:
        raw['sharp'] = [g for g in get(f'{BASE}/odds?apiKey={KEY}&bookmakers=pinnacle,kalshi,novig&markets=h2h,spreads,totals&oddsFormat=american') if g['id'] in _ids]
    except Exception as e:   # exchanges refused -> keep Pinnacle as before
        print('Kalshi/Novig not served, Pinnacle only:', e)
        raw['sharp'] = [g for g in get(f'{BASE}/odds?apiKey={KEY}&bookmakers=pinnacle&markets=h2h,spreads,totals&oddsFormat=american') if g['id'] in _ids]
    _cnt = {}
    for _g in raw['sharp']:
        for _b in _g['bookmakers']: _cnt[_b['key']] = _cnt.get(_b['key'], 0) + 1
    print('sharp/app game lines:', _cnt or 'none')
except Exception as e: print('Pinnacle/Kalshi/Novig pull failed (sharp_ev uses Circa only):', e)
_apps = {}   # game id -> {kalshi|novig: {'spread': [home pt, home price, away price], 'total': [pt, over, under], 'ml': [home, away]}}
for _g in raw.get('sharp', []):
    for _b in _g['bookmakers']:
        if _b['key'] not in ('kalshi', 'novig'): continue
        _d = {}
        for _m in _b['markets']:
            _oc = {o['name']: o for o in _m['outcomes']}
            if _m['key'] == 'spreads' and _g['home_team'] in _oc and _g['away_team'] in _oc:
                _d['spread'] = [_oc[_g['home_team']].get('point'), _oc[_g['home_team']]['price'], _oc[_g['away_team']]['price']]
            if _m['key'] == 'totals' and 'Over' in _oc and 'Under' in _oc:
                _d['total'] = [_oc['Over'].get('point'), _oc['Over']['price'], _oc['Under']['price']]
            if _m['key'] == 'h2h' and _g['home_team'] in _oc and _g['away_team'] in _oc:
                _d['ml'] = [_oc[_g['home_team']]['price'], _oc[_g['away_team']]['price']]
        if _d: _apps.setdefault(_g['id'], {})[_b['key']] = _d
out = []
for g in games:
    home, away = ABB.get(g['home_team'], g['home_team']), ABB.get(g['away_team'], g['away_team'])
    sp, so, tot, to, mlh, mla = [], [], [], [], [], []
    for b in g['bookmakers']:
        for m in b['markets']:
            oc = {o['name']: o for o in m['outcomes']}
            if m['key'] == 'spreads' and g['home_team'] in oc:
                sp.append(oc[g['home_team']]['point']); so.append((oc[g['home_team']]['price'], oc[g['away_team']]['price']))
            if m['key'] == 'totals' and 'Over' in oc:
                tot.append(oc['Over']['point']); to.append((oc['Over']['price'], oc['Under']['price']))
            if m['key'] == 'h2h' and g['home_team'] in oc:
                mlh.append(oc[g['home_team']]['price']); mla.append(oc[g['away_team']]['price'])
    if not sp or not tot or not mlh or not mla: continue   # skip games already live / missing a market
    hs, t = med(sp), med(tot)
    so_m = [x for x, s in zip(so, sp) if s == hs] or so; to_m = [x for x, s in zip(to, tot) if s == t] or to
    out.append(dict(away=away, home=home, id=g['id'], commence=g['commence_time'], home_spread=hs,
                    spread_odds=[round(med([a for a, _ in so_m])), round(med([b for _, b in so_m]))], ml_home=round(med(mlh)), ml_away=round(med(mla)),
                    total=t, total_odds=[round(med([a for a, _ in to_m])), round(med([b for _, b in to_m]))],
                    apps=_apps.get(g['id'], {})))
if MERGE and os.path.exists(f'{D}/lines.json'):      # finished games drop off the feed; keep them so their picks stay locked and graded
    have = {(g['away'], g['home']) for g in out}
    out += [g for g in json.load(open(f'{D}/lines.json'))['games'] if (g['away'], g['home']) not in have]
json.dump({'games': out}, open(f'{D}/lines.json', 'w'), indent=1)
print(f'{len(out)} games ->', f'{D}/lines.json')
# 12/30 Deon: after tip the feed sends IN-GAME lines (12/29: DAL -20.25, ORL@CHA total 182.5) and the spread / total grading
#  used them. lines_pretip.json keeps each game's last line pulled BEFORE its tip; ats_grade.py and upset_watch.py grade from it.
try:
    import datetime as _dtp
    _now = _dtp.datetime.now(_dtp.timezone.utc)
    _pt = {f"{g['away']}@{g['home']}": g for g in json.load(open(f'{D}/lines_pretip.json'))['games']} if os.path.exists(f'{D}/lines_pretip.json') else {}
    for g in out:
        if _dtp.datetime.fromisoformat(g['commence'].replace('Z', '+00:00')) > _now: _pt[f"{g['away']}@{g['home']}"] = g
    json.dump({'games': list(_pt.values())}, open(f'{D}/lines_pretip.json', 'w'), indent=1)
except Exception as _e: print('lines_pretip skipped:', _e)

# 12/13 free-plan mode: props_teams.json "AUTO" = Rockets + the 2 games most likely to have soft prop lines, ~50 credits/pull.
# Edge pick (free data only): minutes vacated by Out/Doubtful rotation players (books are slowest on role changes, and
# the minutes fixes target exactly that), games with a spread over 12 skipped (blowout = minutes guess). Chosen once per
# day (props_games.json) so every later pull and injury refresh stays on the same games; the 11:00 snapshot skips props.
_auto_src = (_pt.get(DATE) or _pt.get('default') or '').split(',')
if 'AUTO' in _auto_src and '--props-all' not in args:
    _pg = f'{D}/props_games.json'
    if os.path.exists(_pg): _ch = json.load(open(_pg))
    else:
        from slate_names import norm as _n
        _out = {}
        try:
            _j = json.load(urllib.request.urlopen(urllib.request.Request('https://site.api.espn.com/apis/site/v2/sports/basketball/nba/injuries', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30))
            for _t in _j.get('injuries', []):
                _tm = ABB.get(_t.get('displayName'), _t.get('displayName'))
                for _i in _t.get('injuries', []):
                    if _i.get('status') in ('Out', 'Doubtful'): _out.setdefault(_tm, []).append(_i['athlete']['displayName'])
        except Exception as e: print('ESPN injuries unavailable for AUTO pick:', e)
        try:
            import pandas as _pd
            _pb = _pd.read_parquet(f"{os.environ.get('NBA_DATA', 'repo/nba')}/player_box/parquet/player_box_2027.parquet")
            _pb['m'] = _pd.to_numeric(_pb.minutes, errors='coerce'); _pb = _pb[_pb.m > 0]
            _smin = {_n(k): v for k, v in _pb.groupby('athlete_display_name').m.mean().items()}
        except Exception as e: print('season minutes unavailable for AUTO pick:', e); _smin = {}
        _sc = []
        for g in out:
            gk = f"{g['away']}@{g['home']}"
            who = [(p, round(_smin.get(_n(p), 0), 1)) for t in (g['away'], g['home']) for p in _out.get(t, []) if _smin.get(_n(p), 0) >= 15]
            _sc.append(dict(game=gk, vacated_min=round(sum(m for _, m in who), 1), spread=g['home_spread'], out=who, hou='HOU' in (g['away'], g['home'])))
        _h = [x for x in _sc if x['hou']]
        _rest = sorted([x for x in _sc if not x['hou'] and abs(x['spread'] or 0) <= 12], key=lambda x: (-x['vacated_min'], abs(x['spread'] or 0)))
        _ch = {'games': [x['game'] for x in (_h + _rest)[:3]], 'why': (_h + _rest)[:3], 'all': _sc}
        json.dump(_ch, open(_pg, 'w'), indent=1)
    _tms = {t for gk in _ch['games'] for t in gk.split('@')}
    PROPS_ALL = False
    PROPS_TEAMS = (PROPS_TEAMS & _tms) if '--props-teams' in args else _tms
    if '--snap' in args and '--props-teams' not in args: PROPS_TEAMS = set()   # opening snapshot: game lines only
    print('AUTO props games:', ', '.join(_ch['games']) if PROPS_TEAMS else '(none this pull)')

props_txt, compact, alt_rows, fb, ddo = [], [], [], {}, {}
# 12/19 (Deon): Kalshi / Novig props (Odds API region us_ex) on ONE pull a day: the first props pull at or after
# 12:00 Central. +1 region = +50% on that pull only (~30-50 credits). Never used for the consensus line; saved to
# slate/MMDD/app_props.csv for comparing his apps' prices with the books.
EXCH = {'kalshi', 'novig'}
_xmark = f'{D}/app_props.done'
_xprops = dt.datetime.now(ct).hour >= 12 and not os.path.exists(_xmark)
_xrows = []
for g in out:
    if not (PROPS_ALL or {g['home'], g['away']} & PROPS_TEAMS): continue
    gk = f"{g['away']}@{g['home']}"
    ev = get(f"{BASE}/events/{g['id']}/odds?apiKey={KEY}&regions=us,us_dfs{',us_ex' if _xprops else ''}&markets={','.join(PROP)}&oddsFormat=american")
    raw['props'][gk] = ev
    for b in ev.get('bookmakers', []):
        if b['key'] not in EXCH: continue
        for m in b['markets']:
            _p = {}
            for o in m['outcomes']:
                if o.get('description') and o.get('point') is not None:
                    _p.setdefault((o['description'], o['point']), {})[o['name']] = o['price']
            for (pl, L), pr in _p.items():
                _xrows.append([gk, pl, PROP.get(m['key'], (m['key'],))[0], L, b['key'], pr.get('Over'), pr.get('Under'), raw['pulled_at']])
    ev = dict(ev, bookmakers=[b for b in ev.get('bookmakers', []) if b['key'] not in EXCH])   # consensus below: books + DFS only
    lines = {}   # (player, market) -> {line: [(over, under)], 'dfs': [lines]}
    for b in ev.get('bookmakers', []):
        for m in b['markets']:
            for o in m['outcomes']:
                key = (o.get('description'), m['key']); L = o.get('point')
                if key[0] is None or L is None: continue
                d = lines.setdefault(key, {'book': {}, 'dfs': set()})
                if b['key'] in DFS: d['dfs'].add(L); continue
                if abs(o['price']) >= 100: d['book'].setdefault(L, {}).setdefault(b['key'], {})[o['name']] = o['price']
    alts = []
    for b in ev.get('bookmakers', []):
        for m in b['markets']:
            if m['key'] == 'player_points_alternate':
                alts += [[gk, o.get('description'), o.get('point'), o['price'], b['key']] for o in m['outcomes'] if o.get('name') == 'Over' and o.get('point') is not None]
    best = {}
    for gk_, pl, L, pr, bk in alts:
        k = (pl, L)
        if k not in best or pr > best[k][3]: best[k] = [gk_, pl, L, pr, bk]
    alt_rows.extend(best.values())
    fbp = {}   # first basket: median 'Yes' price across books per player
    for b in ev.get('bookmakers', []):
        for m in b['markets']:
            if m['key'] == 'player_first_basket':
                for o in m['outcomes']:
                    pl = o.get('description') or o.get('name')
                    if o.get('name') in ('Yes', pl) and o['price'] >= 100: fbp.setdefault(pl, []).append(o['price'])
    if fbp: fb[gk] = [[pl, round(med(v))] for pl, v in fbp.items()]
    # 12/23 (Deon: double-doubles at a fair price, not always a premium): 'Yes' prices for double / triple-double, best book
    #  per player, for dd.py. Own call (us region only, ~2 credits a game) so a feed problem never breaks the main props pull.
    try:
        dq = get(f"{BASE}/events/{g['id']}/odds?apiKey={KEY}&regions=us&markets=player_double_double,player_triple_double&oddsFormat=american")
        for b in dq.get('bookmakers', []):
            for m in b['markets']:
                for o in m['outcomes']:
                    pl = o.get('description') or ''
                    if o.get('name') != 'Yes' or not pl: continue
                    k = (gk, pl, 'DD' if m['key'] == 'player_double_double' else 'TD')
                    if k not in ddo or o['price'] > ddo[k][3]: ddo[k] = [*k, o['price'], b['key']]
    except Exception as e: print('double-double odds skipped:', e)
    for (player, mk), d in lines.items():
        if mk in ('player_points_alternate', 'player_first_basket'): continue
        code, label = PROP[mk]
        pairs = {L: [(v['Over'], v['Under']) for v in books.values() if 'Over' in v and 'Under' in v] for L, books in d['book'].items()}
        pairs = {L: p for L, p in pairs.items() if p}
        pp = min(d['dfs'], key=lambda x: abs(x - (med(list(pairs)) or x))) if d['dfs'] else ''
        if pairs:   # main line = the one most books hang, ties -> closest to even
            L = max(pairs, key=lambda l: (len(pairs[l]), -abs(med([imp(a) - imp(b) for a, b in pairs[l]]))))
            o_, u_ = round(med([a for a, _ in pairs[L]])), round(med([b for _, b in pairs[L]]))
            if code not in ('3PM', 'STL', 'BLK'): props_txt.append(f'{gk}|{player}|{code}|{L}|{o_}|{u_}')
            compact.append([gk, player, label, str(L), str(o_), str(u_), str(pp), '', ''])
        elif pp != '':
            compact.append([gk, player, label, str(pp), '-119', '-119', str(pp), '', ''])
if _xprops and raw['props']:
    import csv
    with open(f'{D}/app_props.csv', 'w', newline='') as _f:
        csv.writer(_f).writerows([['game', 'player', 'stat', 'line', 'app', 'over', 'under', 'pulled_at']] + _xrows)
    open(_xmark, 'w').write(raw['pulled_at'])
    print(f'Kalshi/Novig props: {len(_xrows)} lines -> {D}/app_props.csv')
if not raw['props']: print('game lines only - keeping the props already pulled')
else:
  if MERGE:
    hit = set(raw['props'])
    if os.path.exists(f'{D}/props_p1.txt'): props_txt = [l for l in open(f'{D}/props_p1.txt').read().splitlines() if l and l.split('|')[0] not in hit] + props_txt
    if os.path.exists(f'{D}/pp_compact.json'): compact = [r for r in json.load(open(f'{D}/pp_compact.json')) if r[0] not in hit] + compact
    if os.path.exists(f'{D}/pts_alt.json'): alt_rows = [r for r in json.load(open(f'{D}/pts_alt.json')) if r[0] not in hit] + alt_rows
    if os.path.exists(f'{D}/fb_odds.json'): fb = {**json.load(open(f'{D}/fb_odds.json')), **fb}
  open(f'{D}/props_p1.txt', 'w').write('\n'.join(props_txt) + '\n')
  json.dump(compact, open(f'{D}/pp_compact.json', 'w'))
  json.dump(alt_rows, open(f'{D}/pts_alt.json', 'w'))
  if fb: json.dump(fb, open(f'{D}/fb_odds.json', 'w'))   # best Over price per points milestone (for boom.py)
  if ddo or os.path.exists(f'{D}/dd_odds.json'):   # 12/23: best 'Yes' price per player for double / triple-double (dd.py)
    _dd = [r for r in (json.load(open(f'{D}/dd_odds.json')) if os.path.exists(f'{D}/dd_odds.json') else []) if r[0] not in hit] if MERGE else []
    json.dump(_dd + list(ddo.values()), open(f'{D}/dd_odds.json', 'w'))
json.dump(raw, open(f'{D}/odds_raw_{dt.datetime.now(ct):%H%M}.json', 'w'))
try:
    import subprocess; subprocess.run([sys.executable, 'sharp_ev.py', DATE], timeout=120)   # sharp-book EV+ (tracking)
except Exception as e: print('sharp_ev skipped:', e)
print(len(props_txt), 'prop lines ->', f'{D}/props_p1.txt')
if '--snap' in args:
    for f in ('lines.json', 'props_p1.txt'): shutil.copy(f'{D}/{f}', f'{D}/{f}.open')
    print('opening snapshot saved')
