"""python3 without_star.py slate/MMDD YYYY-MM-DD  -> slate/MMDD/without_star.csv
With / without splits (12/16/26, Deon: "if ___ is out, how does their usage go up on offense and defense?").
For each team with a star ruled out tonight (slate/DATE_out.json), compares every teammate's games WITH the star vs
WITHOUT him: same team, this season + last season, only games before DATE.
  star = 3+ games this season, 28+ min and (20+ pts or 6+ ast) a game.   Needs 5+ games with and 3+ without.
  *_with / *_wo = per game; usg = share of team possessions used while on the floor; lift_* = change in the PER-MINUTE rate.
run_day.py uses it one way only: no Under on a stat where his per-minute rate without the star is up LIFT (15%) or more.
It does NOT move projections: adding the history to the sim mean made the error worse on all 8 stats (research/without_star.md).
"""
import os, sys, json
import numpy as np, pandas as pd
from slate_names import norm

LIFT, MIN_WITH, MIN_WO = 0.15, 5, 3
PARTS = {'PTS': ['PTS'], 'REB': ['REB'], 'AST': ['AST'], 'RA': ['REB', 'AST'], 'PR': ['PTS', 'REB'], 'PA': ['PTS', 'AST'],
         'PRA': ['PTS', 'REB', 'AST'], '3PM': ['3PM'], 'STL': ['STL'], 'BLK': ['BLK']}
REN = dict(minutes='min', points='PTS', rebounds='REB', assists='AST', steals='STL', blocks='BLK', field_goals_attempted='FGA',
           free_throws_attempted='FTA', turnovers='TOV', three_point_field_goals_made='3PM')
TEAM = {'GSW': 'GS', 'SAS': 'SA', 'NOP': 'NO', 'NYK': 'NY', 'UTA': 'UTAH', 'WAS': 'WSH'}
COLS = ['team', 'star_out', 'player', 'g_with', 'g_wo', 'min_with', 'min_wo', 'usg_with', 'usg_wo'] + \
       [f'{s}_{w}' for s in ('PTS', 'REB', 'AST', 'STL', 'BLK', 'FGA') for w in ('with', 'wo')] + [f'lift_{s}' for s in PARTS]


def load(root=None, seasons=(2026, 2027)):
    root = root or os.environ.get('NBA_DATA', 'repo/nba')
    P = pd.concat([pd.read_parquet(f'{root}/player_box/parquet/player_box_{y}.parquet') for y in seasons]).rename(columns=REN)
    P = P[P.season_type.isin([2, 3])].copy()
    for c in REN.values(): P[c] = pd.to_numeric(P[c], errors='coerce').fillna(0)
    P = P[P['min'] > 0].copy()
    P['date'] = pd.to_datetime(P.game_date).dt.strftime('%Y-%m-%d')
    P['name'] = [str(x) for x in P.athlete_display_name]; P['k'] = [norm(x) for x in P.name]
    P['team'] = P.team_abbreviation.replace(TEAM); P['poss'] = P.FGA + 0.44 * P.FTA + P.TOV
    t = P.groupby(['game_id', 'team'])[['poss', 'min']].transform('sum')
    P['usg'] = 100 * P.poss / P['min'] * (t['min'] / 5) / t.poss
    return P[['season', 'game_id', 'date', 'team', 'k', 'name', 'usg'] + list(REN.values())]


def build(P, date, outs, teams=None):
    """outs = names ruled out tonight."""
    P = P[P.date < date]; outs = {norm(str(n)) for n in outs}; rows = []
    if not len(P): return pd.DataFrame(columns=COLS)
    cur = P[P.season == P.season.max()]
    now = cur.sort_values('date').groupby('k').team.last()                     # a player's current team
    av = cur.groupby(['team', 'k']).agg(g=('min', 'size'), m=('min', 'mean'), p=('PTS', 'mean'), a=('AST', 'mean'), name=('name', 'last')).reset_index()
    S = av[(av.g >= 3) & (av.m >= 28) & ((av.p >= 20) | (av.a >= 6)) & av.k.isin(outs)]
    S = S[[now[k] == t for k, t in zip(S.k, S.team)]] if len(S) else S
    S = S.assign(v=S.p + S.a).sort_values('v', ascending=False).drop_duplicates('team')   # two stars out: the bigger one
    for s in S.itertuples():
        if teams is not None and s.team not in teams: continue
        mine = P[P.k == s.k]; st = mine[mine.team == s.team]; G = P[(P.team == s.team) & P.season.isin(st.season.unique())]
        for y in st.season.unique():                                           # star traded mid-season: only his time on this team
            o, q = mine[(mine.season == y) & (mine.team != s.team)].date, st[st.season == y].date
            if len(o): G = G[~((G.season == y) & ((G.date <= o.max()) if o.max() < q.min() else (G.date >= o.min())))]
        for k in now[now == s.team].index:
            if k in outs: continue
            x = G[G.k == k]; w = x[x.game_id.isin(st.game_id)]; n = x[~x.game_id.isin(st.game_id)]
            if len(w) < MIN_WITH or len(n) < MIN_WO: continue
            r = dict(team=s.team, star_out=s.name, player=x.name.iloc[-1], g_with=len(w), g_wo=len(n),
                     min_with=w['min'].mean(), min_wo=n['min'].mean(), usg_with=np.average(w.usg, weights=w['min']), usg_wo=np.average(n.usg, weights=n['min']))
            for c in ('PTS', 'REB', 'AST', 'STL', 'BLK', 'FGA'): r[f'{c}_with'], r[f'{c}_wo'] = w[c].mean(), n[c].mean()
            for c, pp in PARTS.items():
                a, b = w[pp].to_numpy().sum() / w['min'].sum(), n[pp].to_numpy().sum() / n['min'].sum()
                r[f'lift_{c}'] = b / a - 1 if a > 0 else np.nan
            rows.append(r)
    D = pd.DataFrame(rows, columns=COLS)
    for c in D.columns[3:]: D[c] = pd.to_numeric(D[c]).round(3 if c.startswith('lift') else 1)
    return D


def lookup(D):
    """{(team, player key): row} for run_day.py"""
    return {(r['team'], norm(r['player'])): r for r in D.to_dict('records')}


def note(r, stat):
    """short text for the card, '' when the stat has no split"""
    v = r.get(f'lift_{stat}')
    if v is None or pd.isna(v): return ''
    return f"{stat} rate {v:+.0%} without {r['star_out']} ({int(r['g_wo'])} gp; min {r['min_with']:.0f}->{r['min_wo']:.0f}, usage {r['usg_with']:.0f}->{r['usg_wo']:.0f}%)"


if __name__ == '__main__':
    D_, DATE = sys.argv[1], sys.argv[2]
    outs = json.load(open(f'slate/{DATE}_out.json')); games = json.load(open(f'{D_}/lines.json'))['games']
    T = build(load(), DATE, outs, {t for g in games for t in (g['away'], g['home'])})
    T.to_csv(f'{D_}/without_star.csv', index=False)
    print(T.to_string(index=False) if len(T) else 'no star out tonight with enough history')
