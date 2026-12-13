"""Walk-forward test of minutes fixes. Each test day is fit only on earlier days (needs 10+ earlier days)."""
import pandas as pd, numpy as np
d = pd.read_csv('research/minutes/minutes_joined.csv'); d = d[d.played].copy()
dates = sorted(d.date.unique()); test_days = dates[10:]
def lin(x, y):
    b, a = np.polyfit(x, y, 1); return a, b
out = []
for day in test_days:
    tr, te = d[d.date < day], d[d.date == day].copy()
    te['live'] = te.board_min
    # A: calibrate the live minutes (fixes regression toward the mean)
    a, b = lin(tr.board_min, tr.actual); te['calib'] = a + b * te.board_min
    # B: best model/market weight, fit on earlier days
    ws = np.linspace(0, 1, 21); mae = [np.abs(w * tr.implied + (1 - w) * tr.model - tr.actual).mean() for w in ws]
    w = ws[int(np.argmin(mae))]; te['w'] = w
    te['reweight'] = w * te.implied + (1 - w) * te.model
    # C: reweight + calibrate
    trb = w * tr.implied + (1 - w) * tr.model; a2, b2 = lin(trb, tr.actual); te['both'] = a2 + b2 * te.reweight
    # D: only shrink the top: above 32 projected, keep slope fit on earlier 32+ rows
    hi = tr[tr.board_min >= 32]; a3, b3 = lin(hi.board_min, hi.actual)
    te['top_only'] = np.where(te.board_min >= 32, a3 + b3 * te.board_min, te.board_min)
    # scale the sim-side minutes so a correction still keeps each team near 240 is not needed for MAE; checked separately
    out.append(te)
o = pd.concat(out)
o['bucket'] = pd.cut(o.board_min, [0, 20, 26, 30, 34, 45])
M = ['live', 'calib', 'reweight', 'both', 'top_only']
print(f'test days {test_days[0]}..{test_days[-1]} ({len(test_days)}), {len(o)} player-games; market weight picked: {o.w.min():.2f}-{o.w.max():.2f}')
print(pd.DataFrame({m: dict(MAE=(o[m] - o.actual).abs().mean(), bias=(o[m] - o.actual).mean()) for m in M}).round(3))
print('bias by projected bucket');
print(o.groupby('bucket', observed=True).apply(lambda g: pd.Series({m: (g[m] - g.actual).mean() for m in M} | {'n': len(g)})).round(2))
print('MAE by projected bucket');
print(o.groupby('bucket', observed=True).apply(lambda g: pd.Series({m: (g[m] - g.actual).abs().mean() for m in M})).round(2))
# paired bootstrap for live vs both
rng = np.random.default_rng(1); dd = (o.both - o.actual).abs() - (o.live - o.actual).abs()
days = o.date.values; ud = np.unique(days); idx = {x: np.where(days == x)[0] for x in ud}
bs = [np.concatenate([idx[x] for x in rng.choice(ud, len(ud))]) for _ in range(2000)]
v = np.array([dd.values[b].mean() for b in bs]); print('both - live MAE: %.3f (95%% by day: %.3f to %.3f)' % (dd.mean(), *np.percentile(v, [2.5, 97.5])))
o.to_csv('research/minutes/walkforward_rows.csv', index=False)
