"""Minutes shadow test (12/13/26, research/minutes/minutes_study.md). TEST ONLY: never changes card.csv or board.csv.

Fix under test: the model's own minutes lag role changes (role up: -2.5 min, role down: +3.0, new starter: -4.8).
Shadow pulls each prop player's model minutes 60% of the way toward his last 5 games played this season, then keeps
the live 50/50 blend with market-implied minutes:  m' = m + 0.6*(last5 - m);  override = 0.5*m' + 0.5*min(implied, 40)
Walk-forward 11/11-12/10 (2,528 player-games): model-only minutes MAE 4.70 -> 4.19; blended 4.21 (live board) -> 3.96.

  python3 min_shadow.py run DATE DIR      # after the live pass 2: reruns the prop sim into DIR/shadow_min/
  python3 min_shadow.py grade DATE        # after espn_box.py: appends to min_shadow_log.csv, rewrites min_shadow_report.md
  python3 min_shadow.py backfill DATE...  # past slates: reruns live AND shadow under today's code (apples to apples)
"""
import sys, os, json, glob, shutil, subprocess
import numpy as np, pandas as pd
from slate_names import norm

PULL, RECENT, CAP = 0.6, 5, 40.0
STATS = {'PTS': ['PTS'], 'REB': ['REB'], 'AST': ['AST'], 'STL': ['STL'], 'BLK': ['BLK'], 'PA': ['PTS', 'AST'],
         'PR': ['PTS', 'REB'], 'RA': ['REB', 'AST'], 'PRA': ['PTS', 'REB', 'AST'], 'SB': ['STL', 'BLK']}
LOG, REPORT = 'min_shadow_log.csv', 'min_shadow_report.md'


def mmdd(date): return date[5:7] + date[8:10]


def recent_minutes(date):
    root = os.environ.get('NBA_DATA', 'repo/nba')
    q = pd.read_parquet(f'{root}/player_box/parquet/player_box_2027.parquet')
    q['min'] = pd.to_numeric(q.minutes, errors='coerce').fillna(0)
    q = q[(q['min'] > 0) & (q.game_date.astype(str).str[:10] < date)].sort_values('game_date')
    q['k'] = q.athlete_display_name.map(norm)
    r = q.groupby('k')['min'].apply(lambda s: s.tail(RECENT).mean() if len(s) >= 2 else np.nan)
    return r.dropna().to_dict()


def shadow_override(D, date):
    ov, gap = json.load(open(f'{D}/min_override.json')), json.load(open(f'{D}/min_gap.json'))
    rec, new = recent_minutes(date), {}
    for k, o in ov.items():
        g = gap.get(k)
        if g is None: new[k] = o; continue
        m = o - g / 2 if o - g / 2 + g <= CAP else 2 * o - CAP      # undo the live 50/50 blend (implied was capped at 40)
        imp = m + g
        m2 = m + PULL * (rec[k] - m) if k in rec else m
        new[k] = round(0.5 * m2 + 0.5 * min(imp, CAP), 1)
    return new


def sim(date, src, out, override):
    os.makedirs(out, exist_ok=True)
    for f in ['lines.json', 'gtd.json'] + [os.path.basename(x) for x in glob.glob(f'{src}/props_p*.txt')]:
        if os.path.exists(f'{src}/{f}'): shutil.copy(f'{src}/{f}', f'{out}/{f}')
    if not os.path.exists(f'{out}/gtd.json'): json.dump([], open(f'{out}/gtd.json', 'w'))
    json.dump(override, open(f'{out}/min_override.json', 'w'))
    env = dict(os.environ, NO_OUTGUESS='1'); env.pop('SAVE_SIM', None)
    subprocess.run(['python3', 'slate1021.py', date, out, '--blend'], env=env, check=True, stdout=open(f'{out}/p2.log', 'w'))
    return pd.read_csv(f'{out}/board.csv')


def compare(live, shad, D):
    k = ['game', 'player', 'stat', 'line']
    m = live[k + ['mean', 'p_over', 'mkt_over', 'exp_min']].merge(shad[k + ['mean', 'p_over', 'exp_min']], on=k, suffixes=('_live', '_shadow'))
    m = m.dropna(subset=['p_over_live', 'p_over_shadow'])
    m.to_csv(f'{D}/min_shadow.csv', index=False)
    return m


def run(date, D):
    if os.path.exists(f'{D}/min_override_old.json'):   # 12/18+: the card uses recent minutes; rerun the OLD minutes on the side
        shad = pd.read_csv(f'{D}/board.csv')            # columns keep their meaning: _live = old minutes, _shadow = recent minutes
        live = sim(date, D, f'{D}/shadow_min', json.load(open(f'{D}/min_override_old.json')))
        m = compare(live, shad, D)
        print(f'min shadow (old minutes on the side): {len(m)} props; avg |minutes change| {(m.exp_min_shadow - m.exp_min_live).abs().mean():.2f}')
        return
    live = pd.read_csv(f'{D}/board.csv')
    shad = sim(date, D, f'{D}/shadow_min', shadow_override(D, date))
    m = compare(live, shad, D)
    print(f'min shadow: {len(m)} props; avg |minutes change| {(m.exp_min_shadow - m.exp_min_live).abs().mean():.2f}')


def grade(date):
    D = f'slate/{mmdd(date)}'
    if not os.path.exists(f'{D}/min_shadow.csv') or not os.path.exists(f'{D}/espn_box.csv'):
        print('min shadow grade: nothing to grade for', date); return
    m = pd.read_csv(f'{D}/min_shadow.csv'); b = pd.read_csv(f'{D}/espn_box.csv'); b['k'] = b.player.map(norm)
    b = b.groupby('k').sum(numeric_only=True)
    m['k'] = m.player.map(norm); m = m[m.k.isin(b.index)].copy()
    m['actual_min'] = m.k.map(b.minutes)
    m['actual'] = [b.loc[k, STATS[s]].sum() if s in STATS else np.nan for k, s in zip(m.k, m.stat)]
    m = m[m.actual_min > 0].dropna(subset=['actual'])
    m.insert(0, 'date', date)
    old = pd.read_csv(LOG) if os.path.exists(LOG) else pd.DataFrame()
    if len(old): old = old[old.date != date]
    pd.concat([old, m.drop(columns='k')]).to_csv(LOG, index=False)
    report()


def report():
    L = pd.read_csv(LOG)
    L = L[(L.mkt_over > 0.12) & (L.mkt_over < 0.88) & (L.actual != L.line)].copy()
    L['over'] = (L.actual > L.line).astype(float)
    pl = L.drop_duplicates(['date', 'player'])
    brier = lambda c: ((L[c] - L.over) ** 2).mean()
    rng = np.random.default_rng(1); ud = L.date.unique(); idx = {x: np.where(L.date == x)[0] for x in ud}
    dd = (((L.p_over_shadow - L.over) ** 2) - ((L.p_over_live - L.over) ** 2)).values
    bs = [dd[np.concatenate([idx[x] for x in rng.choice(ud, len(ud))])].mean() for _ in range(1000)] if len(ud) > 1 else [0]
    rows = [('players graded (minutes)', len(pl), len(pl)),
            ('minutes MAE', (pl.exp_min_live - pl.actual_min).abs().mean(), (pl.exp_min_shadow - pl.actual_min).abs().mean()),
            ('minutes bias (proj - actual)', (pl.exp_min_live - pl.actual_min).mean(), (pl.exp_min_shadow - pl.actual_min).mean()),
            ('props graded', len(L), len(L)),
            ('Brier vs result (lower = better; market %.4f)' % brier('mkt_over'), brier('p_over_live'), brier('p_over_shadow')),
            ('avg P(over)  (actual %.3f)' % L.over.mean(), L.p_over_live.mean(), L.p_over_shadow.mean()),
            ('stat bias, proj - actual', (L.mean_live - L.actual).mean(), (L.mean_shadow - L.actual).mean())]
    t = '\n'.join(f'| {a} | {b:.4g} | {c:.4g} |' for a, b, c in rows)
    side = []
    for s, g in L.groupby(np.where(L.p_over_live >= .5, 'live leans Over', 'live leans Under')):
        side.append(f'| {s} | {len(g)} | {((g.p_over_live - g.over) ** 2).mean():.4f} | {((g.p_over_shadow - g.over) ** 2).mean():.4f} |')
    open(REPORT, 'w').write(f"""# Minutes shadow vs live ({L.date.min()} to {L.date.max()}, {L.date.nunique()} slates)

Shadow: model minutes pulled {PULL:.0%} toward last {RECENT} games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
{t}

Shadow minus live Brier: {dd.mean():+.4f} (95% by day {np.percentile(bs, 2.5):+.4f} to {np.percentile(bs, 97.5):+.4f}; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
{chr(10).join(side)}

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
""")
    print(open(REPORT).read())


def backfill(dates):
    for date in dates:
        D = f'slate/{mmdd(date)}'
        if not os.path.exists(f'{D}/min_override.json') or not os.path.exists(f'{D}/espn_box.csv'): continue
        live = sim(date, D, f'/tmp/msb/{mmdd(date)}/live', json.load(open(f'{D}/min_override.json')))
        shad = sim(date, D, f'/tmp/msb/{mmdd(date)}/shadow', shadow_override(D, date))
        m = compare(live, shad, D); print(date, len(m), flush=True)
        grade(date)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'run': run(sys.argv[2], sys.argv[3])
    elif cmd == 'grade': grade(sys.argv[2])
    elif cmd == 'report': report()
    elif cmd == 'backfill': backfill(sys.argv[2:])
