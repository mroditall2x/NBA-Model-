"""New-absence rate shadow (12/23/26, Deon: yes, track it). TRACKING ONLY: never changes projections, the card or the team card.
When a main starter is OUT and has missed 0-3 games in a row (new absence: the model and lines have had the least time to adjust),
every board prop on a teammate gets a shadow projection = model mean x (1 + his per-minute lift on that stat x g_wo / (g_wo + 10)).
Replay that picked this (research/usage_projection_replay.md, 45 slates): first game out 54.1% vs the model's 52.6%, missed 1-3
52.4% vs 51.5%; halves disagree and flipped sides hit 50.3%, so it was NOT turned on. Turn it on only after 30+ graded live
FLIPS (props where shadow and model pick different sides) hit clearly better than 52.4% (the -110 break-even) with a positive ROI.
  python3 usage_shadow.py grade YYYY-MM-DD   -> usage_shadow_log.csv + usage_shadow_report.md
     reads slate/MMDD/main_out.csv (saved by the day's run), board_all.csv and espn_box.csv.
"""
import os, sys
import numpy as np, pandas as pd
from slate_names import norm

PARTS = {'PTS': ['PTS'], 'REB': ['REB'], 'AST': ['AST'], 'RA': ['REB', 'AST'], 'PR': ['PTS', 'REB'], 'PA': ['PTS', 'AST'], 'PRA': ['PTS', 'REB', 'AST'], '3PM': ['3PM']}
MAX_MISSED, K = 3, 10
LOG, REP = 'usage_shadow_log.csv', 'usage_shadow_report.md'


def factor(m, stat):
    """weighted by his per-game average of each part with the starter, shrunk by games without him"""
    w = {p: max(float(m.get(f'{p}_with', 0) or 0), 0.1) for p in PARTS[stat]}
    f = {p: 1 + (float(m[f'lift_{p}']) if pd.notna(m.get(f'lift_{p}')) else 0) for p in w}
    x = sum(w[p] * f[p] for p in w) / sum(w.values())
    return float(np.clip(1 + (x - 1) * m['g_wo'] / (m['g_wo'] + K), 0.6, 1.6))


def build(D, DATE):
    need = [f'{D}/{x}' for x in ('main_out.csv', 'board_all.csv', 'espn_box.csv')]
    if not all(os.path.exists(f) and os.path.getsize(f) > 5 for f in need): return pd.DataFrame()
    X = pd.read_csv(need[0]); X = X[(X.status == 'out') & (X.missed <= MAX_MISSED)]
    if not len(X): return pd.DataFrame()
    X = X.assign(k=X.player.map(norm)).sort_values('out_pts', ascending=False).drop_duplicates(['team', 'k'])   # two starters out: the bigger one
    B = pd.read_csv(need[1]); A = pd.read_csv(need[2])
    A = A[A.minutes > 0].assign(k=lambda z: z.player.map(norm)).drop_duplicates('k').set_index('k'); rows = []
    for b in B.itertuples():
        k = norm(str(b.player)); m = X[(X.k == k) & (X.team == b.team)]
        if b.stat not in PARTS or k not in A.index or not len(m) or pd.isna(b.mean): continue
        m = m.iloc[0].to_dict(); f = factor(m, b.stat); sh = float(b.mean) * f; ln = float(b.line); act = float(A.loc[k, PARTS[b.stat]].sum())
        ms, ss = ('More' if b.mean > ln else 'Less'), ('More' if sh > ln else 'Less')
        o, u = pd.to_numeric(b.o, errors='coerce'), pd.to_numeric(b.u, errors='coerce')
        def res(side):
            if act == ln: return 'Push', 0.0
            px = o if side == 'More' else u; win = act > ln if side == 'More' else act < ln
            if pd.isna(px) or abs(px) < 100: return ('Win' if win else 'Loss'), np.nan
            return ('Win', px / 100 if px > 0 else 100 / -px) if win else ('Loss', -1.0)
        mr, mu = res(ms); sr, su = res(ss)
        rows.append(dict(date=DATE, game=b.game, team=b.team, out=m['out'], missed=int(m['missed']), g_wo=int(m['g_wo']), player=b.player, stat=b.stat, line=ln,
                         model_mean=round(float(b.mean), 2), factor=round(f, 3), shadow_mean=round(sh, 2), model_side=ms, shadow_side=ss, flip=ms != ss,
                         actual=act, model_result=mr, model_units=mu, shadow_result=sr, shadow_units=su))
    return pd.DataFrame(rows)


def report(G):
    def rec(d, side):
        w, l = (d[f'{side}_result'] == 'Win').sum(), (d[f'{side}_result'] == 'Loss').sum(); u = d[f'{side}_units'].dropna()
        return f"{w}-{l} | {100 * w / max(1, w + l):.1f}% | {u.sum():+.1f} | {100 * u.sum() / max(1, len(u)):+.1f}%"
    L = ['# New-absence rate shadow (tracking only)', '',
         '_Built by `usage_shadow.py` from `usage_shadow_log.csv` (live from 12/22/26). Props on teammates of a main starter OUT for 0-3 games in a row. '
         'Shadow = model mean x per-minute lift without the starter, shrunk by games without him. Side = projection vs line, flat 1u at the board book price. '
         'Never changes picks. Turn on only after 30+ graded FLIPS beat 52.4% with a positive ROI._', '',
         f'{G.date.nunique()} slates, {len(G)} props, {int(G.flip.sum())} flips', '', '| group | model record | hit % | units | ROI | shadow record | hit % | units | ROI |', '|---|---|---|---|---|---|---|---|---|']
    for lab, d in (('all props', G), ('FLIPS (the test)', G[G.flip]), ('first game out', G[G.missed == 0]), ('missed 1-3', G[G.missed > 0])):
        if len(d): L.append(f'| {lab} | {rec(d, "model")} | {rec(d, "shadow")} |')
    F = G[G.flip]
    if len(F):
        L += ['', '## Flips by stat', '', '| stat | n | shadow record | hit % | units | ROI |', '|---|---|---|---|---|---|']
        for st, d in F.groupby('stat'): L.append(f'| {st} | {len(d)} | {rec(d, "shadow")} |')
    open(REP, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'grade':
        DATE = sys.argv[2]; D = f'slate/{DATE[5:7]}{DATE[8:10]}'; new = build(D, DATE)
        old = pd.read_csv(LOG) if os.path.exists(LOG) else pd.DataFrame()
        if len(old): old = old[old.date != DATE]
        G = pd.concat([x for x in (old, new) if len(x)]) if (len(old) or len(new)) else pd.DataFrame()
        if len(G): G.sort_values(['date', 'game', 'player', 'stat']).to_csv(LOG, index=False); report(G)
        print(f'{DATE}: {len(new)} props, {int(new.flip.sum()) if len(new) else 0} flips')
    else: print(__doc__)
