"""Replay (12/23/26, Deon): should the main_out.py usage formula move projections?
For every saved slate with board_all.csv + espn_box.csv, rebuild main_out splits (only games before that date) and, for each board
prop on a teammate of a main starter who was OUT, scale the model's mean:
  rate   : every part x (1 + per-minute lift of that part)
  usage  : PTS part x (usg_wo / usg_with), REB / AST / 3PM parts x (1 + their per-minute lift)
  each at full strength and shrunk by sample size (x g_wo / (g_wo + 10)).
Then compare to the box score: mean error, and the side (mean vs line) hit rate + units at the board's book price.
Run:  NBA_DATA=repo/nba python3 research/usage_projection_replay.py   -> research/usage_projection_replay.md
"""
import os, sys, glob, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import main_out as mo, without_star as ws
from slate_names import norm

PARTS = {'PTS': ['PTS'], 'REB': ['REB'], 'AST': ['AST'], 'RA': ['REB', 'AST'], 'PR': ['PTS', 'REB'], 'PA': ['PTS', 'AST'], 'PRA': ['PTS', 'REB', 'AST'], '3PM': ['3PM']}


def factor(m, stat, how, shrink):
    w = {p: max(float(m[f'{p}_with']), 0.1) for p in PARTS[stat]}
    f = {}
    for p in PARTS[stat]:
        if how == 'usage' and p == 'PTS': f[p] = m.usg_wo / m.usg_with if m.usg_with > 0 else 1
        else: f[p] = 1 + (m[f'lift_{p}'] if pd.notna(m[f'lift_{p}']) else 0)
    x = sum(w[p] * f[p] for p in w) / sum(w.values())
    if shrink: x = 1 + (x - 1) * m.g_wo / (m.g_wo + 10)
    return float(np.clip(x, 0.6, 1.6))


def rows_for(P, D, DATE):
    X = mo.build(P, D, DATE, active=False)
    if not len(X): return []
    X = X.assign(k=X.player.map(norm)).sort_values('out_pts', ascending=False).drop_duplicates(['team', 'k'])   # two starters out: the bigger one
    B = pd.read_csv(f'{D}/board_all.csv'); A = pd.read_csv(f'{D}/espn_box.csv')
    A = A[A.minutes > 0].assign(k=lambda z: z.player.map(norm)).drop_duplicates('k').set_index('k'); out = []
    for b in B.itertuples():
        k = norm(str(b.player)); m = X[(X.k == k) & (X.team == b.team)]
        if b.stat not in PARTS or k not in A.index or not len(m) or pd.isna(b.mean): continue
        m = m.iloc[0]; act = float(A.loc[k, PARTS[b.stat]].sum())
        r = dict(date=DATE, game=b.game, player=b.player, stat=b.stat, line=float(b.line), mean=float(b.mean), actual=act, missed=m.missed, g_wo=m.g_wo,
                 o=pd.to_numeric(b.o, errors='coerce'), u=pd.to_numeric(b.u, errors='coerce'), model_side=b.side)
        for how in ('rate', 'usage'):
            for s in (False, True): r[f'{how}{"_shrunk" if s else ""}'] = float(b.mean) * factor(m, b.stat, how, s)
        out.append(r)
    return out


def pay(odds):
    return np.where(odds > 0, odds / 100, 100 / np.abs(odds))


def grade(R, col):
    side = np.where(R[col] > R.line, 'More', 'Less'); px = np.where(side == 'More', R.o, R.u)
    win = np.where(side == 'More', R.actual > R.line, R.actual < R.line); push = R.actual == R.line
    ok = ~push & (np.abs(px) >= 100)
    u = np.where(win, pay(np.where(ok, px, 100)), -1.0)[ok]
    return dict(mae=float(np.abs(R[col] - R.actual).mean()), bias=float((R[col] - R.actual).mean()), w=int((win & ~push).sum()), l=int((~win & ~push).sum()),
                units=float(u.sum()), n_px=int(ok.sum()), side=side)


if __name__ == '__main__':
    P = mo.load(); R = []
    for f in sorted(glob.glob('slate/2026-*_out.json')):
        DATE = os.path.basename(f)[:10]; D = f'slate/{DATE[5:7]}{DATE[8:10]}'
        if not all(os.path.exists(f'{D}/{x}') for x in ('lines.json', 'board_all.csv', 'espn_box.csv')): continue
        try: r = rows_for(P, D, DATE)
        except Exception as e: print(DATE, 'skipped:', e); continue
        R += r; print(DATE, len(r))
    R = pd.DataFrame(R); R.to_csv('research/usage_projection_replay.csv', index=False)
    V = ['mean', 'rate', 'rate_shrunk', 'usage', 'usage_shrunk']
    L = ['# Usage formula as a projection: replay (12/23/26)', '', f'{R.date.nunique()} slates, {len(R)} board props on teammates of a main starter who was OUT. '
         '`mean` = the model as it ran. Side = mean vs line; units flat 1u at the board book price. Props on one player are correlated.', '']
    def table(d, title):
        out = [f'### {title} ({len(d)} props)', '', '| projection | avg miss | bias | side record | hit % | units | ROI |', '|---|---|---|---|---|---|---|']
        for v in V:
            g = grade(d, v); out.append(f"| {v} | {g['mae']:.2f} | {g['bias']:+.2f} | {g['w']}-{g['l']} | {100*g['w']/max(1,g['w']+g['l']):.1f}% | {g['units']:+.1f} | {100*g['units']/max(1,g['n_px']):+.1f}% |")
        return out + ['']
    L += table(R, 'All')
    for lab, m in (('first game out (missed 0)', R.missed == 0), ('missed 1-3', R.missed.between(1, 3)), ('missed 4+', R.missed >= 4)): L += table(R[m], lab)
    for st in ['PTS', 'REB', 'AST', 'PA', 'PR', 'RA', 'PRA', '3PM']: L += table(R[R.stat == st], f'stat {st}')
    # where it matters: props whose side flips vs the model as it ran
    base = grade(R, 'mean')['side']; L += ['## Props whose side flips vs the model', '', '| projection | flips | flipped side record | hit % | units |', '|---|---|---|---|---|']
    for v in V[1:]:
        s = grade(R, v)['side']; d = R[s != base]
        if len(d): g = grade(d, v); L.append(f"| {v} | {len(d)} | {g['w']}-{g['l']} | {100*g['w']/max(1,g['w']+g['l']):.1f}% | {g['units']:+.1f} |")
    half = sorted(R.date.unique())[len(R.date.unique()) // 2]
    L += [''] + table(R[R.date < half], f'first half (before {half})') + table(R[R.date >= half], f'second half ({half} on)')
    open('research/usage_projection_replay.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
