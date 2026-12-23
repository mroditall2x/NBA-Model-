"""Double-double / triple-double watch (12/23/26, Deon: the group asked for double-doubles and a TD watch). TRACKING ONLY, no units.
  python3 dd.py slate/MMDD          -> slate/MMDD/dd.csv   (from the game sims: minutes, usage, injuries already in)
  python3 dd.py grade YYYY-MM-DD    -> dd_log.csv + dd_report.md   (needs that slate's dd.csv + espn_box.csv)
Chance = share of sims where 2 (DD) / 3 (TD) of PTS, REB, AST, STL, BLK reach 10. Sims are a bit too confident in the tails
(longshot.py uses the same 10% haircut), so TD chances are cut 10%; DD chances are shown as the sim says until the live
calibration table in dd_report.md says otherwise. Bet only when the app pays MORE than fair; never a lock.
12/23 (Deon: "fair value so we aren't always paying a premium"): fetch_lines.py saves the best book 'Yes' price per player
(dd_odds.json). book_dd / ev_dd = that price and the model's edge at it; value = DD / TD when the edge is VALUE_EV (5%) or more.
Value picks are graded at the book price in dd_report.md (flat 1u, still tracking: no units on the card).
"""
import os, sys, glob, json
import numpy as np, pandas as pd
from slate_names import norm

STATS = ['pts', 'reb', 'ast', 'stl', 'blk']; NAMES = {'pts': 'PTS', 'reb': 'REB', 'ast': 'AST', 'stl': 'STL', 'blk': 'BLK'}
MIN_MIN, DD_SHOW, TD_SHOW, TD_CUT, VALUE_EV = 20, 0.15, 0.02, 0.9, 0.05
LOG, REP = 'dd_log.csv', 'dd_report.md'


def american(p):
    p = min(max(p, 0.001), 0.999)
    return f"+{round(100 * (1 - p) / p)}" if p < 0.5 else f"{-round(100 * p / (1 - p))}"


def dec(o): return 1 + (o / 100 if o > 0 else 100 / -o)


def build(D):
    odds = {}
    if os.path.exists(f'{D}/dd_odds.json'):
        for g, pl, mk, pr, bk in json.load(open(f'{D}/dd_odds.json')): odds[(g, norm(str(pl)), mk)] = (pr, bk)
    rows = []
    for f in sorted(glob.glob(f'{D}/sim_*.parquet')):
        g = os.path.basename(f)[4:-8]; S = pd.read_parquet(f)
        for k, x in S.groupby('key'):
            if x['min'].mean() < MIN_MIN: continue
            hit = np.stack([x[s].to_numpy() >= 10 for s in STATS], axis=1); n = hit.sum(1)
            dd, td = (n >= 2).mean(), (n >= 3).mean() * TD_CUT
            if dd < DD_SHOW and td < TD_SHOW: continue
            pair = pd.Series([' + '.join(NAMES[s] for s, h in zip(STATS, r) if h) for r in hit[n >= 2]]).value_counts()
            rows.append(dict(game=g, team=x.team.iloc[0], player=x.player.iloc[0] if 'player' in x else k, min=round(x['min'].mean(), 1),
                             p_dd=round(dd, 3), fair_dd=american(dd), p_td=round(td, 3), fair_td=american(td) if td >= 0.005 else '',
                             how=(pair.index[0].replace(' + ', '/') if len(pair) else ''),
                             avg=f"{x.pts.mean():.1f} pts / {x.reb.mean():.1f} reb / {x.ast.mean():.1f} ast"))
            nm = norm(str(rows[-1]['player'])); val = []
            for mk, p in (('DD', dd), ('TD', td)):
                pr, bk = odds.get((g, nm, mk), (None, ''))
                ev = round(p * dec(pr) - 1, 3) if pr else None
                rows[-1].update({f'book_{mk.lower()}': pr, f'book_{mk.lower()}_at': bk, f'ev_{mk.lower()}': ev})
                if ev is not None and ev >= VALUE_EV: val.append(mk)
            rows[-1]['value'] = '/'.join(val)
    T = pd.DataFrame(rows, columns=['game', 'team', 'player', 'min', 'p_dd', 'fair_dd', 'p_td', 'fair_td', 'how', 'avg',
                                    'book_dd', 'book_dd_at', 'ev_dd', 'book_td', 'book_td_at', 'ev_td', 'value'])
    return T.sort_values('p_dd', ascending=False)


def grade(D, DATE):
    f, bx = f'{D}/dd.csv', f'{D}/espn_box.csv'
    if not (os.path.exists(f) and os.path.exists(bx)) or os.path.getsize(f) < 10: return pd.DataFrame()
    T = pd.read_csv(f); A = pd.read_csv(bx); A = A.assign(k=A.player.map(norm)).drop_duplicates('k').set_index('k'); out = []
    for r in T.itertuples():
        k = norm(str(r.player))
        if k not in A.index or not A.loc[k, 'minutes'] > 0: continue      # DNP: not graded
        n = sum(float(A.loc[k, s.upper()]) >= 10 for s in STATS)
        row = dict(date=DATE, game=r.game, team=r.team, player=r.player, p_dd=r.p_dd, p_td=r.p_td, rank=len(out) + 1, dd=int(n >= 2), td=int(n >= 3),
                   line=f"{A.loc[k, 'PTS']:.0f}/{A.loc[k, 'REB']:.0f}/{A.loc[k, 'AST']:.0f}")
        v = str(getattr(r, 'value', '') or '')
        for mk in ('dd', 'td'):
            pr = getattr(r, f'book_{mk}', None); pr = pr if pr is not None and pd.notna(pr) else None
            row[f'book_{mk}'] = pr; row[f'ev_{mk}'] = getattr(r, f'ev_{mk}', None)
            row[f'value_{mk}'] = int(mk.upper() in v.split('/'))
            row[f'units_{mk}'] = (dec(pr) - 1 if row[mk] else -1.0) if (row[f'value_{mk}'] and pr) else None
        out.append(row)
    return pd.DataFrame(out)


def report(G):
    L = ['# Double-double / triple-double watch (tracking only)', '', '_Built by `dd.py` from `dd_log.csv`. Model chance from the game sims vs what happened. '
         'No units: turn into plays only after the calibration below holds up (30+ nights) and Deon says yes. Fair-odds units: 1u at fair = 0 by definition, so the test is calibration._', '',
         f'{G.date.nunique()} nights, {len(G)} players graded', '', '## Double-double: is a 60% DD really 60%?', '', '| model chance | n | model says | hit | gap |', '|---|---|---|---|---|']
    G = G.assign(b=pd.cut(G.p_dd, [0, .3, .45, .6, .75, 1.01], labels=['<30%', '30-45%', '45-60%', '60-75%', '75%+']))
    for b, d in G.groupby('b', observed=True): L.append(f'| {b} | {len(d)} | {100 * d.p_dd.mean():.1f}% | {100 * d.dd.mean():.1f}% | {100 * (d.dd.mean() - d.p_dd.mean()):+.1f} |')
    for mk, lab in (('dd', 'Double-double'), ('td', 'Triple-double')):
        c = f'value_{mk}'
        if c in G and (G[c] == 1).any():
            V = G[G[c] == 1]; u = V[f'units_{mk}'].dropna()
            L += ['', f"**{lab} value picks (book price beats the model's fair price by 5%+), flat 1u at the best book price:** "
                  f"{int(V[mk].sum())}-{int(len(V) - V[mk].sum())}, {u.sum():+.2f}u (ROI {100 * u.sum() / max(1, len(u)):+.1f}%)"]
    top = G[G['rank'] <= 3]
    L += ['', f"**Top 3 a night:** {int(top.dd.sum())}-{int(len(top) - top.dd.sum())} ({100 * top.dd.mean():.1f}%; model said {100 * top.p_dd.mean():.1f}%)", '',
          '## Triple-double', '', f"Players with a TD chance of 2%+: {len(G[G.p_td >= .02])}, model expected {G[G.p_td >= .02].p_td.sum():.1f} TDs, actual {int(G[G.p_td >= .02].td.sum())}.", '']
    open(REP, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'grade':
        DATE = sys.argv[2]; D = f'slate/{DATE[5:7]}{DATE[8:10]}'; new = grade(D, DATE)
        old = pd.read_csv(LOG) if os.path.exists(LOG) else pd.DataFrame()
        if len(old): old = old[old.date != DATE]
        G = pd.concat([x for x in (old, new) if len(x)]) if (len(old) or len(new)) else pd.DataFrame()
        if len(G): G.to_csv(LOG, index=False); report(G)
        print(f'{DATE}: {len(new)} graded')
    else:
        D = sys.argv[1]; T = build(D); T.to_csv(f'{D}/dd.csv', index=False)
        print(T.head(15).to_string(index=False) if len(T) else 'no double-double candidates')
