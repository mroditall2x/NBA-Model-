"""Spread watch + Deon's own full-game plays (12/30/26). TRACKING ONLY: no units, never changes the card or rule 3h.

  python3 spread_watch.py   -> spread_watch_report.md   (ats_grade.py also calls it after every grading run)

Deon 12/30: he has been taking some of the model's full-game sides, including ones marked "follow market" / "skip",
and they have been winning. After the 12/30 re-grade on pre-tip lines (ats_log.csv) the model's spread side went
51-37 (+9.7u) from 12/18 to 12/29, when the card switched to recent minutes, and 136-174 (-47.5u) before. That split
was found after looking, so only the LIVE section (from 12/30) counts.

1. Spread watch: every game's model spread side and total side at the pre-tip line (ats_log.csv, line_src pretip),
   flat 1u at the listed price, split by edge size and by the model's own note (none / follow market / skip >6).
2. Deon's plays: fullgame_picks.csv, one row per full-game bet he tells us he took
   (date, game, market SPREAD / TOTAL / ML, side = team abbr or Over / Under, line, price (American), units, note, logged_at).
   Graded here from the final scores in ats_log.csv.
Suggest units for the model's spread side only after 30+ graded live games with a positive ROI, and only if Deon says yes.
"""
import os
import pandas as pd

LIVE_FROM, LOOKED = '2026-12-30', '2026-12-18'
LOG, PICKS, REP = 'ats_log.csv', 'fullgame_picks.csv', 'spread_watch_report.md'


def pay(pr):
    try: pr = float(pr)
    except (TypeError, ValueError): return 100 / 110
    if pd.isna(pr) or abs(pr) < 100: return 100 / 110
    return pr / 100 if pr > 0 else 100 / abs(pr)


def rec(x, r, u):
    x = x[x[r].isin(['W', 'L'])]
    if not len(x): return '-', '-', '-'
    w, l = int((x[r] == 'W').sum()), int((x[r] == 'L').sum())
    return f'{w}-{l}', f'{w / (w + l):.0%}', f"{x[u].sum():+.1f}u ({x[u].sum() / len(x):+.1%})"


def note(s):
    s = str(s or '')
    return 'skip: model >6 off market' if s.startswith('skip') else 'follow market' if s.startswith('follow') else 'no note'


def section(A, title):
    out = [title, '', '| group | record | hit % | units (ROI) |', '|---|---|---|---|']
    if not len(A): return out + ['| no graded games yet | - | - | - |', '']
    A = A.assign(note=A.skip_note.apply(note), big=A.model_edge.abs() >= 3)
    rows = [('**model spread side, every game**', A), ('spread, edge 3+ pts', A[A.big]), ('spread, edge under 3', A[~A.big])]
    rows += [(f'spread, {n}', A[A.note == n]) for n in ('no note', 'follow market', 'skip: model >6 off market')]
    for lab, x in rows: out.append(f'| {lab} | ' + ' | '.join(rec(x, 'model_ats', 'model_u')) + ' |')
    out.append('| **model total side, every game** | ' + ' | '.join(rec(A, 'total_res', 'total_u')) + ' |')
    return out + ['']


def grade_picks(A):
    if not os.path.exists(PICKS): return pd.DataFrame()
    P = pd.read_csv(PICKS, dtype={'side': str})
    S = A.drop_duplicates(['date', 'game'], keep='last').set_index(['date', 'game'])
    res = []
    for r in P.itertuples():
        g = S.loc[(r.date, r.game)] if (r.date, r.game) in S.index else None
        if g is None: res.append(('pending', 0.0)); continue
        hs, as_ = float(g.home_score), float(g.away_score); m, side = str(r.market).upper(), str(r.side)
        if m == 'TOTAL':
            d = (hs + as_ - float(r.line)) * (1 if side.lower().startswith('o') else -1)
        else:
            mine = hs - as_ if side == g.home else as_ - hs
            d = mine + (float(r.line) if m == 'SPREAD' else 0)
        u = float(r.units) if pd.notna(r.units) else 1.0
        res.append(('P', 0.0) if d == 0 else ('W', round(u * pay(r.price), 3)) if d > 0 else ('L', -u))
    return P.assign(result=[x for x, _ in res], u=[y for _, y in res])


def build():
    A = pd.read_csv(LOG)
    if 'line_src' in A: A = A[A.line_src.fillna('pretip') == 'pretip']
    out = ['# Spread watch + Deon\'s full-game plays (tracking only, no units)', '',
           '_Built by `spread_watch.py` from `ats_log.csv` (pre-tip lines, re-graded 12/30) and `fullgame_picks.csv`. '
           'Flat 1u at the listed price (-110 when missing). Spreads stay off the real card (rule 3h) until the live record earns it._', '']
    out += section(A[A.date >= LIVE_FROM], f'## Live (from {LIVE_FROM}: this is the one that counts)')
    out += section(A[(A.date >= LOOKED) & (A.date < LIVE_FROM)], f'## {LOOKED} to 12/29 (found after looking: not proof)')
    out += section(A[A.date < LOOKED], f'## Before {LOOKED} (old minutes)')
    P = grade_picks(A)
    out += ["## Deon's full-game plays (fullgame_picks.csv)", '']
    if len(P):
        g = P[P.result.isin(['W', 'L'])]
        w, l = int((g.result == 'W').sum()), int((g.result == 'L').sum())
        out += [f"**{w}-{l}" + (f", {g.u.sum():+.2f}u ({g.u.sum() / max(len(g), 1):+.1%} ROI)" if len(g) else '') + f"**, {int((P.result == 'pending').sum())} pending", '',
                '| market | record | units |', '|---|---|---|']
        for m, x in g.groupby(g.market.str.upper()):
            out.append(f"| {m} | {(x.result == 'W').sum()}-{(x.result == 'L').sum()} | {x.u.sum():+.2f}u |")
        out += ['', '| date | game | play | price | units | result |', '|---|---|---|---|---|---|']
        for r in P.sort_values('date', ascending=False).head(15).itertuples():
            m = str(r.market).upper()
            play = f"{r.side} ML" if m == 'ML' else f"{r.side} {float(r.line):+g}" if m == 'SPREAD' else f"{r.side} {float(r.line):g}"
            out.append(f'| {r.date} | {r.game} | {play} | {r.price} | {r.units} | {r.result} {r.u:+.2f}u |')
    else:
        out += ['No plays logged yet. Tell Claude the full-game bets you take ("took DAL +2.5 at -110") and they are logged here.']
    open(REP, 'w').write('\n'.join(out) + '\n')
    print('spread_watch ->', REP)


if __name__ == '__main__':
    build()
