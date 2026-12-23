"""Replay (12/23/26): by-team list, old rules (as posted, by_team_graded.csv) vs new team_card.select() on the same saved boards.
Flat 1u at the board's book price, ESPN box scores.  python3 research/team_card_replay.py -> research/team_card_replay.md"""
import os, sys, glob
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import team_card as tc
from slate_names import norm
PARTS = {'PTS': ['PTS'], 'REB': ['REB'], 'AST': ['AST'], 'RA': ['REB', 'AST'], 'PR': ['PTS', 'REB'], 'PA': ['PTS', 'AST'], 'PRA': ['PTS', 'REB', 'AST'], '3PM': ['3PM']}


def pool_of(B):
    B = B.copy(); B['flags'] = B['flags'].fillna(''); B['adj'] = 0.5 + 0.6 * (B.model - 0.5)
    ok = (B['gap'].abs() <= 4) & ~B['flags'].str.contains('small|unclear')
    ok &= ~((B.side == 'Less') & (B['gap'] > 2)) & ~((B.side == 'More') & (B['gap'] < -2))
    ok &= ~((B.side == 'Less') & B['flags'].str.contains('role up')) & ~((B.side == 'More') & B['flags'].str.contains('role down'))
    ok &= ~((B.side == 'More') & B['flags'].str.contains('teammate back'))
    ok |= (B['gap'].abs() <= 4) & (B['flags'] == 'new team')
    P = B[ok & B.type.isin(['PP standard', 'book line']) & B.stat.isin(list(PARTS)) & (B.edge >= 0.02)]
    return P[~((P['min'] >= 35) & (P.side == 'Less') & (P.adj < 0.62))].sort_values('adj', ascending=False).drop_duplicates(['player', 'stat'])


def grade(X, A):
    X = X.copy(); res, un = [], []
    for r in X.itertuples():
        k = norm(str(r.player))
        if k not in A.index or r.stat not in PARTS: res.append(None); un.append(np.nan); continue
        v = float(A.loc[k, PARTS[r.stat]].sum())
        if v == r.line: res.append('Push'); un.append(0.0); continue
        w = v > r.line if r.side == 'More' else v < r.line; res.append('Win' if w else 'Loss')
        pr = r.price; un.append((pr / 100 if pr > 0 else 100 / -pr) if w else -1.0)
    X['result'], X['units'] = res, un
    return X[X.result.isin(['Win', 'Loss'])]


if __name__ == '__main__':
    old, new = [], []
    for f in sorted(glob.glob('slate/*/by_team.csv')):
        D = os.path.dirname(f)
        if not all(os.path.exists(f'{D}/{x}') for x in ('board_all.csv', 'espn_box.csv')): continue
        B = pd.read_csv(f'{D}/board_all.csv')
        if not {'o', 'u', 'gap', 'flags', 'type', 'edge', 'model', 'market'} <= set(B.columns): continue
        A = pd.read_csv(f'{D}/espn_box.csv'); A = A[A.minutes > 0].assign(k=lambda z: z.player.map(norm)).drop_duplicates('k').set_index('k')
        T = pd.read_csv(f).merge(B[['player', 'stat', 'line', 'side', 'o', 'u', 'model']].drop_duplicates(['player', 'stat', 'line', 'side']), on=['player', 'stat', 'line', 'side'], how='inner')
        T['price'] = np.where(T.side == 'More', T.o, T.u); T = T[T.price.abs() >= 100]
        old.append(grade(T, A).assign(d=D)); new.append(grade(tc.select(pool_of(B)), A).assign(d=D))
    O, N = pd.concat(old), pd.concat(new)
    def line(x):
        w, l = (x.result == 'Win').sum(), (x.result == 'Loss').sum()
        return f"{w}-{l} | {100 * w / max(1, w + l):.1f}% | {x.units.sum():+.1f} | {100 * x.units.sum() / max(1, len(x)):+.1f}%"
    L = ['# By-team list: old vs new rules (replay, 12/23/26)', '', f"{O.d.nunique()} slates ({O.d.min()[-4:]} to {O.d.max()[-4:]}). Flat 1u at the board book price. "
         'New = team_card.py (price no worse than -134, Overs need +6 over break-even, Unders +10 to +16, max 2 Unders a team, Overs first). '
         'Rules copied from the main card, which was itself chosen after looking at these boards: not proven.', '',
         '| rules | group | record | hit % | units | ROI |', '|---|---|---|---|---|---|']
    for lab, X in (('old', O), ('new', N)):
        L.append(f'| {lab} | all | {line(X)} |')
        for s, x in X.groupby('side'): L.append(f"| {lab} | {'Overs' if s == 'More' else 'Unders'} | {line(x)} |")
    half = sorted(O.d.unique())[O.d.nunique() // 2]
    for lab, X in (('old', O), ('new', N)):
        L.append(f'| {lab} | before {half[-4:]} | {line(X[X.d < half])} |'); L.append(f'| {lab} | {half[-4:]} on | {line(X[X.d >= half])} |')
    L += ['', f'Picks a night: old {len(O) / O.d.nunique():.1f}, new {len(N) / N.d.nunique():.1f}.']
    open('research/team_card_replay.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
