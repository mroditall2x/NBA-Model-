"""python3 main_out.py slate/MMDD YYYY-MM-DD  -> slate/MMDD/main_out.csv
With / without splits for EVERY main starter who is out (or questionable) tonight, all teams (12/16/26, Deon).
without_star.py covers one true star per team (20+ pts or 6+ ast) and feeds the card. This file is wider and INFORMATION ONLY:
  main starter = 3+ games this season, 24+ min a game, started at least half of them.
Same method as without_star.py: same team, this season + last, only games before DATE, 5+ games with and 3+ without.
Teammates who are out tonight are left out. Never changes the card, projections or any rule."""
import os, sys, json
import numpy as np, pandas as pd
import without_star as ws
from slate_names import norm

MIN_MIN, START = 24, 0.5


def mains(P_all, date, names):
    """(team, key, name) of main starters among `names`"""
    P = P_all[P_all.date < date]; cur = P[P.season == P.season.max()].sort_values('date')
    now = cur.groupby('k').team.last()
    a = cur.groupby(['team', 'k']).agg(g=('min', 'size'), m=('min', 'mean'), s=('starter', 'mean'), p=('PTS', 'mean'), u=('usg', 'mean'), name=('name', 'last')).reset_index()
    a = a[a.k.isin(names) & (a.g >= 3) & (a.m >= MIN_MIN) & (a.s >= START)]
    return a[[now[k] == t for k, t in zip(a.k, a.team)]] if len(a) else a


def split(P_all, date, s, skip):
    """one absent starter -> one row per teammate"""
    P = P_all[P_all.date < date]; cur = P[P.season == P.season.max()]; now = cur.sort_values('date').groupby('k').team.last()
    mine = P[P.k == s.k]; st = mine[mine.team == s.team]; G = P[(P.team == s.team) & P.season.isin(st.season.unique())]
    for y in st.season.unique():      # traded mid-season: only his time on this team
        o, q = mine[(mine.season == y) & (mine.team != s.team)].date, st[st.season == y].date
        if len(o): G = G[~((G.season == y) & ((G.date <= o.max()) if o.max() < q.min() else (G.date >= o.min())))]
    rows = []
    for k in now[now == s.team].index:
        if k in skip or k == s.k: continue
        x = G[G.k == k]; w = x[x.game_id.isin(st.game_id)]; n = x[~x.game_id.isin(st.game_id)]
        if len(w) < ws.MIN_WITH or len(n) < ws.MIN_WO: continue
        r = dict(team=s.team, out=s.name, out_min=s.m, out_pts=s.p, out_usg=s.u, player=x.name.iloc[-1], g_with=len(w), g_wo=len(n), g_wo_now=int((n.season == P.season.max()).sum()),
                 min_with=w['min'].mean(), min_wo=n['min'].mean(), usg_with=np.average(w.usg, weights=w['min']), usg_wo=np.average(n.usg, weights=n['min']))
        for c in ('PTS', 'REB', 'AST', '3PM', 'STL', 'BLK', 'FGA'): r[f'{c}_with'], r[f'{c}_wo'] = w[c].mean(), n[c].mean()
        for c, pp in ws.PARTS.items():
            a, b = w[pp].to_numpy().sum() / w['min'].sum(), n[pp].to_numpy().sum() / n['min'].sum()
            r[f'lift_{c}'] = b / a - 1 if a > 0 else np.nan
        rows.append(r)
    return rows


if __name__ == '__main__':
    D, DATE = sys.argv[1], sys.argv[2]
    root = os.environ.get('NBA_DATA', 'repo/nba'); P = ws.load()
    raw = pd.concat([pd.read_parquet(f'{root}/player_box/parquet/player_box_{y}.parquet') for y in (2026, 2027)])
    raw['starter'] = raw.starter.map(lambda v: str(v).lower() in ('true', '1', '1.0')); raw['k'] = [norm(str(x)) for x in raw.athlete_display_name]
    P = P.merge(raw[['game_id', 'k', 'starter']].drop_duplicates(['game_id', 'k']), on=['game_id', 'k'], how='left'); P['starter'] = P.starter.fillna(False).astype(float)
    L = json.load(open(f'{D}/lineups.json')) if os.path.exists(f'{D}/lineups.json') else {}
    outs = {norm(str(n)) for n in json.load(open(f'slate/{DATE}_out.json'))}
    ques = {norm(n) for t in L.values() for n in t.get('ques', []) + t.get('doubt', [])} | {norm(str(n)) for n in (json.load(open(f'{D}/gtd.json')) if os.path.exists(f'{D}/gtd.json') else [])}
    ques -= outs                      # a player on both lists counts as out here
    games = json.load(open(f'{D}/lines.json'))['games']; T = {t for g in games for t in (g['away'], g['home'])}
    rows = []
    for lab, names in (('out', outs), ('questionable', ques)):
        M = mains(P, DATE, names)
        for s in M[M.team.isin(T)].itertuples(index=False) if len(M) else []:
            got = split(P, DATE, s, outs); rows += [dict(status=lab, **r) for r in got]
            print(f'{s.team} {s.name} {lab}: {s.m:.1f} min, {s.p:.1f} pts, usage {s.u:.1f} -> {len(got)} teammates with a split')
    X = pd.DataFrame(rows)
    for c in X.columns[X.dtypes != object] if len(X) else []: X[c] = X[c].round(3 if c.startswith('lift') else 1)
    X.to_csv(f'{D}/main_out.csv', index=False)
