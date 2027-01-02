"""Backup out -> same-role teammate Overs (1/2/27, Deon: "rather than skipping we can just look at a good over instead").
TRACKING ONLY: never changes projections, the card or the team card.
12/29-1/2 case: Ryan Kalkbrenner (CHA backup C, ~17 min) ruled out at 11:24; Moussa Diabate REB Under 8.5 was on the card and lost
(13+ rebounds), while REB Over 9.5 was +129 at one book. The starter-out rules only look at main starters (24+ min), so a backup
being out never reached the Over side.
What the box scores say (research/minutes/backup_out_replay.py + backup_out_reb.py, 2025-26 + 2026-27 regular season):
  - the current proportional minutes rule is NOT too low for the starter: when a 12-24 min big is out, the starting big (24+ min)
    gains about +1 min, +0.4 REB, +0.9 PRA vs normal nights, and the proportional rule already gives him about that.
    Giving the backup's minutes to the same-role teammates made minutes error worse (MAE 5.27 -> 5.69 for bigs), so it is NOT used.
  - the bench bigs (<24 min) gain more (~2 min more than projected).
So this file only LISTS the Overs and grades them; whether they beat plus money is what the log is for.

  rotation player out = on tonight's out list, 12-24 min a game over his last 8 games with this team, played in the last 9 days
                        (a main starter, 24+, is covered by the star tier / main_out.py instead).
  role = big (C, or 8.5+ REB per 36) / guard (G with 3.5+ AST per 36, or 5.5+ AST per 36) / wing.
  row = every board prop on a SAME-ROLE teammate, side More (the Over), with its Over price. best = Over at +100 to +150
        and model chance at the line above that price's break-even.
  python3 backup_out.py slate/MMDD YYYY-MM-DD   -> slate/MMDD/backup_out.csv
  python3 backup_out.py grade YYYY-MM-DD        -> backup_out_log.csv + backup_out_report.md (needs espn_box.csv)
  python3 backup_out.py backfill                -> same log for every saved slate (src = backfill; the rule was picked after 1/2, never proof)
"""
import os, sys, json, glob
import numpy as np, pandas as pd
from slate_names import norm

ROOT = os.environ.get('NBA_DATA', 'repo/nba')
LO, HI, RECENT_DAYS = 12, 24, 9
PX_LO, PX_HI = 100, 150
PARTS = {'PTS': ['PTS'], 'REB': ['REB'], 'AST': ['AST'], 'RA': ['REB', 'AST'], 'PR': ['PTS', 'REB'], 'PA': ['PTS', 'AST'],
         'PRA': ['PTS', 'REB', 'AST'], '3PM': ['3PM'], 'STL': ['STL'], 'BLK': ['BLK']}
TEAM = {'GSW': 'GS', 'SAS': 'SA', 'NOP': 'NO', 'NYK': 'NY', 'UTA': 'UTAH', 'WAS': 'WSH'}
LOG, REP = 'backup_out_log.csv', 'backup_out_report.md'
COLS = ['date', 'game', 'team', 'out', 'out_min', 'out_role', 'player', 'p_min', 'stat', 'line', 'over_price', 'mult', 'need', 'model', 'edge_be', 'best']


def load():
    q = pd.concat([pd.read_parquet(f'{ROOT}/player_box/parquet/player_box_{y}.parquet') for y in (2026, 2027)])
    q = q[q.season_type == 2].copy()
    q['min'] = pd.to_numeric(q.minutes, errors='coerce').fillna(0); q = q[q['min'] > 0].copy()
    for c, s in (('REB', 'rebounds'), ('AST', 'assists')): q[c] = pd.to_numeric(q[s], errors='coerce').fillna(0)
    q['date'] = pd.to_datetime(q.game_date).dt.strftime('%Y-%m-%d'); q['team'] = q.team_abbreviation.replace(TEAM)
    q['k'] = [norm(str(x)) for x in q.athlete_display_name]; q['pos'] = q.athlete_position_abbreviation.fillna('')
    return q[['date', 'team', 'k', 'athlete_display_name', 'pos', 'min', 'REB', 'AST']].sort_values('date')


def role(pos, r36, a36):
    if pos == 'C' or r36 >= 8.5: return 'big'
    if (pos == 'G' and a36 >= 3.5) or a36 >= 5.5: return 'guard'
    return 'wing'


def profiles(q, date):
    """last 8 games with his current team, before date"""
    q = q[q.date < date]; cur = q.groupby('k').tail(8); team = q.groupby('k').team.last()
    cur = cur[[team[k] == t for k, t in zip(cur.k, cur.team)]]
    a = cur.groupby('k').agg(team=('team', 'last'), g=('min', 'size'), m=('min', 'mean'), tm=('min', 'sum'), reb=('REB', 'sum'), ast=('AST', 'sum'),
                             pos=('pos', 'last'), last=('date', 'max'), name=('athlete_display_name', 'last'))
    a = a[a.g >= 3]
    a['role'] = [role(p, 36 * r / max(t, 1), 36 * s / max(t, 1)) for p, r, s, t in zip(a.pos, a.reb, a.ast, a.tm)]
    return a


def _mult(px):
    return 1 + (px / 100 if px > 0 else 100 / -px)


def build(D, DATE, q=None, outs=None):
    if outs is None:
        f = f'slate/{DATE}_out.json'
        outs = json.load(open(f)) if os.path.exists(f) else []
    if not os.path.exists(f'{D}/board_all.csv') or not outs: return pd.DataFrame(columns=COLS)
    q = load() if q is None else q; a = profiles(q, DATE); outs = {norm(str(x)) for x in outs}
    d0 = pd.Timestamp(DATE)
    O = a[a.index.isin(outs) & (a.m >= LO) & (a.m < HI) & ((d0 - pd.to_datetime(a['last'])).dt.days <= RECENT_DAYS)]
    if not len(O): return pd.DataFrame(columns=COLS)
    B = pd.read_csv(f'{D}/board_all.csv'); rows = []
    if not {'o', 'p_over'} <= set(B.columns): return pd.DataFrame(columns=COLS)   # boards before 11/15 have no Over price
    B['k'] = B.player.map(norm)
    for o in O.itertuples():
        mates = a[(a.team == o.team) & (a.role == o.role) & ~a.index.isin(outs) & (a.index != o.Index)]
        for b in B[B.k.isin(mates.index) & B.stat.isin(list(PARTS))].itertuples():
            px = pd.to_numeric(b.o, errors='coerce'); pov = pd.to_numeric(getattr(b, 'p_over', np.nan), errors='coerce')
            if pd.isna(px) or abs(px) < 100 or pd.isna(pov): continue
            need = 1 / _mult(px); m = mates.loc[b.k]
            rows.append(dict(date=DATE, game=b.game, team=o.team, out=o.name, out_min=round(o.m, 1), out_role=o.role, player=b.player,
                             p_min=round(float(m.m), 1), stat=b.stat, line=float(b.line), over_price=int(px), mult=round(_mult(px), 2),
                             need=round(need, 3), model=round(float(pov), 3), edge_be=round(float(pov) - need, 3),
                             best=bool(PX_LO <= px <= PX_HI and pov > need)))
    R = pd.DataFrame(rows, columns=COLS)
    return R.sort_values(['best', 'edge_be'], ascending=[False, False]).drop_duplicates(['player', 'stat', 'out'])


def grade(D, DATE, R):
    f = f'{D}/espn_box.csv'
    if not len(R) or not os.path.exists(f): return pd.DataFrame()
    A = pd.read_csv(f); A = A[A.minutes > 0].assign(k=lambda z: z.player.map(norm)).drop_duplicates('k').set_index('k')
    R = R.copy(); R['k'] = R.player.map(norm); R = R[R.k.isin(A.index)].copy()
    if not len(R): return pd.DataFrame()
    R['actual'] = [float(A.loc[k, PARTS[s]].sum()) for k, s in zip(R.k, R.stat)]
    R['result'] = np.where(R.actual > R.line, 'Win', np.where(R.actual < R.line, 'Loss', 'Push'))
    R['units'] = np.where(R.result == 'Win', R.mult - 1, np.where(R.result == 'Loss', -1.0, 0.0))
    return R.drop(columns='k')


def report(G):
    def rec(d):
        w, l = (d.result == 'Win').sum(), (d.result == 'Loss').sum(); u = d.units.sum()
        return f'{w}-{l} | {100 * w / max(1, w + l):.1f}% | {u:+.1f}u | {100 * u / max(1, len(d)):+.1f}%'
    L = ['# Backup out -> same-role teammate Overs (tracking only)', '',
         '_Built by `backup_out.py` from `backup_out_log.csv`. A 12-24 min rotation player is OUT; every Over on a same-role teammate '
         '(big / wing / guard) at the board Over price, flat 1u. **best** = Over at +100 to +150 with the model above break-even. '
         'Never changes picks. Suggest units only after 30+ graded live best picks with a positive ROI, and only if Deon says yes._', '']
    for src in ('live', 'backfill'):
        S = G[G.src == src]
        if not len(S): continue
        L += [f'## {"Live (from 1/2/27)" if src == "live" else "Backfill (saved slates; rule picked after looking, never proof)"}', '',
              f'{S.date.nunique()} slates, {len(S)} Overs', '', '| group | record | hit % | units | ROI |', '|---|---|---|---|---|']
        one = S[S.best].sort_values('edge_be', ascending=False).drop_duplicates(['date', 'player'])
        for lab, d in (('all Overs', S), ('plus money +100 to +150', S[S.over_price.between(PX_LO, PX_HI)]), ('best', S[S.best]),
                       ('best, one per player', one), ('best, bigs', S[S.best & (S.out_role == 'big')]),
                       ('best, starter 24+ min', S[S.best & (S.p_min >= 24)]), ('best, bench <24 min', S[S.best & (S.p_min < 24)])):
            if len(d): L.append(f'| {lab} | {rec(d)} |')
        L.append('')
        if len(S[S.best]):
            L += ['| stat (best) | record | hit % | units | ROI |', '|---|---|---|---|---|']
            for st, d in S[S.best].groupby('stat'): L.append(f'| {st} | {rec(d)} |')
            L.append('')
    open(REP, 'w').write('\n'.join(L) + '\n')


def _save(new, DATE=None):
    old = pd.read_csv(LOG) if os.path.exists(LOG) else pd.DataFrame()
    if len(old) and DATE: old = old[~((old.date == DATE) & (old.src == 'live'))]
    G = pd.concat([x for x in (old, new) if len(x)]) if (len(old) or len(new)) else pd.DataFrame()
    if len(G):
        G = G.drop_duplicates(['date', 'player', 'stat', 'out', 'src'], keep='last').sort_values(['date', 'game', 'player', 'stat'])
        G.to_csv(LOG, index=False); report(G)


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == 'grade':
        DATE = a[1]; D = f'slate/{DATE[5:7]}{DATE[8:10]}'
        R = pd.read_csv(f'{D}/backup_out.csv') if os.path.exists(f'{D}/backup_out.csv') else build(D, DATE)   # saved by the day's run
        new = grade(D, DATE, R)
        if len(new): new['src'] = 'live'; _save(new, DATE)
        print(f'{DATE}: {len(new)} graded, best {int(new.best.sum()) if len(new) else 0}')
    elif a and a[0] == 'backfill':
        q = load(); parts = []
        for f in sorted(glob.glob('slate/20*_out.json')):
            DATE = os.path.basename(f)[:10]; D = f'slate/{DATE[5:7]}{DATE[8:10]}'
            g = grade(D, DATE, build(D, DATE, q))
            if len(g): parts.append(g.assign(src='backfill'))
        new = pd.concat(parts) if parts else pd.DataFrame()
        old = pd.read_csv(LOG) if os.path.exists(LOG) else pd.DataFrame()
        if len(old): old = old[old.src != 'backfill']
        G = pd.concat([x for x in (old, new) if len(x)])
        G.sort_values(['date', 'game', 'player', 'stat']).to_csv(LOG, index=False); report(G)
        print(f'backfill: {len(new)} graded Overs on {new.date.nunique() if len(new) else 0} slates')
    elif len(a) >= 2:
        D, DATE = a[0], a[1]; R = build(D, DATE)
        R.to_csv(f'{D}/backup_out.csv', index=False)
        print(R[R.best].head(12).to_string(index=False) if len(R) else 'no backup out tonight')
    else: print(__doc__)
