"""Morning lock (TEST, 12/28/26 Deon): people with jobs take the picks they see in the morning, so those picks must not vanish.
Tracking only: reads card.csv, never writes it. No units, no phone alerts.

  python3 morning_lock.py run slate/MMDD       # after every build/watch: lock once before noon CT, add late picks, refresh notes
  python3 morning_lock.py grade 2026-12-28     # after grade_day.py: append to morning_lock_log.csv, write morning_lock_report.md
  python3 morning_lock.py report
  python3 morning_lock.py replay               # one time, needs full git history: rebuild past days from saved card versions

Groups (a pick is in one group only; its line and price are frozen when it is posted):
  lock  = on the morning card, Over, minutes within 2 of what the betting line implies (|gap| < 2). Best LOCK_MAX by edge.
  watch = everything else on the morning card. Not posted as a pick; graded only as the comparison group.
  late  = on the live card inside LATE_HOURS of tip and not already locked. Never replaces a lock.
The lock rule was picked after looking at 11/14-12/27 (replay rows), so only rows with source=live count as a test."""
import sys, os, json, io, re, subprocess, datetime as dt
from zoneinfo import ZoneInfo
import pandas as pd
from slate_names import norm
from ledger import price_info, units

CT, UTC = ZoneInfo('America/Chicago'), dt.timezone.utc
LOCK_MAX, GAP_MAX, LATE_HOURS, NOON = 5, 2.0, 2.0, 12
LOG, REPORT = 'morning_lock_log.csv', 'morning_lock_report.md'
KEY = ['game', 'player', 'stat', 'side']
POST = ['group', 'game', 'team', 'player', 'stat', 'side', 'line', 'price', 'tier', 'model', 'min', 'gap', 'posted_at', 'commence']
NOTE = ['on_card', 'line_now', 'model_now', 'min_now', 'note', 'lineup']
COLS = ['date', 'source'] + POST + ['on_final', 'actual', 'result', 'units']


def read(f):
    return pd.read_csv(f) if os.path.exists(f) and os.path.getsize(f) > 1 else pd.DataFrame()

def when(s): return dt.datetime.fromisoformat(str(s).replace('Z', '+00:00'))

def keys(d): return list(zip(*[d[c] for c in KEY])) if len(d) else []

def commences(lines): return {f"{g['away']}@{g['home']}": g['commence'] for g in lines.get('games', []) if g.get('commence')}


def _post(r, group, now, com):
    d = {c: getattr(r, c, None) for c in POST}
    d.update(group=group, posted_at=now.astimezone(CT).strftime('%Y-%m-%d %H:%M'), commence=com[r.game])
    if d['model'] is None or pd.isna(d['model']): d['model'] = r.p      # older cards had no raw model column
    return d


def lock_rows(card, now, com):
    """The whole morning card, split into lock and watch. Games that already tipped or have no start time are left out."""
    C = card[[g in com and when(com[g]) > now for g in card.game]].copy()
    if C.empty: return []
    gap = pd.to_numeric(C.gap, errors='coerce')                          # no gap = minutes not checked -> not steady
    C['_e'] = pd.to_numeric(C.edge_be, errors='coerce') if 'edge_be' in C else float('nan')
    steady = C[(C.side == 'More') & (gap.abs() < GAP_MAX)].sort_values('_e', ascending=False, kind='stable').head(LOCK_MAX).index
    return [_post(r, 'lock' if r.Index in steady else 'watch', now, com) for r in C.itertuples()]


def late_rows(card, posted, now, com):
    """Card picks close to tip that nobody has been given yet."""
    have = set(keys(posted[posted.group != 'watch'])) if len(posted) else set()
    out = []
    for r in card.itertuples():
        if r.game not in com or (r.game, r.player, r.stat, r.side) in have: continue
        if 0 < (when(com[r.game]) - now).total_seconds() <= LATE_HOURS * 3600: out.append(_post(r, 'late', now, com))
    return out


def notes(P, D, card, now):
    """What changed since posting. Never touches the posted line or price; a game's notes freeze at tip."""
    B = read(f'{D}/board_all.csv')
    if len(B): B = B[B.type.isin(['PP standard', 'book line'])]
    load = lambda f: json.load(open(f'{D}/{f}')) if os.path.exists(f'{D}/{f}') else {}
    inj, lu = load('injuries_last.json'), load('lineups.json')
    status = {norm(k): v.get('status', '') for k, v in inj.items()}
    live = set(keys(card))
    P = P.copy()
    for c in NOTE:
        if c not in P: P[c] = None
        P[c] = P[c].astype(object)
    for i, r in P.iterrows():
        if when(r.commence) <= now: continue
        P.at[i, 'on_card'] = (r.game, r.player, r.stat, r.side) in live
        t = lu.get(r.team, {}); k = norm(r.player)
        P.at[i, 'lineup'] = f"starter ({t['status']})" if k in {norm(x) for x in t.get('starters', [])} else 'UNVERIFIED: not in the listed five'
        if status.get(k) == 'Out':
            P.at[i, 'note'] = 'OUT: void if he does not play'; continue
        m = B[(B.player == r.player) & (B.stat == r.stat)] if len(B) else B
        if not len(m):
            P.at[i, 'note'] = 'no current line to re-check'; continue
        m = m.loc[(m.line - r.line).abs().idxmin()]
        now_p = m.model if m.side == r.side else 1 - m.model
        P.at[i, 'line_now'], P.at[i, 'model_now'], P.at[i, 'min_now'] = m.line, round(now_p, 3), m['min']
        why = []
        if status.get(k): why.append(f'listed {status[k]}')
        if pd.notna(r['min']) and abs(m['min'] - r['min']) >= 2: why.append(f"minutes {r['min']:.0f} -> {m['min']:.0f}")
        if m.line != r.line: why.append(f'line {r.line:g} -> {m.line:g}')
        # compared with the chance it was posted at (star picks start below break-even). Only fair at the same line.
        head = 'line moved' if m.line != r.line else 'like it less now' if now_p <= r.model - 0.03 else 'still like it'
        P.at[i, 'note'] = head + (': ' + ', '.join(why) if why else '')
    return P


def run(D, now=None):
    now = now or dt.datetime.now(UTC); f = f'{D}/morning_lock.csv'
    card = read(f'{D}/card.csv')
    if card.empty or not os.path.exists(f'{D}/lines.json'): print('morning lock: no card yet'); return
    com = commences(json.load(open(f'{D}/lines.json')))
    P = read(f); ct = now.astimezone(CT); new = []
    if P.empty and ct.hour < NOON and os.path.basename(os.path.normpath(D)) == ct.strftime('%m%d'): new = lock_rows(card, now, com)
    new += late_rows(card, pd.DataFrame(new) if P.empty else P, now, com)
    if new: P = pd.concat([P, pd.DataFrame(new)], ignore_index=True) if len(P) else pd.DataFrame(new)
    if P.empty: print('morning lock: nothing posted'); return
    P = notes(P, D, card, now)
    P.to_csv(f + '.tmp', index=False); os.replace(f + '.tmp', f)
    print(P[P.group != 'watch'][['group', 'player', 'stat', 'side', 'line', 'price', 'posted_at', 'note', 'lineup']].to_string(index=False))


def grade_rows(P, box, final, date, source):
    b = box.assign(k=box.player.map(norm)).drop_duplicates('k').set_index('k'); fin = set(keys(final)); out = []
    for r in P.itertuples():
        a = None; k = norm(r.player)
        if k in b.index and b.loc[k].minutes > 0:
            x = b.loc[k]
            a = {'PTS': x.PTS, 'REB': x.REB, 'AST': x.AST, '3PM': x['3PM'], 'BLK': x.BLK, 'STL': x.STL, 'RA': x.REB + x.AST, 'PR': x.PTS + x.REB,
                 'PA': x.PTS + x.AST, 'PRA': x.PTS + x.REB + x.AST, 'SB': x.STL + x.BLK, 'STL+BLK': x.STL + x.BLK}.get(r.stat)
            if a is None: print('cannot grade stat', r.stat, r.player); continue
        res = 'DNP' if a is None else 'Push' if a == r.line else 'Win' if (a > r.line) == (r.side == 'More') else 'Loss'
        d = {c: getattr(r, c, None) for c in POST}
        d.update(date=date, source=source, on_final=(r.game, r.player, r.stat, r.side) in fin, actual=a, result=res, units=units(res, price_info(r.tier, r.price)[0]))
        out.append(d)
    return pd.DataFrame(out, columns=COLS)


def append(N):
    """Rows are only ever added. A pick already logged is never changed."""
    L = read(LOG); k = lambda d: set(zip(d.date.astype(str), d.group, d.game, d.player, d.stat, d.side)) if len(d) else set()
    have = k(L)
    N = N[[x not in have for x in zip(N.date.astype(str), N.group, N.game, N.player, N.stat, N.side)]] if len(N) else N
    if len(N): N.to_csv(LOG, mode='a', header=not len(L), index=False)
    return len(N)


def grade(date):
    D = f'slate/{date[5:7]}{date[8:10]}'
    P, box, final = read(f'{D}/morning_lock.csv'), read(f'{D}/espn_box.csv'), read(f'{D}/card.csv')
    if P.empty: print('morning lock: nothing posted', date)
    elif box.empty: print('morning lock: no box scores yet', date)
    else:
        st = read(f'{D}/game_status.csv')
        off = set(st[st.status.astype(str).str.contains('postpon|cancel', case=False)].game) if len(st) else set()
        wait = set(P.game) - set(box.game) - off
        if wait: print('morning lock: not final yet, not logged:', sorted(wait))
        P = P[~P.game.isin(wait)]                                        # logged on a later grade run (append skips what is already in)
        print('morning lock:', append(grade_rows(P, box, final, date, 'live')), 'rows logged for', date)
    report()


def _line(n, x):
    g = x[x.result.isin(['Win', 'Loss'])]; u = g.units.dropna()
    w = (g.result == 'Win').sum()
    return f"| {n} | {w}-{len(g) - w} | {(x.result == 'DNP').sum()} | {w / len(g):.1%} | {u.sum():+.1f} | {u.mean():+.1%} | {x.on_final.astype(bool).mean():.0%} |" if len(g) and len(u) else f'| {n} | 0-0 | {len(x)} | - | - | - | - |'


def report():
    L = read(LOG)
    if L.empty: return
    o = ['# Morning lock test (tracking only: the live card is not changed)', '',
         'Lock = steady Overs from the morning card, graded at the line and price posted that morning, win or lose. Late = added within '
         f'{LATE_HOURS:g} hours of tip. Watch = the rest of the morning card, not posted, for comparison. Void = did not play.', '']
    led = read('bet_ledger.csv')
    for src, title in (('live', 'Live test (this is the one that counts)'), ('replay', 'Replay of past days (the rule was picked after looking at these, so not proof)')):
        X = L[L.source == src]; o += [f'## {title}', '']
        if X.empty: o += ['No graded days yet.', '']; continue
        o += [f'{X.date.min()} to {X.date.max()}', '', '| group | W-L | void | win % | units | ROI | still on final card |', '|---|---|---|---|---|---|---|']
        o += [_line('**Morning locks**', X[X.group == 'lock']), _line('Watch (not posted)', X[X.group == 'watch']),
              _line('Whole morning card', X[X.group != 'late']), _line('Late adds', X[X.group == 'late'])]
        if len(led):
            F = led[led.date.isin(set(X.date)) & led.price_src.ne('none')].assign(on_final=True)
            o.append(_line('Final card, same days', F))
        o.append('')
    o += ['Decide after 100+ live locks. Until then a few points of ROI either way is noise.', '']
    open(REPORT, 'w').write('\n'.join(o)); print('\n'.join(o))


def replay():
    sh = lambda *a: subprocess.run(['git', *a], capture_output=True, text=True).stdout
    def versions(p): return [(h, when(t)) for h, t in (l.split('|') for l in sh('log', '--reverse', '--format=%h|%cI', '--', p).split())]
    def csv(h, p):
        try: return pd.read_csv(io.StringIO(sh('show', f'{h}:{p}')))
        except Exception: return pd.DataFrame()
    n = 0
    for d in sorted(os.listdir('slate')):
        D = f'slate/{d}'; box, final = read(f'{D}/espn_box.csv'), read(f'{D}/card.csv')
        if not re.fullmatch(r'1[12]\d\d', d) or d < '1114' or box.empty or final.empty or os.path.exists(f'{D}/morning_lock.csv'): continue
        com = {}
        for h, _ in versions(f'{D}/lines.json'):
            try: new = commences(json.loads(sh('show', f'{h}:{D}/lines.json')))
            except ValueError: continue
            for g, t in new.items(): com[g] = min(com.get(g, t), t, key=when)
        P = pd.DataFrame()
        for h, t in versions(f'{D}/card.csv'):
            card = csv(h, f'{D}/card.csv'); ct = t.astimezone(CT); new = []
            if card.empty: continue
            if P.empty and ct.hour < NOON and ct.strftime('%m%d') == d: new = lock_rows(card, t, com)
            new += late_rows(card, pd.DataFrame(new) if P.empty else P, t, com)
            if new: P = pd.concat([P, pd.DataFrame(new)], ignore_index=True) if len(P) else pd.DataFrame(new)
        if len(P): n += append(grade_rows(P[P.game.isin(set(box.game))], box, final, f'2026-{d[:2]}-{d[2:]}', 'replay'))
    print(n, 'replay rows'); report()


if __name__ == '__main__':
    cmd = sys.argv[1]
    {'run': lambda: run(sys.argv[2]), 'grade': lambda: grade(sys.argv[2]), 'report': report, 'replay': replay}[cmd]()
