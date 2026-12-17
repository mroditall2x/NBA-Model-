"""Main starter out: with / without splits for EVERY main starter, all teams (12/16/26, Deon).
  python3 main_out.py slate/MMDD YYYY-MM-DD   -> slate/MMDD/main_out.csv (every starter, background) + main_out_big.csv (big movers only, shown)
  python3 main_out.py grade YYYY-MM-DD        -> main_out_log.csv + main_out_report.md (needs that slate's espn_box.csv)
  python3 main_out.py backfill                -> same log for every past slate (src = backfill)
without_star.py covers one true star per team (20+ pts or 6+ ast) and feeds the card. This file is wider. From 12/17 run_day.py also uses it
for the star tier (Overs on teammates with 10+ games without the starter); it never changes projections.
  main starter = 3+ games this season, 24+ min a game, started at least half of them.
  status = out | questionable | active (active rows are kept so a late scratch can be looked up at once).
  missed = team games in a row he has already missed (0 = new absence: the lines have had the least time to adjust).
Same method as without_star.py: same team, this season + last, only games before DATE, 5+ games with and 3+ without.
Big mover = 5+ games without him, 18+ min in them, and usage up 4+ points, or +4 PTS, +2.5 REB or +2.5 AST a game. Top 3 per absent starter."""
import os, sys, json, glob
import numpy as np, pandas as pd
import without_star as ws
from slate_names import norm

MIN_MIN, START = 24, 0.5
LOG, REP = 'main_out_log.csv', 'main_out_report.md'


def load():
    root = os.environ.get('NBA_DATA', 'repo/nba'); P = ws.load()
    raw = pd.concat([pd.read_parquet(f'{root}/player_box/parquet/player_box_{y}.parquet') for y in (2026, 2027)])
    raw['starter'] = raw.starter.map(lambda v: str(v).lower() in ('true', '1', '1.0')); raw['k'] = [norm(str(x)) for x in raw.athlete_display_name]
    P = P.merge(raw[['game_id', 'k', 'starter']].drop_duplicates(['game_id', 'k']), on=['game_id', 'k'], how='left')
    P['starter'] = P.starter.fillna(False).astype(float)
    return P


def mains(P_all, date):
    """every main starter on his current team"""
    P = P_all[P_all.date < date]; cur = P[P.season == P.season.max()].sort_values('date')
    now = cur.groupby('k').team.last()
    a = cur.groupby(['team', 'k']).agg(g=('min', 'size'), m=('min', 'mean'), s=('starter', 'mean'), p=('PTS', 'mean'), u=('usg', 'mean'), name=('name', 'last')).reset_index()
    a = a[(a.g >= 3) & (a.m >= MIN_MIN) & (a.s >= START)]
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
        r = dict(team=s.team, out=s.name, missed=s.missed, out_min=s.m, out_pts=s.p, out_usg=s.u, player=x.name.iloc[-1], g_with=len(w), g_wo=len(n), g_wo_now=int((n.season == P.season.max()).sum()),
                 min_with=w['min'].mean(), min_wo=n['min'].mean(), usg_with=np.average(w.usg, weights=w['min']), usg_wo=np.average(n.usg, weights=n['min']))
        for c in ('PTS', 'REB', 'AST', '3PM', 'STL', 'BLK', 'FGA'): r[f'{c}_with'], r[f'{c}_wo'] = w[c].mean(), n[c].mean()
        for c, pp in ws.PARTS.items():
            a, b = w[pp].to_numpy().sum() / w['min'].sum(), n[pp].to_numpy().sum() / n['min'].sum()
            r[f'lift_{c}'] = b / a - 1 if a > 0 else np.nan
        rows.append(r)
    return rows


def build(P, D, DATE, active=True):
    L = json.load(open(f'{D}/lineups.json')) if os.path.exists(f'{D}/lineups.json') else {}
    outs = {norm(str(n)) for n in json.load(open(f'slate/{DATE}_out.json'))}
    ques = {norm(n) for t in L.values() for n in t.get('ques', []) + t.get('doubt', [])}
    if os.path.exists(f'{D}/gtd.json'): ques |= {norm(str(n)) for n in json.load(open(f'{D}/gtd.json'))}
    T = {t for g in json.load(open(f'{D}/lines.json'))['games'] for t in (g['away'], g['home'])}
    M = mains(P, DATE); M = M[M.team.isin(T)].copy()
    M['status'] = ['out' if k in outs else 'questionable' if k in ques else 'active' for k in M.k]
    if not active: M = M[M.status == 'out']
    cur = P[(P.date < DATE) & (P.season == P.season.max())]; miss = []
    for s in M.itertuples():
        tg = cur[cur.team == s.team].groupby('game_id').date.first(); miss.append(int((tg > cur[(cur.team == s.team) & (cur.k == s.k)].date.max()).sum()))
    M['missed'] = miss; rows = []
    for s in M.itertuples(index=False): rows += [dict(status=s.status, **r) for r in split(P, DATE, s, outs)]
    X = pd.DataFrame(rows)
    for c in (X.select_dtypes('number').columns if len(X) else []): X[c] = X[c].round(3 if c.startswith('lift') else 1)
    return X


def big(X):
    if not len(X): return X
    d = {c: X[f'{c}_wo'] - X[f'{c}_with'] for c in ('usg', 'PTS', 'REB', 'AST')}
    Y = X.assign(usg_up=d['usg'].round(1), score=d['usg'] / 4 + d['PTS'] / 4 + d['REB'] / 2.5 + d['AST'] / 2.5)
    Y['big'] = (Y.g_wo >= 5) & (Y.min_wo >= 18) & ((d['usg'] >= 4) | (d['PTS'] >= 4) | (d['REB'] >= 2.5) | (d['AST'] >= 2.5))
    return Y


def show(X):
    Y = big(X)
    if not len(Y): return Y
    Y = Y[Y.big & (Y.status != 'active')].sort_values('score', ascending=False).groupby(['team', 'out']).head(3)
    return Y.sort_values(['status', 'missed', 'out', 'score'], ascending=[True, True, True, False]).drop(columns=['big'])


def grade(X, D, DATE, src):
    """every board prop on a teammate of a starter who was OUT: did the Over hit at the board line?"""
    bx = f'{D}/espn_box.csv'
    if not len(X) or not (os.path.exists(bx) and os.path.exists(f'{D}/board_all.csv')): return pd.DataFrame()
    Y = big(X); Y = Y[Y.status == 'out'].assign(k=lambda z: z.player.map(norm)); B = pd.read_csv(f'{D}/board_all.csv')
    if not {'model', 'side', 'line', 'stat', 'player', 'team'} <= set(B.columns): return pd.DataFrame()
    A = pd.read_csv(bx); A = A[A.minutes > 0].assign(k=lambda z: z.player.map(norm)).drop_duplicates('k').set_index('k'); rows = []
    for b in B.itertuples():
        k = norm(str(b.player)); m = Y[(Y.k == k) & (Y.team == b.team)]
        if b.stat not in ws.PARTS or k not in A.index or not len(m): continue
        m = m[m[f'lift_{b.stat}'].notna()]
        if not len(m): continue
        m = m.loc[m[f'lift_{b.stat}'].idxmax()]; v = float(A.loc[k, ws.PARTS[b.stat]].sum()); ln = float(b.line)      # two starters out: the bigger lift, one row per prop
        o = pd.to_numeric(getattr(b, 'o', np.nan), errors='coerce'); o = o if pd.notna(o) and abs(o) >= 100 else np.nan
        res = 'Push' if v == ln else 'Win' if v > ln else 'Loss'; pay = (o / 100 if o > 0 else 100 / -o) if pd.notna(o) else np.nan
        rows.append(dict(date=DATE, src=src, game=b.game, team=b.team, out=m.out, out_pts=m.out_pts, missed=m.missed, player=b.player, stat=b.stat, line=ln, lift=m[f'lift_{b.stat}'], g_wo=m.g_wo,
                         big=bool(m.big), model_side=b.side, p_over=round(float(b.model) if b.side == 'More' else 1 - float(b.model), 3), over_price=o, actual=v, over=res, units=0 if res == 'Push' else pay if res == 'Win' else -1 if pd.notna(o) else np.nan))
    return pd.DataFrame(rows)


def save(new, replace_dates):
    old = pd.read_csv(LOG) if os.path.exists(LOG) else pd.DataFrame()
    if len(old): old = old[~old.date.isin(replace_dates)]
    G = pd.concat([x for x in (old, new) if len(x)]) if len(old) or len(new) else new
    if not len(G): return
    G = G.sort_values(['date', 'game', 'player', 'stat']); G.to_csv(LOG, index=False); report(G)


def report(G):
    G = G.copy(); G['lift_band'] = pd.cut(G.lift, [-9, 0, .15, .30, 99], right=False, labels=['down', '0-15% up', '15-30% up', '30%+ up']).astype(str)
    G['absence'] = np.where(G.missed == 0, 'first game out', np.where(G.missed <= 3, 'missed 1-3', 'missed 4+')); G['shown'] = np.where(G.big, 'big mover', 'background')
    out = ['# Main starter out: do the teammates\' Overs hit?', '', '_Built by `main_out.py`. Every board prop on a teammate of a main starter who was out, graded as an OVER at the board line, flat 1u at the book price. Information only, not picks. Props on one player are correlated, so the real sample is smaller than it looks._', '']
    def tab(d, cols):
        r = [f"| {' | '.join(cols)} | record | over % | units | ROI |", '|' + '---|' * (len(cols) + 4)]
        for key, x in d.groupby(cols):
            w, l = (x.over == 'Win').sum(), (x.over == 'Loss').sum(); u = x.units.dropna()
            r.append(f"| {' | '.join(map(str, key if isinstance(key, tuple) else (key,)))} | {w}-{l} | {100 * w / max(1, w + l):.1f}% | {u.sum():+.1f} | {100 * u.sum() / max(1, len(u)):+.1f}% |")
        return r + ['']
    up = G[G.lift >= .15]
    for src, d in G.groupby('src'):
        u = d[d.lift >= .15]; out += [f"## {'Live (from 12/16/26)' if src == 'live' else 'Backfill (past slates, boards as saved)'}", '', f'{d.date.nunique()} slates, {len(d)} props', '', '### By change in his per-minute rate without the starter', ''] + tab(d, ['lift_band'])
        if len(u): out += ['### Rate up 15%+: by what the model said', ''] + tab(u, ['model_side']) + ['### Rate up 15%+: big movers vs background', ''] + tab(u, ['shown']) + ['### Rate up 15%+: new absence vs old', ''] + tab(u, ['absence']) + ['### Rate up 15%+ and model on the Over: by stat', ''] + (tab(u[u.model_side == 'More'], ['stat']) if (u.model_side == 'More').any() else [])
    open(REP, 'w').write('\n'.join(out) + '\n')


if __name__ == '__main__':
    if sys.argv[1] == 'grade':
        DATE = sys.argv[2]; D = f'slate/{DATE[5:7]}{DATE[8:10]}'
        if os.path.exists(f'{D}/main_out.csv') and os.path.getsize(f'{D}/main_out.csv') > 5: save(grade(pd.read_csv(f'{D}/main_out.csv'), D, DATE, 'live'), {DATE})
    elif sys.argv[1] == 'backfill':
        P = load(); R = []; done = set(pd.read_csv(LOG).query("src == 'live'").date) if os.path.exists(LOG) else set()
        for f in sorted(glob.glob('slate/2026-*_out.json')):
            DATE = os.path.basename(f)[:10]; D = f'slate/{DATE[5:7]}{DATE[8:10]}'
            if DATE in done or not all(os.path.exists(f'{D}/{x}') for x in ('lines.json', 'board_all.csv', 'espn_box.csv')): continue
            g = grade(build(P, D, DATE, active=False), D, DATE, 'backfill'); R.append(g); print(DATE, len(g))
        R = pd.concat([r for r in R if len(r)]); save(R, set(R.date))
    else:
        D, DATE = sys.argv[1], sys.argv[2]; X = build(load(), D, DATE)
        X.to_csv(f'{D}/main_out.csv', index=False); Y = show(X); Y.to_csv(f'{D}/main_out_big.csv', index=False)
        for r in Y.itertuples(): print(f'{r.team} {r.out} {r.status} (missed {r.missed:.0f}): {r.player} usage {r.usg_with:.0f}->{r.usg_wo:.0f}%, {r.PTS_with}->{r.PTS_wo} pts, {r.REB_with}->{r.REB_wo} reb, {r.AST_with}->{r.AST_wo} ast ({r.g_wo:.0f} gp)')
