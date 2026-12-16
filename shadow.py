"""Shadow card (12/11/26, test only - never changes card.csv, the ledger or graded_log).

Why: the 12/11 "prove the model wrong" audit (research/prove_wrong_audit.md) found the model's Unders are
overconfident. On 19k props (11/04-12/10) the model gave overs 46.8% vs 48.1% actual, and its strongest
Unders (15+ pts below market) said 30% over when 47% hit. The market alone scored better (Brier .248 vs .251).

Rule: start from the no-vig market and keep only part of the model's disagreement, separately per side:
    p_over = market_over + k * (model_over - market_over)
    k = K_UNDER when the model is below the market, K_OVER when above (fitted walk-forward on past days)
Pick a side only when the model and the shrunk number agree, the side beats the no-vig market by
MIN_EDGE, the price is -150 or better, and the odds are clean. Same player filters as the live card.
Rank by EV at the posted price, one prop per player, top 10.

  python3 shadow.py card slate/MMDD           build slate/MMDD/shadow_card.csv (run_day.py calls this)
  python3 shadow.py grade YYYY-MM-DD           grade that day's shadow card + live card into shadow_log.csv
  python3 shadow.py report                     shadow vs live summary -> shadow_report.md
  python3 shadow.py refit                      best K_UNDER / K_OVER on every saved board
  python3 shadow.py backfill                   rebuild + grade past days walk-forward (k fit only on earlier days)
"""
import sys, os, glob, numpy as np, pandas as pd

K_UNDER, K_OVER = 0.25, 0.35     # fit on all boards 11/04-12/10 (walk-forward days ran 0.25-0.45 / 0.35-0.40). Re-check with `shadow.py refit` every ~2 weeks.
MIN_EDGE = 0.02                   # shrunk chance must beat the no-vig market by 2 pts on our side
TOP = 10
LOG = 'shadow_log.csv'


def imp(a):
    a = np.asarray(a, float)
    with np.errstate(divide='ignore', invalid='ignore'): return np.where(a > 0, 100 / (a + 100), -a / (-a + 100))
def pay(a):
    a = np.asarray(a, float)
    with np.errstate(divide='ignore', invalid='ignore'): return np.where(a > 0, a / 100, 100 / -a)


def clean_odds(o, u):
    """True when both prices look real (|price| >= 100) and the hold is 0-12%. Feed junk like -2 / 0 fails."""
    o, u = np.asarray(o, float), np.asarray(u, float)
    ok = (np.abs(o) >= 100) & (np.abs(u) >= 100)
    vig = np.where(ok, imp(np.where(ok, o, -110)) + imp(np.where(ok, u, -110)), np.nan)
    return ok & (vig >= 1.0) & (vig <= 1.12)


def live_filters(B):
    """Same player filters the live card uses in run_day.py (minutes gap, new role, returning teammate, 3PT volume)."""
    B = B.copy(); B['flags'] = B['flags'].fillna('')
    ok = (B['gap'].abs() <= 4) & ~B['flags'].str.contains('new team|small|unclear')
    ok &= ~((B.side == 'Less') & (B['gap'] > 2)) & ~((B.side == 'More') & (B['gap'] < -2))
    ok &= ~((B.side == 'Less') & B['flags'].str.contains('role up')) & ~((B.side == 'More') & B['flags'].str.contains('role down'))
    ok &= ~((B.side == 'More') & B['flags'].str.contains('teammate back'))
    if 'vol3' not in B: B['vol3'] = np.nan
    ok &= ~((B.stat == '3PM') & (B.side == 'Less') & (((B.line == 1.5) & (B.vol3 >= 4.5)) | ((B.line == 2.5) & (B.vol3 >= 6.5))))
    return ok


def tag(df, ku=None, ko=None):
    """'pass' / 'skip' for each standard pick: would the shadow rule (market + k*(model-market)) still take this side
    with 2+ pts over the no-vig market? Goblins / rows without prices get ''. Tracking only - never removes a pick."""
    ku = K_UNDER if ku is None else ku; ko = K_OVER if ko is None else ko
    if df.empty or not {'p_over', 'o', 'u', 'side'} <= set(df.columns): return pd.Series('', index=df.index)
    o, u, q = pd.to_numeric(df.o, errors='coerce'), pd.to_numeric(df.u, errors='coerce'), pd.to_numeric(df.p_over, errors='coerce')
    mo = imp(o) / (imp(o) + imp(u)); ps = mo + np.where(q < mo, ku, ko) * (q - mo)
    more = (df.side == 'More').values
    good = clean_odds(o, u) & (np.where(more, ps - mo, mo - ps) >= MIN_EDGE)
    std = df['tier'].isin(['standard', 'value']).values if 'tier' in df else np.ones(len(df), bool)
    return pd.Series(np.where(~std | q.isna().values | o.isna().values, '', np.where(good, 'pass', 'skip')), index=df.index)


def build(D, ku=None, ko=None):
    ku = K_UNDER if ku is None else ku; ko = K_OVER if ko is None else ko
    B = pd.read_csv(f'{D}/board_all.csv')
    if 'p_over' not in B or 'o' not in B: print(f'{D}: old board format, no shadow card'); return
    B = B[B.type.isin(['PP standard', 'book line']) & ~B.stat.isin(['STL', 'BLK', 'STL+BLK']) & B.p_over.notna()]
    B = B[live_filters(B) & clean_odds(B.o, B.u)].copy()
    cols = ['game', 'team', 'player', 'stat', 'line', 'side', 'p', 'model_p', 'market', 'price', 'o', 'u', 'ev', 'top', 'mean', 'min', 'gap', 'where']
    if B.empty:
        pd.DataFrame(columns=cols).to_csv(f'{D}/shadow_card.csv', index=False); return
    mo = imp(B.o) / (imp(B.o) + imp(B.u))                                   # no-vig market chance of the Over
    k = np.where(B.p_over < mo, ku, ko)
    ps = mo + k * (B.p_over - mo)
    B['side_s'] = np.where(ps > 0.5, 'More', 'Less')
    B['p'] = np.where(B.side_s == 'More', ps, 1 - ps).round(4)
    B['market'] = np.where(B.side_s == 'More', mo, 1 - mo).round(4)
    B['model_p'] = np.where(B.side_s == 'More', B.p_over, 1 - B.p_over).round(4)
    B['price'] = np.where(B.side_s == 'More', B.o, B.u)
    B = B[(B.side_s == B.side) & (B.p - B.market >= MIN_EDGE) & (B.price >= -150)].copy()
    B['ev'] = (B.p * (1 + pay(B.price)) - 1).round(4)
    B = B.sort_values('ev', ascending=False).drop_duplicates('player').head(TOP)
    B['top'] = False; B.loc[B.index[:5], 'top'] = True
    B[[c for c in cols if c in B]].to_csv(f'{D}/shadow_card.csv', index=False)
    if __name__ == '__main__' and sys.argv[1] == 'card': print(f'shadow card: {len(B)} picks ({(B.side == "Less").sum()} Less / {(B.side == "More").sum()} More) -> {D}/shadow_card.csv')


def actuals(D):
    E = pd.read_csv(f'{D}/espn_box.csv')
    for c in ['PTS', 'REB', 'AST', '3PM', 'STL', 'BLK']: E[c] = pd.to_numeric(E[c], errors='coerce')
    E['PR'] = E.PTS + E.REB; E['PA'] = E.PTS + E.AST; E['RA'] = E.REB + E.AST; E['PRA'] = E.PTS + E.REB + E.AST
    L = E.melt(id_vars=['player'], value_vars=['PTS', 'REB', 'AST', '3PM', 'STL', 'BLK', 'PR', 'PA', 'RA', 'PRA'], var_name='stat', value_name='actual')
    return L.drop_duplicates(['player', 'stat'])


def grade(DATE, quiet=False):
    D = f'slate/{DATE[5:7]}{DATE[8:10]}'
    if not os.path.exists(f'{D}/espn_box.csv'): sys.exit(f'no box score for {DATE}')
    A = actuals(D); rows = []
    for src, f in (('shadow', f'{D}/shadow_card.csv'), ('live', f'{D}/card.csv')):
        if not os.path.exists(f): continue
        C = pd.read_csv(f)
        if 'tier' in C: C = C[C.tier.isin(['standard', 'value'])]                         # compare like with like: standard lines only
        if C.empty: continue
        C = C.merge(A, on=['player', 'stat'], how='left')
        C['result'] = np.where(C.actual.isna(), 'DNP', np.where(C.actual == C.line, 'Push',
                      np.where((C.actual > C.line) == (C.side == 'More'), 'Win', 'Loss')))
        px = C.price.fillna(-119).astype(float)
        C['units'] = np.where(C.result == 'Win', pay(px), np.where(C.result == 'Loss', -1.0, 0.0)).round(3)
        C['source'] = src; C['date'] = DATE
        if src == 'live':
            if 'shadow' not in C or C['shadow'].isna().all():          # older cards: tag from that day's saved board
                Bd = pd.read_csv(f'{D}/board_all.csv') if os.path.exists(f'{D}/board_all.csv') else pd.DataFrame()
                if {'p_over', 'o', 'u'} <= set(Bd.columns):
                    m = C.drop(columns=['shadow'], errors='ignore').merge(Bd[['player', 'stat', 'line', 'p_over', 'o', 'u']].drop_duplicates(['player', 'stat', 'line']), on=['player', 'stat', 'line'], how='left')
                    C['shadow'] = tag(m.assign(tier='standard')).values
        else: C['shadow'] = ''
        rows.append(C[['date', 'source', 'game', 'player', 'stat', 'line', 'side', 'p', 'price', 'top', 'shadow', 'actual', 'result', 'units']])
    if not rows: return
    new = pd.concat(rows)
    if os.path.exists(LOG):
        old = pd.read_csv(LOG); old = old[old.date != DATE]; new = pd.concat([old, new])
    new.sort_values(['date', 'source']).to_csv(LOG, index=False)
    if not quiet:
        print(new[new.date == DATE].groupby(['source', 'result']).size().unstack(fill_value=0)); report()


def report():
    if not os.path.exists(LOG): return
    S = pd.read_csv(LOG); S = S[S.result.isin(['Win', 'Loss'])]
    ALL = S; S = S[S.date.isin(S[S.source == 'shadow'].date.unique())]   # head-to-head only on days both cards exist
    out = ['# Shadow card vs live card (standard lines, 1u flat at the posted price; DFS-only lines graded at -119)', '',
           f'Head-to-head {S.date.min()} to {S.date.max()}. Shadow rule: market + k*(model - market), k Under {K_UNDER} / Over {K_OVER} (backfilled days used k fit only on earlier days). Test only.', '',
           '| card | side | bets | W-L | win % | units | ROI |', '|---|---|---|---|---|---|---|']
    for (src, sd), g in S.groupby(['source', 'side']):
        w = (g.result == 'Win').sum(); out.append(f'| {src} | {sd} | {len(g)} | {w}-{len(g) - w} | {w / len(g):.1%} | {g.units.sum():+.1f} | {g.units.sum() / len(g):+.1%} |')
    for src, g in S.groupby('source'):
        w = (g.result == 'Win').sum(); out.append(f'| {src} | all | {len(g)} | {w}-{len(g) - w} | {w / len(g):.1%} | {g.units.sum():+.1f} | {g.units.sum() / len(g):+.1%} |')
    L = ALL[(ALL.source == 'live') & ALL['shadow'].fillna('').isin(['pass', 'skip'])] if 'shadow' in ALL else ALL.iloc[:0]
    if len(L):
        out += ['', '## Live card picks tagged by the shadow check (tag only, nothing skipped for real)', '',
                '| tag | side | bets | W-L | win % | units | ROI |', '|---|---|---|---|---|---|---|']
        for (t, sd), g in list(L.groupby(['shadow', 'side'])) + [((t, 'all'), g) for t, g in L.groupby('shadow')]:
            w = (g.result == 'Win').sum(); out.append(f'| {t} | {sd} | {len(g)} | {w}-{len(g) - w} | {w / len(g):.1%} | {g.units.sum():+.1f} | {g.units.sum() / len(g):+.1%} |')
        out += ['', 'If "skip" keeps doing clearly worse than "pass" (several weeks, 150+ picks each), turn the tag into a real filter.']
    out += ['', 'Noise check: on 200 bets one standard error of ROI is about 7 pts, so differences smaller than that are not proof.',
            'Switch the live card only if the shadow leads over 2+ weeks AND its closing-line value (clv_report.md) is better.']
    open('shadow_report.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))


def history():
    rows = []
    for d in sorted(glob.glob('slate/*/')):
        if not (os.path.exists(d + 'board_all.csv') and os.path.exists(d + 'espn_box.csv')): continue
        B = pd.read_csv(d + 'board_all.csv')
        if 'p_over' not in B or 'o' not in B: continue
        B = B[B.p_over.notna() & clean_odds(B.o, B.u)]
        m = B.merge(actuals(d), on=['player', 'stat']); m = m[m.actual != m.line]
        m['y'] = (m.actual > m.line).astype(int); m['mo'] = imp(m.o) / (imp(m.o) + imp(m.u)); m['d'] = d
        rows.append(m)
    return pd.concat(rows)


def fitk(T):
    ks = np.linspace(0, 1, 21); out = []
    for mask in (T.p_over < T.mo, T.p_over >= T.mo):
        t = T[mask]; b = [(((t.mo + k * (t.p_over - t.mo)) - t.y) ** 2).mean() for k in ks]; out.append((ks[int(np.argmin(b))], b))
    return out


def refit():
    """Best K_UNDER / K_OVER on every saved board with a box score."""
    T = history(); (ku, bu), (ko, bo) = fitk(T)
    print(f'{T.d.nunique()} days, {len(T)} props.  Under k {ku:.2f} (model-only Brier {bu[-1]:.4f}, market {bu[0]:.4f})  Over k {ko:.2f} (model-only {bo[-1]:.4f}, market {bo[0]:.4f})')


def backfill(min_days=10):
    """Rebuild + grade past shadow cards walk-forward: each day's k is fit ONLY on earlier days (no peeking)."""
    T = history(); days = sorted(T.d.unique())
    if os.path.exists(LOG): os.remove(LOG)
    for i, d in enumerate(days):
        if i < min_days: continue
        (ku, _), (ko, _) = fitk(T[T.d.isin(days[:i])])
        build(d.rstrip('/'), ku, ko); m = os.path.basename(d.rstrip('/'))
        grade(f'2026-{m[:2]}-{m[2:]}', quiet=True)
        print(f'{m}: k under {ku:.2f} over {ko:.2f}')
    report()


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'card': build(sys.argv[2].rstrip('/'))
    elif cmd == 'grade': grade(sys.argv[2])
    elif cmd == 'report': report()
    elif cmd == 'refit': refit()
    elif cmd == 'backfill': backfill()
