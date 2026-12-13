"""Blend-weight sweep (12/13/26): re-check SEASON_DISC / RATE_K / PLAYER_HL on fresh games.

Prompted by a Bayesian-inference thread (blend last season + this season by reliability). nba_sim.player_profile
already does that: recency half-life PLAYER_HL, prior-season games x SEASON_DISC, shrink to position priors with RATE_K
minutes. SEASON_DISC 0.4 was picked on 10 days (research/season_data_fix.md) and flagged for a re-check.

Test isolates the RATE estimate: projection = pre-game per-minute rates (same math as player_profile, OPP_MODE off)
x ACTUAL minutes, so minutes errors don't muddy it. Players with 20+ min, 11/04 onward. Reports bias (proj - actual)
and MAE for PTS, REB, AST, 3PM, PRA. Priors come from 2024-25 + 2025-26 only (no look-ahead).

Run: NBA_DATA=/path/to/hoopr/nba python3 research/blend_sweep.py [start] [end]
"""
import os, sys, itertools
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import nba_sim as S

START = pd.Timestamp(sys.argv[1] if len(sys.argv) > 1 else '2026-11-04')
END = pd.Timestamp(sys.argv[2] if len(sys.argv) > 2 else '2026-12-31')
GRID = dict(disc=[0.2, 0.3, 0.4, 0.55, 0.7], k=[30, 60, 100], hl=[15, 30, 60])
LIVE = (0.4, 60, 30)

p, _ = S.load((2025, 2026, 2027))
pri = S.pos_priors(p[p.season < 2027])
p = p.reset_index(drop=True)

# build evaluation rows: (player arrays, index of target game)
jobs = []
for pid, x in p.groupby('pid', sort=False):
    x = x.sort_values('game_date')
    d = x.game_date.values
    idx = np.where((d >= np.datetime64(START)) & (d <= np.datetime64(END)) & (x['min'].values >= 20))[0]
    idx = idx[idx >= 5]
    if not len(idx):
        continue
    A = {c: x[c].values.astype(float) for c in S.STATS + ['min', 'fg2m', 'fg3m', 'ftm', 'pts', 'reb', 'fg3m']}
    jobs.append((x.pos.iloc[-1], x.season.values, A, idx))
print(f'{sum(len(j[3]) for j in jobs)} player-games, {len(jobs)} players, {START.date()} to {END.date()}')


def project(disc, k, hl):
    rows = []
    for pos, season, A, idx in jobs:
        pr = pri[pos]
        for j in idx:
            s = season[:j]; cur = s.max()
            ago = np.arange(j)[::-1]
            w = 0.5 ** (ago / hl) * np.where(s < cur, disc, 1.0)
            wm = (w * A['min'][:j]).sum()
            r = {c: ((w * A[c][:j]).sum() + k * pr[c]) / (wm + k) for c in ('fg2a', 'fg3a', 'fta', 'oreb', 'dreb', 'ast')}
            pc = {pk: ((w * A[m][:j]).sum() + kk * pr[pk]) / ((w * A[a][:j]).sum() + kk)
                  for m, a, kk, pk in (('fg2m', 'fg2a', S.P2_K, 'p2'), ('fg3m', 'fg3a', S.P3_K, 'p3'), ('ftm', 'fta', S.FT_K, 'pft'))}
            m = A['min'][j]
            pts = m * (2 * r['fg2a'] * pc['p2'] + 3 * r['fg3a'] * pc['p3'] + r['fta'] * pc['pft'])
            reb = m * (r['oreb'] + r['dreb']); ast = m * r['ast']; t3 = m * r['fg3a'] * pc['p3']
            rows.append((pts, reb, ast, t3, pts + reb + ast, A['pts'][j], A['reb'][j], A['ast'][j], A['fg3m'][j]))
    a = np.array(rows)
    act = np.c_[a[:, 5:9], a[:, 5:8].sum(1)]
    err = a[:, :5] - act
    return err.mean(0), np.abs(err).mean(0)


names = ['PTS', 'REB', 'AST', '3PM', 'PRA']
res = []
for disc, k, hl in itertools.product(GRID['disc'], GRID['k'], GRID['hl']):
    b, m = project(disc, k, hl)
    res.append(dict(disc=disc, k=k, hl=hl, **{f'bias_{n}': v for n, v in zip(names, b)}, **{f'mae_{n}': v for n, v in zip(names, m)}))
    print(disc, k, hl, ' '.join(f'{n} {v:+.2f}/{mv:.3f}' for n, v, mv in zip(names, b, m)), flush=True)
df = pd.DataFrame(res)
live = df[(df.disc == LIVE[0]) & (df.k == LIVE[1]) & (df.hl == LIVE[2])].iloc[0]
for n in names:
    df[f'd_{n}'] = df[f'mae_{n}'] - live[f'mae_{n}']
df['d_sum'] = df[[f'd_{n}' for n in ['PTS', 'REB', 'AST', '3PM']]].sum(1)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'blend_sweep.csv')
df.round(4).to_csv(out, index=False)
print(df.sort_values('d_sum').head(10)[['disc', 'k', 'hl', 'd_sum'] + [f'd_{n}' for n in names] + [f'bias_{n}' for n in names]].round(3).to_string())
