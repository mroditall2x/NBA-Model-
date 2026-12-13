"""Does the model's own minutes lag role changes? Test model' = model + a*(recentN - model), a fit walk-forward.
recentN = mean minutes over the player's last N games played this season before the slate date (hoopR box)."""
import sys, numpy as np, pandas as pd
sys.path.insert(0, '.')
from slate_names import norm
ROOT = sys.argv[1]
q = pd.read_parquet(f'{ROOT}/player_box/parquet/player_box_2027.parquet')
q['min'] = pd.to_numeric(q.minutes, errors='coerce').fillna(0); q = q[q['min'] > 0]
q['k'] = q.athlete_display_name.map(norm); q['d'] = q.game_date.astype(str).str[:10]
q = q.sort_values('d'); G = {k: g[['d', 'min', 'starter']].values for k, g in q.groupby('k')}
d = pd.read_csv('research/minutes/minutes_joined.csv'); d = d[d.played].copy(); d['k'] = d.player.map(norm)
for N in (2, 3, 5):
    vals = []
    for k, day in zip(d.k, d.date):
        a = G.get(k)
        if a is None: vals.append(np.nan); continue
        a = a[a[:, 0] < day][-N:]
        vals.append(a[:, 1].astype(float).mean() if len(a) >= min(N, 2) else np.nan)
    d[f'r{N}'] = vals
d.to_csv('research/minutes/minutes_joined_recent.csv', index=False)
dates = sorted(d.date.unique()); test = dates[10:]
out = []
for day in test:
    tr, te = d[d.date < day], d[d.date == day].copy()
    for N in (2, 3, 5):
        c = f'r{N}'; t = tr.dropna(subset=[c])
        ak = np.linspace(0, 1, 21)
        a = ak[np.argmin([np.abs(t.model + x * (t[c] - t.model) - t.actual).mean() for x in ak])]
        te[f'fix{N}'] = np.where(te[c].notna(), te.model + a * (te[c] - te.model), te.model); te[f'a{N}'] = a
    # best fix then market blend (weight fit on earlier days)
    for N in (3,):
        t = tr.dropna(subset=[f'r{N}']).copy(); a = te[f'a{N}'].iloc[0]
        t['fx'] = t.model + a * (t[f'r{N}'] - t.model)
        ws = np.linspace(0, 1, 21); w = ws[np.argmin([np.abs(x * t.implied + (1 - x) * t.fx - t.actual).mean() for x in ws])]
        te['fix3_mkt'] = w * te.implied + (1 - w) * te[f'fix{N}']; te['w_fix'] = w
        ws2 = [np.abs(x * tr.implied + (1 - x) * tr.model - tr.actual).mean() for x in ws]; w2 = ws[np.argmin(ws2)]
        te['reweight'] = w2 * te.implied + (1 - w2) * te.model; te['w_rw'] = w2
    out.append(te)
o = pd.concat(out)
M = ['model', 'fix2', 'fix3', 'fix5', 'implied', 'final', 'board_min', 'reweight', 'fix3_mkt']
print(f'{len(o)} player-games, {len(test)} test days; a2 {o.a2.min()}-{o.a2.max()} a3 {o.a3.min()}-{o.a3.max()} a5 {o.a5.min()}-{o.a5.max()}; w after fix {o.w_fix.min()}-{o.w_fix.max()}, w live-model {o.w_rw.min()}-{o.w_rw.max()}')
print(pd.DataFrame({m: dict(MAE=(o[m] - o.actual).abs().mean(), bias=(o[m] - o.actual).mean()) for m in M}).round(3).to_string())
tag = lambda s: o['flags'].fillna('').str.contains(s)
for t in ['role up', 'role down', 'projected starter', 'minutes unclear', 'small sample', 'teammate back']:
    g = o[tag(t)]; print(f'{t:18s} n={len(g):4d} ' + ' '.join(f'{m} {(g[m]-g.actual).mean():+.2f}/{(g[m]-g.actual).abs().mean():.2f}' for m in ['model', 'fix3', 'final', 'fix3_mkt']))
rng = np.random.default_rng(1); ud = o.date.unique(); idx = {x: np.where(o.date == x)[0] for x in ud}
for m, b in (('fix3', 'model'), ('fix3_mkt', 'final'), ('fix3_mkt', 'board_min'), ('fix3_mkt', 'reweight')):
    dd = ((o[m] - o.actual).abs() - (o[b] - o.actual).abs()).values
    v = [dd[np.concatenate([idx[x] for x in rng.choice(ud, len(ud))])].mean() for _ in range(2000)]
    print(f'{m} - {b}: {dd.mean():+.3f} [{np.percentile(v,2.5):+.3f}, {np.percentile(v,97.5):+.3f}]')
o.to_csv('research/minutes/recent_rows.csv', index=False)
