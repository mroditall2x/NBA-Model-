"""Soft matchup + plus money + model agrees (12/16/26, Deon). TRACKING ONLY: no units, never changes the card.
  python3 soft_plus.py slate/MMDD YYYY-MM-DD   -> slate/MMDD/soft_plus.csv (tonight's matches)
  python3 soft_plus.py grade YYYY-MM-DD        -> soft_plus_log.csv + soft_plus_report.md (needs espn_box.csv)
  python3 soft_plus.py backfill                -> same log for past slates (src = backfill)
A match is an OVER where all three hold:
  soft   = the opponent is a top-10 softest defense for that stat AND his position (dvp files; combos = average rank of their parts, 10 or less)
  plus   = the Over pays +100 to +125 (2.00x to 2.25x) at the median book price
  model  = the model gives the Over more than 50%
Stats: points, rebounds, assists, threes, combos, and steals / blocks (odds pulled from 12/17, so no backfill for those two).
For steals and blocks, soft = the opponent gives up the most of them to his position (turnovers / blocked shots).
plus the usual filters: model and market minutes within 4, no 'new team' / 'small sample' / 'unclear minutes' flag.
best = the one with the highest model chance per player (use this for the record: props on one player move together)."""
import sys, os, json, glob, datetime as dt
import numpy as np, pandas as pd
from slate_names import norm

LOG, REP = 'soft_plus_log.csv', 'soft_plus_report.md'
PARTS = {'PTS': ['PTS'], 'REB': ['REB'], 'AST': ['AST'], 'RA': ['REB', 'AST'], 'PR': ['PTS', 'REB'], 'PA': ['PTS', 'AST'], 'PRA': ['PTS', 'REB', 'AST'], '3PM': ['3PM'], 'STL': ['STL'], 'BLK': ['BLK'], 'Stl+Blk': ['STL', 'BLK']}
FN = {'PTS': 'pts', 'REB': 'reb', 'AST': 'ast', '3PM': 'fg3m', 'STL': 'stl', 'BLK': 'blk'}
COLS = ['game', 'team', 'opp', 'player', 'pos', 'stat', 'line', 'price', 'model', 'matchup_rank', 'mean', 'min', 'best']


def positions():
    """player key -> G / F / C: box scores when present, else the saved reb_ast_check files"""
    pos = {}
    for f in sorted(glob.glob('slate/*/reb_ast_check.csv')):
        try: pos.update({norm(str(r.player)): r.pos for r in pd.read_csv(f).itertuples() if isinstance(r.pos, str)})
        except Exception: pass
    f = f"{os.environ.get('NBA_DATA', 'repo/nba')}/player_box/parquet/player_box_2027.parquet"
    if os.path.exists(f):
        b = pd.read_parquet(f, columns=['athlete_display_name', 'athlete_position_abbreviation'])
        for n, p in b.dropna().drop_duplicates('athlete_display_name', keep='last').itertuples(index=False): pos[norm(str(n))] = 'G' if p in ('PG', 'SG', 'G') else 'C' if p == 'C' else 'F'
    return pos


def find(D, pos):
    f = f'{D}/board_all.csv'
    if not os.path.exists(f): return pd.DataFrame(columns=COLS)
    B = pd.read_csv(f)
    if not {'o', 'side', 'model', 'gap'} <= set(B.columns): return pd.DataFrame(columns=COLS)
    rk = {}
    for s, fn in FN.items():
        if not os.path.exists(f'{D}/dvp_{fn}.csv'): continue
        v = pd.read_csv(f'{D}/dvp_{fn}.csv'); v['rk'] = v.groupby('pos').dvp.rank(ascending=False)
        rk.update({(s, r.opponent_team_abbreviation, r.pos): r.rk for r in v.itertuples()})
    fl = B['flags'].fillna('').astype(str) if 'flags' in B else pd.Series('', index=B.index)
    B = B[(B.gap.abs() <= 4) & ~fl.str.contains('new team|small|unclear') & B.stat.isin(PARTS)]; rows = []
    for r in B.itertuples():
        o = pd.to_numeric(r.o, errors='coerce'); p = float(r.model) if r.side == 'More' else 1 - float(r.model); t = str(r.game).split('@')
        if not (100 <= o <= 125) or p <= 0.5 or r.team not in t: continue
        opp = t[1] if t[0] == r.team else t[0]; q = pos.get(norm(str(r.player))); m = np.mean([rk.get((s, opp, q), np.nan) for s in PARTS[r.stat]])
        if m <= 10: rows.append(dict(game=r.game, team=r.team, opp=opp, player=r.player, pos=q, stat=r.stat, line=r.line, price=int(o), model=round(p, 3), matchup_rank=round(m, 1), mean=r.mean, min=getattr(r, 'min', np.nan)))
    X = pd.DataFrame(rows, columns=COLS[:-1])
    if len(X): X = X.sort_values('model', ascending=False).drop_duplicates(['player', 'stat', 'line'])
    X['best'] = ~X.duplicated('player'); return X


def grade(X, D, DATE, src):
    f = f'{D}/espn_box.csv'
    if not len(X) or not os.path.exists(f): return pd.DataFrame()
    A = pd.read_csv(f); A = A[A.minutes > 0].assign(k=lambda z: z.player.map(norm)).drop_duplicates('k').set_index('k'); rows = []
    for r in X.itertuples():
        k = norm(str(r.player))
        if k not in A.index: continue
        v = float(A.loc[k, PARTS[r.stat]].sum()); res = 'Push' if v == r.line else 'Win' if v > r.line else 'Loss'
        rows.append(dict(date=DATE, src=src, **{c: getattr(r, c) for c in COLS}, actual=v, result=res, units={'Win': round(r.price / 100, 3), 'Loss': -1.0, 'Push': 0.0}[res]))
    return pd.DataFrame(rows)


def save(new, dates):
    old = pd.read_csv(LOG) if os.path.exists(LOG) else pd.DataFrame()
    if len(old): old = old[~old.date.isin(dates)]
    G = pd.concat([x for x in (old, new) if len(x)]) if len(old) or len(new) else new
    if not len(G): return
    G = G.sort_values(['date', 'game', 'player', 'stat']); G.to_csv(LOG, index=False); report(G)


def report(G):
    def row(n, x):
        w, l = (x.result == 'Win').sum(), (x.result == 'Loss').sum()
        return f'| {n} | {w}-{l} | {100 * w / max(1, w + l):.1f}% | {x.units.sum():+.1f} | {100 * x.units.sum() / max(1, w + l):+.1f}% |'
    out = ['# Soft matchup + plus money + model agrees (Overs)', '', '_Built by `soft_plus.py`. Tracking only, no units. Flat 1u at the median book price, which Kalshi / Novig may not match._', '']
    for src, t in (('live', 'Live (from 12/16/26)'), ('backfill', 'Backfill (past slates; the idea was picked after looking at these)')):
        d = G[G.src == src]
        if not len(d): continue
        b = d[d.best.astype(str) == 'True']
        out += [f'## {t}', '', f'{d.date.nunique()} nights with a match', '', '| group | record | win % | units | ROI |', '|---|---|---|---|---|', row('**one per player (the record)**', b), row('all matches', d)] + [row(s, x) for s, x in d.groupby('stat')] + ['']
    open(REP, 'w').write('\n'.join(out) + '\n')


if __name__ == '__main__':
    if sys.argv[1] == 'grade':
        DATE = sys.argv[2]; D = f'slate/{DATE[5:7]}{DATE[8:10]}'
        if os.path.exists(f'{D}/soft_plus.csv'): save(grade(pd.read_csv(f'{D}/soft_plus.csv'), D, DATE, 'live'), {DATE})
    elif sys.argv[1] == 'backfill':
        pos = positions(); live = set(pd.read_csv(LOG).query("src == 'live'").date) if os.path.exists(LOG) else set(); R = []
        for f in sorted(glob.glob('slate/1[012]*/board_all.csv')):
            D = os.path.dirname(f); DATE = f'2026-{D[-4:-2]}-{D[-2:]}'
            if DATE not in live: R.append(grade(find(D, pos), D, DATE, 'backfill'))
        R = pd.concat([r for r in R if len(r)]); save(R, set(R.date))
    else:
        D = sys.argv[1]; X = find(D, positions()); f = f'{D}/soft_plus.csv'
        try: st = {f"{g['away']}@{g['home']}" for g in json.load(open(f'{D}/lines.json'))['games'] if dt.datetime.fromisoformat(g['commence'].replace('Z', '+00:00')) < dt.datetime.now(dt.timezone.utc)}
        except Exception: st = set()
        X = X[~X.game.isin(st)]
        if st and os.path.exists(f):      # games already tipped keep the matches posted before tip
            o = pd.read_csv(f); X = pd.concat([x for x in (o[o.game.isin(st)], X) if len(x)]) if len(o) or len(X) else X
        X.to_csv(f, index=False); print(X.to_string(index=False) if len(X) else 'no soft matchup + plus money + model match tonight')
