"""Closing-line value (CLV) for every card pick, live and shadow (12/11/26).

Did the market move toward our side after we posted it? That is the best early sign of a real edge,
because it shows up long before win/loss records stop being noise.
  open  = props_p1.txt.open (11:00 snapshot)       close = the last props_p1.txt pulled before tip
  same line   -> clv_pts = no-vig chance of our side at close minus at open (+ = market moved our way)
  line moved  -> counted as 'toward' / 'against' by the line itself (Under and line drops = toward)
Replaces the line-only check that lived inside card.csv (12/11 audit: those columns were wiped by every card
rebuild, and price moves - ~45% of props a day - were never counted).

  python3 clv.py YYYY-MM-DD        add that day to clv_log.csv and rewrite clv_report.md
  python3 clv.py backfill          every saved slate that has both snapshots
"""
import sys, os, glob, numpy as np, pandas as pd

LOG = 'clv_log.csv'
COLS = ['game', 'player', 'stat', 'line', 'o', 'u']
def imp(a): return np.where(a > 0, 100 / (a + 100), -a / (-a + 100))


def props(f):
    P = pd.read_csv(f, sep='|', names=COLS)
    ok = (P.o.abs() >= 100) & (P.u.abs() >= 100)
    P = P[ok].copy(); P['nv_over'] = imp(P.o) / (imp(P.o) + imp(P.u))
    return P.drop_duplicates(['player', 'stat'], keep='last')


def day(DATE):
    D = f'slate/{DATE[5:7]}{DATE[8:10]}'
    if not (os.path.exists(f'{D}/props_p1.txt.open') and os.path.exists(f'{D}/props_p1.txt')): return None
    O, N = props(f'{D}/props_p1.txt.open'), props(f'{D}/props_p1.txt'); rows = []
    for src, f in (('live', f'{D}/card.csv'), ('shadow', f'{D}/shadow_card.csv')):
        if not os.path.exists(f): continue
        C = pd.read_csv(f)
        if 'tier' in C: C = C[C.tier.isin(['standard', 'value', 'even', 'star'])]
        C = C[['player', 'stat', 'line', 'side']].merge(O[['player', 'stat', 'line', 'nv_over']].rename(columns={'line': 'line_open', 'nv_over': 'nv_open'}), on=['player', 'stat'], how='left')
        C = C.merge(N[['player', 'stat', 'line', 'nv_over']].rename(columns={'line': 'line_close', 'nv_over': 'nv_close'}), on=['player', 'stat'], how='left')
        sg = np.where(C.side == 'More', 1, -1)
        same = C.line_open == C.line_close
        C['clv_pts'] = np.where(same, (C.nv_close - C.nv_open) * sg * 100, np.nan).round(2)
        lm = (C.line_close - C.line_open) * sg
        # Over: line going UP = market agrees with us -> toward. sg flips it for Unders (line dropping = toward).
        C['line_move'] = np.where(C.line_open.isna() | C.line_close.isna(), 'no line', np.where(same, '', np.where(lm > 0, 'toward', 'against')))
        C['dir'] = np.where(C.line_move.isin(['toward', 'against']), C.line_move, np.where(C.clv_pts > 0.5, 'toward', np.where(C.clv_pts < -0.5, 'against', np.where(C.clv_pts.notna(), 'flat', 'no line'))))
        C['source'] = src; C['date'] = DATE
        rows.append(C)
    return pd.concat(rows) if rows else None


def save(new):
    if new is None or new.empty: return
    if os.path.exists(LOG):
        old = pd.read_csv(LOG); old = old[~old.date.isin(new.date.unique())]; new = pd.concat([old, new])
    new.sort_values(['date', 'source']).to_csv(LOG, index=False)


def report():
    if not os.path.exists(LOG): return
    L = pd.read_csv(LOG); L = L[L.dir != 'no line']
    out = ['# Closing-line value: did the market move toward our picks? (standard lines, open 11:00 -> last pre-tip pull)', '',
           '| card | side | picks | moved toward | moved against | flat | avg CLV (pts, same line) |', '|---|---|---|---|---|---|---|']
    for (src, sd), g in L.groupby(['source', 'side']):
        n = len(g); out.append(f'| {src} | {sd} | {n} | {(g.dir == "toward").mean():.0%} | {(g.dir == "against").mean():.0%} | {(g.dir == "flat").mean():.0%} | {g.clv_pts.mean():+.2f} |')
    out += ['', 'A real edge shows up as "toward" clearly beating "against" over a few hundred picks.']
    open('clv_report.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))


if __name__ == '__main__':
    if sys.argv[1] == 'backfill':
        dates = [f'2026-{os.path.basename(d.rstrip("/"))[:2]}-{os.path.basename(d.rstrip("/"))[2:]}' for d in sorted(glob.glob('slate/[01][0-9][0-3][0-9]/'))]
        frames = [x for x in (day(d) for d in dates) if x is not None]
        save(pd.concat(frames) if frames else None)
    else: save(day(sys.argv[1]))
    report()
