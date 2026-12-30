"""Sticky EV+ props (12/19/26, Deon). TRACKING ONLY: no units, never changes the card.
Before 12/19 the EV+ props list (slate/MMDD/ev_props.csv) was rebuilt every run, so a prop dropped off when its price
shortened (12/19: Matas Buzelis BLK O1.5 tagged at +208, gone at +164 although the move was toward us).
Now a prop tagged EV+ in ANY run stays on the list all day:
  first_price / first_seen / first_ev = when it was first tagged (the price you could have taken)
  price / p / ev                      = now (blank price = line changed or prop pulled)
  move    = toward (price shortened 0.02x+ : market agrees) / flat / against (price got longer: market disagrees) / off
  status  = 'EV+ now' or 'kept' (was EV+, not any more)
Replay idea check (36 slates, morning price vs last pull, model chance from the last pull = optimistic):
  EV+ at morning price 1,064 picks +6.6% ROI; moved toward +6.3%; flat +8.9%; moved AGAINST 13-29 -35%.  -> red-flag 'against'.
  python3 ev_sticky.py grade YYYY-MM-DD   -> ev_sticky_log.csv + ev_sticky_report.md (needs espn_box.csv; graded at first_price)"""
import sys, os, json, datetime as dt
import pandas as pd

LOG, REP = 'ev_sticky_log.csv', 'ev_sticky_report.md'
PARTS = {'PTS': ['PTS'], 'REB': ['REB'], 'AST': ['AST'], 'RA': ['REB', 'AST'], 'PR': ['PTS', 'REB'], 'PA': ['PTS', 'AST'], 'PRA': ['PTS', 'REB', 'AST'], '3PM': ['3PM'], 'STL': ['STL'], 'BLK': ['BLK'], 'Stl+Blk': ['STL', 'BLK']}
COLS = ['game', 'team', 'player', 'stat', 'line', 'side', 'p', 'price', 'ev', 'mean', 'where', 'first_price', 'first_seen', 'first_ev', 'move', 'status']


def dec(a): return (a / 100 + 1) if a > 0 else (100 / -a + 1)


def adj(q): return 0.5 + 0.6 * (q - 0.5) if q >= 0.5 else q * 0.95     # same shrink / haircut as run_day.py


def started(D):
    try:
        now = dt.datetime.now(dt.timezone.utc)
        return {f"{g['away']}@{g['home']}" for g in json.load(open(f'{D}/lines.json'))['games'] if dt.datetime.fromisoformat(g['commence'].replace('Z', '+00:00')) < now}
    except Exception: return set()


def move(first, now):
    if pd.isna(now) or pd.isna(first): return 'off'
    a, b = dec(first), dec(now)
    return 'toward' if b < a - 0.02 else 'against' if b > a + 0.02 else 'flat'


def merge(D, new, B):
    """new = this run's EV+ list (run_day.py columns). Keeps every prop tagged earlier today."""
    f = f'{D}/ev_props.csv'; stamp = dt.datetime.now(dt.timezone(dt.timedelta(hours=-6))).strftime('%H:%M')
    old = pd.read_csv(f) if os.path.exists(f) else pd.DataFrame(columns=COLS)
    if 'first_price' not in old.columns:                                   # file from an older run_day.py: treat as first tags
        old = old.assign(first_price=old.get('price'), first_seen='', first_ev=old.get('ev'), move='flat', status='EV+ now')
    st = started(D); key = ['player', 'stat', 'line', 'side']
    new = new[~new.game.isin(st)].copy()
    rows = []
    done = set()
    for r in old.to_dict('records'):
        k = (r['player'], r['stat'], float(r['line']), r['side']); done.add(k)
        if r['game'] in st: rows.append(r); continue                       # game started: freeze
        n = new[(new.player == r['player']) & (new.stat == r['stat']) & (new.line.astype(float) == k[2]) & (new.side == r['side'])]
        if len(n):
            n = n.iloc[0]; r.update(p=n.p, price=n.price, ev=n.ev, mean=n['mean'], status='EV+ now')   # n.mean is the pandas method, not the column
        else:
            b = B[(B.player == r['player']) & (B.stat == r['stat']) & (B.line.astype(float) == k[2]) & B.type.isin(['PP standard', 'book line']) & B.p_over.notna()] if {'p_over', 'o', 'u', 'type'} <= set(B.columns) else B.iloc[0:0]
            if len(b):
                b = b.iloc[0]; q = b.p_over if r['side'] == 'More' else 1 - b.p_over; pr = b.o if r['side'] == 'More' else b.u
                c = adj(q); r.update(p=round(c, 3), price=pr, ev=round(c * dec(pr) - 1, 3) if pd.notna(pr) and abs(pr) >= 100 else None, mean=b['mean'])
            else: r.update(price=None, ev=None)
            r['status'] = 'EV+ now' if pd.notna(r.get('ev')) and pd.notna(r.get('price')) and r['ev'] >= (0.08 if r['price'] > 0 else 0.05) else 'kept'   # still EV+ but outside the top-8 cut
        r['move'] = move(r['first_price'], r['price']); rows.append(r)
    for n in new.to_dict('records'):
        if (n['player'], n['stat'], float(n['line']), n['side']) in done: continue
        rows.append({**n, 'first_price': n['price'], 'first_seen': stamp, 'first_ev': n['ev'], 'move': 'flat', 'status': 'EV+ now'})
    out = pd.DataFrame(rows, columns=COLS)
    out['_o'] = out.move.map({'toward': 0, 'flat': 1, 'off': 2, 'against': 3}).fillna(1)
    out.sort_values(['_o', 'first_ev'], ascending=[True, False]).drop(columns='_o').to_csv(f, index=False)


def grade(DATE):
    D = f'slate/{DATE[5:7]}{DATE[8:10]}'; f, bx = f'{D}/ev_props.csv', f'{D}/espn_box.csv'
    if not (os.path.exists(f) and os.path.exists(bx)): return
    from slate_names import norm
    X = pd.read_csv(f)
    if 'first_price' not in X.columns: X = X.assign(first_price=X.price, first_seen='', first_ev=X.ev, move='flat', status='EV+ now')
    A = pd.read_csv(bx); A = A[A.minutes > 0].assign(k=lambda z: z.player.map(norm)).drop_duplicates('k').set_index('k'); rows = []
    for r in X.itertuples():
        k = norm(str(r.player))
        if k not in A.index or r.stat not in PARTS: continue
        v = float(A.loc[k, PARTS[r.stat]].sum()); hit = v > r.line if r.side == 'More' else v < r.line
        res = 'Push' if v == r.line else 'Win' if hit else 'Loss'; pr = r.first_price
        rows.append(dict(date=DATE, game=r.game, player=r.player, stat=r.stat, line=r.line, side=r.side, first_price=pr, first_seen=r.first_seen, first_ev=r.first_ev,
                         last_price=r.price, move=r.move, status=r.status, actual=v, result=res, units={'Win': round(dec(pr) - 1, 3), 'Loss': -1.0, 'Push': 0.0}[res]))
    new = pd.DataFrame(rows); old = pd.read_csv(LOG) if os.path.exists(LOG) else pd.DataFrame()
    if len(old): old = old[old.date != DATE]
    G = pd.concat([x for x in (old, new) if len(x)]) if len(old) or len(new) else new
    if not len(G): return
    G.sort_values(['date', 'game', 'player']).to_csv(LOG, index=False); report(G)


def report(G):
    def row(n, x):
        w, l = (x.result == 'Win').sum(), (x.result == 'Loss').sum()
        return f'| {n} | {w}-{l} | {100 * w / max(1, w + l):.1f}% | {x.units.sum():+.1f} | {100 * x.units.sum() / max(1, w + l):+.1f}% |'
    out = ['# Sticky EV+ props (live from 12/19/26)', '', '_Built by `ev_sticky.py`. Tracking only, no units. Flat 1u at the FIRST tagged price (median book; Kalshi / Novig may differ). Units only after 30+ graded with a positive ROI and Deon says yes._', '',
           f'{G.date.nunique()} nights, {len(G)} props', '', '| group | record | win % | units | ROI |', '|---|---|---|---|---|',
           row('**all (the record)**', G), row('**skip red: all but moved against**', G[G.move != 'against'])]
    out += [row(f'move: {m}', x) for m, x in G.groupby('move')] + [row(f'status at tip: {s}', x) for s, x in G.groupby('status')]
    out += [row(f'plus money' if p else 'minus money', x) for p, x in G.groupby(G.first_price > 0)] + [row(s, x) for s, x in G.groupby('stat')]
    open(REP, 'w').write('\n'.join(out) + '\n')


if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[1] == 'grade': grade(sys.argv[2])
