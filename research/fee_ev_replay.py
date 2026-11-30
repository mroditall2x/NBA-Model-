"""Replay the fee-adjusted EV step on every past EV+ Picks list (slate/MMDD/ev_props.csv).
python3 research/fee_ev_replay.py  -> prints summary, writes research/fee_ev_replay.csv
Shadow test only: does not touch run_day.py or the live card."""
import glob, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from slate_names import norm
from fee_ev import ev, profit_if_win, passes, price_from_american, FEE_RATE

RATE = FEE_RATE['kalshi_taker']
rows = []
for f in sorted(glob.glob('slate/*/ev_props.csv')):
    D = os.path.dirname(f); box = f'{D}/espn_box.csv'
    if not os.path.exists(box): continue
    E = pd.read_csv(box); E['k'] = E.player.map(norm); E = E.drop_duplicates('k').set_index('k')
    for r in pd.read_csv(f).itertuples():
        k = norm(r.player)
        if k not in E.index or not E.loc[k].minutes or pd.isna(E.loc[k].minutes): res, act = 'Void', None
        else:
            b = E.loc[k]; P, R, A = b.PTS, b.REB, b.AST
            act = {'PTS': P, 'REB': R, 'AST': A, 'RA': R+A, 'PR': P+R, 'PA': P+A, 'PRA': P+R+A, '3PM': b['3PM'],
                   'BLK': b.BLK, 'STL': b.STL, 'SB': b.STL+b.BLK, 'STL+BLK': b.STL+b.BLK, 'Stl+Blk': b.STL+b.BLK}.get(r.stat)
            if act is None or pd.isna(act): res = 'Void'
            elif act == r.line: res = 'Push'
            else: res = 'Win' if (act > r.line) == (r.side == 'More') else 'Loss'
        mkt = ('Kalshi' in r.where) or ('Novig' in r.where)
        rows.append(dict(date=D[-4:], game=r.game, player=r.player, stat=r.stat, line=r.line, side=r.side, p=r.p,
                         price=r.price, where=r.where, market=mkt, c=round(price_from_american(r.price), 3),
                         ev_raw=ev(r.p, r.price), ev_fee=ev(r.p, r.price, RATE), keeps=passes(r.p, r.price, RATE),
                         actual=act, result=res))
X = pd.DataFrame(rows)
def pl(r, rate):
    return {'Win': profit_if_win(r.price, rate), 'Loss': -1.0}.get(r.result, 0.0)
X['u_raw'] = [pl(r, 0) for r in X.itertuples()]
X['u_fee'] = [pl(r, RATE if r.market else 0) for r in X.itertuples()]
X.to_csv('research/fee_ev_replay.csv', index=False)

def line(name, S, col):
    g = S[S.result.isin(['Win', 'Loss'])]
    if g.empty: return print(f'{name:44s} n=0')
    w = (g.result == 'Win').sum()
    print(f'{name:44s} {w}-{len(g)-w} ({w/len(g):.1%})  {g[col].sum():+.2f}u  ROI {g[col].sum()/len(g):+.1%}  avg EV {S.ev_raw.mean():+.3f}')

print(f'EV+ picks {X.date.min()}-{X.date.max()}: {len(X)} logged, {X.result.isin(["Void","Push"]).sum()} void/push\n')
line('All EV+ picks, as logged (no fees)', X, 'u_raw')
M = X[X.market]
line('Kalshi/Novig plays, no fee', M, 'u_raw')
line('Kalshi/Novig plays, paying Kalshi taker fee', M, 'u_fee')
line('  -> kept by fee-adjusted step (fee paid)', M[M.keeps], 'u_fee')
line('  -> dropped by fee-adjusted step (fee paid)', M[~M.keeps], 'u_fee')
line('DFS-only plays (PrizePicks/Underdog, no fee)', X[~X.market], 'u_raw')
print('\nFee cost on market plays: %.2fu' % (M.u_raw.sum() - M.u_fee.sum()))
print('\nBy price zone (market plays, fee paid):')
M = M.assign(zone=pd.cut(M.c, [0, .4, .45, .55, .6, 1], labels=['<40c', '40-45c', '45-55c (max fee)', '55-60c', '>60c']))
for z, g in M.groupby('zone', observed=True): line(f'  {z}', g, 'u_fee')
