"""Grades the daily card REVIEW calls (AGREE / SKIP / LEAN) so we learn whether the review rules help.

  python3 review_grade.py            # grades every row of review_log.csv whose games are final -> review_graded.csv + review_report.md

review_log.csv is written by the daily review (one row per call, append-only, never edited):
  date        slate date YYYY-MM-DD
  game        AWAY@HOME
  kind        card | offcard | situation | boom | longshot | ml | total
  player      player name (ml: team abbreviation; total: blank)
  stat        PTS REB AST 3PM RA PR PA PRA STL BLK ... ; ml -> ML ; total -> TOTAL ;
              longshot -> combo like PTS>=10&REB>=15 (side More, line blank)
  side        More | Less (ml: blank)
  line        number
  tier        standard | goblin | ...
  call        AGREE (we said play it) | SKIP (we said pass) | LEAN (mentioned, no units / conditional)
  units       units recommended (0 for SKIP / LEAN)
  app         where we said to play it (PrizePicks / Underdog / Kalshi / Novig / book)
  p, market, price   card chance, no-vig market chance for our side, book price for our side
  reason_code SKIP reason: below_bar | market | weak_over | team_play | minutes | injury | same_player |
              line_move | kalshi_price | model_report | other   (AGREE/LEAN: blank or the edge type)
  reason      one-line reason as sent to Deon
  lineup      projected starter / bench / out / UNVERIFIED (+ source)
  logged_at   when the call was sent (CT)

Units: AGREE rows pay their units at the book price when the app is Kalshi / Novig / a book / moneyline,
and at -120 on PrizePicks / Underdog (same DFS assumption as ledger.py). SKIP and LEAN rows are graded as a
hypothetical flat 1 unit on the same basis, so 'what the skips would have done' is comparable.
"""
import os, re, json
import pandas as pd
from slate_names import norm

LOG, OUT, REPORT = 'review_log.csv', 'review_graded.csv', 'review_report.md'
DFS = -120


def payout(price):
    price = float(price)
    return 100 / abs(price) if price < 0 else price / 100


def box(date):
    f = f'slate/{date[5:7]}{date[8:10]}/espn_box.csv'
    if not os.path.exists(f): return None
    b = pd.read_csv(f); b['k'] = b.player.map(norm); return b


def final_games(date):
    f = f'slate/{date[5:7]}{date[8:10]}/game_status.csv'
    if not os.path.exists(f): return None
    s = pd.read_csv(f); return set(s[s.status.str.contains('Final', case=False)].game)


def stat_val(r, s):
    P, R, A = r.PTS, r.REB, r.AST
    d = {'PTS': P, 'REB': R, 'AST': A, 'RA': R + A, 'PR': P + R, 'PA': P + A, 'PRA': P + R + A,
         '3PM': r['3PM'], 'STL': r.STL, 'BLK': r.BLK, 'SB': r.STL + r.BLK, 'STL+BLK': r.STL + r.BLK}
    return d.get(s)


def grade_row(x, B, done):
    if B is None or (done is not None and x.game not in done): return None, 'pending'
    if x.stat == 'ML':
        sc = B[B.game == x.game].groupby('team').PTS.sum()
        if x.player not in sc.index or len(sc) != 2: return None, 'pending'
        return sc[x.player], 'Win' if sc[x.player] == sc.max() else 'Loss'
    if x.stat == 'TOTAL':
        t = B[B.game == x.game].PTS.sum()
        if not t: return None, 'pending'
        return t, 'Push' if t == x.line else 'Win' if ((t > x.line) if x.side == 'More' else (t < x.line)) else 'Loss'
    m = B[B.k == norm(str(x.player))]
    if m.empty or not m.iloc[0].minutes: return None, 'DNP'
    r = m.iloc[0]
    if '>=' in str(x.stat):                                   # long-shot combo, e.g. PTS>=10&REB>=15
        parts = [p.split('>=') for p in x.stat.split('&')]
        ok = all(stat_val(r, s) is not None and stat_val(r, s) >= float(v) for s, v in parts)
        return ' / '.join(f'{stat_val(r, s):g} {s}' for s, _ in parts), 'Win' if ok else 'Loss'
    a = stat_val(r, x.stat)
    if a is None: return None, 'ungradable'
    return a, 'Push' if a == x.line else 'Win' if ((a > x.line) if x.side == 'More' else (a < x.line)) else 'Loss'


def total_price(x):
    """12/19: total leans were logged without a price and graded at -120. Use the book price for that total from the
    day's lines (last pull, else morning pull) when the line matches; otherwise -110."""
    D = f'slate/{str(x.date)[5:7]}{str(x.date)[8:10]}'
    for f in ('lines.json', 'lines.json.open'):
        try:
            for g in json.load(open(f'{D}/{f}'))['games']:
                if f"{g['away']}@{g['home']}" == x.game and float(g['total']) == float(x.line):
                    return g['total_odds'][0 if x.side == 'More' else 1]
        except Exception:
            pass
    return -110


def units(x):
    if x.result not in ('Win', 'Loss'): return 0.0
    size = x.units if x.call == 'AGREE' and x.units > 0 else 1.0
    app = str(x.app).lower()
    price = x.price if (pd.notna(x.price) and (x.stat in ('ML', 'TOTAL') or any(k in app for k in ('kalshi', 'novig', 'book', 'fliff')))) else DFS
    if pd.isna(price) or x.kind in ('longshot', 'boom'): return float('nan')   # long shots / 30+ graded on hit rate only
    return round(size * payout(price), 3) if x.result == 'Win' else -size


def rec(g, col='u'):
    g = g[g.result.isin(['Win', 'Loss'])]
    n, w = len(g), int((g.result == 'Win').sum())
    if not n: return '0-0', '-', '-'
    u = g[col].sum(skipna=True)
    return f'{w}-{n - w}', f'{w / n:.1%}', f'{u:+.2f}'


def table(df, by, title, col='u'):
    lines = [f'### {title}', '', f'| {by} | record | hit % | units |', '|---|---|---|---|']
    for k, g in df.groupby(by):
        r, h, u = rec(g, col); lines.append(f'| {k} | {r} | {h} | {u} |')
    return lines + ['']


def main():
    if not os.path.exists(LOG): print('no review_log.csv yet'); return
    L = pd.read_csv(LOG)
    L['units'] = pd.to_numeric(L.units, errors='coerce').fillna(0)
    out = []
    for d, g in L.groupby('date'):
        B, done = box(str(d)), final_games(str(d))
        for _, x in g.iterrows():
            a, res = grade_row(x, B, done)
            out.append({**x.to_dict(), 'actual': a, 'result': res})
    G = pd.DataFrame(out)
    G['price'] = [total_price(x) if x.stat == 'TOTAL' and pd.isna(x.price) else x.price for x in G.itertuples()]
    G['u'] = G.apply(units, axis=1)
    G.to_csv(OUT, index=False)

    D = G[G.result.isin(['Win', 'Loss'])].copy()
    P = G[G.kind.isin(['card', 'offcard', 'situation'])]
    pend = int((G.result == 'pending').sum())
    md = ['# Review calls: did AGREE / SKIP help?', '',
          f'_Built by `review_grade.py` from `review_log.csv` (logging started 2026-11-30). {len(D)} graded calls, {pend} pending. '
          'AGREE units use the recommended size; SKIP and LEAN rows are a hypothetical flat 1u on the same price basis '
          '(book price on Kalshi/Novig/moneyline, -120 on PrizePicks/Underdog)._', '']
    PD = P[P.result.isin(['Win', 'Loss'])]
    md += ['## The question', '',
           '| call | record | hit % | units |', '|---|---|---|---|']
    for c in ['AGREE', 'SKIP', 'LEAN']:
        r, h, u = rec(PD[PD.call == c]); md.append(f'| {c} | {r} | {h} | {u} |')
    md += ['', 'If SKIP keeps hitting as often as AGREE, the skip rules are not adding anything. '
               'A rule earns its place when the picks it skips hit clearly less than the ones we keep.', '']
    md += table(PD[PD.call == 'SKIP'].fillna({'reason_code': 'other'}), 'reason_code', 'SKIPs by reason (props)')
    md += table(PD[PD.call == 'AGREE'].assign(side_kind=lambda d: d.kind + ' ' + d.side), 'side_kind', 'AGREE props by kind and side')
    md += table(D[~D.kind.isin(['card', 'offcard', 'situation'])].assign(kc=lambda d: d.kind + ' ' + d.call), 'kc',
                'Other calls (moneyline, totals, 30+, long shots; 30+ and long shots = hit rate only)')
    md += table(PD.assign(day=PD.date.astype(str)), 'day', 'By day (props, AGREE + SKIP + LEAN together)')
    open(REPORT, 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md))


if __name__ == '__main__':
    main()
