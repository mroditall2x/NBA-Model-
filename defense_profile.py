"""What defenses actually allow (12/13/26). TEST ONLY: never changes card.csv or board.csv.

Idea (BigHatProps / CourtAI, GSW vs pick-and-roll ball handlers -2.7 PTS/36, +1.3 AST/36): judge a defense by how far it
pushes players off THEIR OWN numbers, split by the kind of player, not by G/F/C. The old G/F/C factor (dvp.py) is OFF
because the 10/23-10/30 replay showed it hurt the card; this is the sharper version, tested the same way.

1. Player types from ESPN play-by-play shot tags (no Synergy feed): last season + this season, shots before the slate date.
     PnR handler     AST/36 >= 6.5 and pull-up/step-back/driving share >= 40%
     Shot creator    pull-up/step-back/driving share >= 45%
     Post big        turnaround/hook/fadeaway share >= 18%
     Rim/roll big    cuts/lobs/putbacks/tips >= 30%, or REB/36 >= 10 with under 25% threes
     Spot-up shooter 3PA share >= 45%
     Connector       everyone else
2. Every player-game (10+ min) vs that player's own average from his PRIOR games that season (5+ games), per 36 minutes.
3. For each of the 30 defenses x 6 types: minute-weighted average gap, shrunk toward half of last season's gap
   with 360 minutes (~12 games) of weight. Factor = 1 + gap / league per-36 average for that type.

  python3 defense_profile.py build DATE DIR     # DIR/def_profile.csv (all 30 teams) + defense_report.md
  python3 defense_profile.py run DATE DIR       # after the live board: DIR/def_shadow.csv (shadow mean / P(over))
  python3 defense_profile.py grade DATE         # after espn_box.py: def_shadow_log.csv + def_shadow_report.md
  python3 defense_profile.py backfill DIR...    # past slates (slate/MMDD), factors from games before each date only
"""
import sys, os
import numpy as np, pandas as pd
from scipy.stats import norm as N
from slate_names import norm

ROOT = os.environ.get('NBA_DATA', 'repo/nba')
STATS = ['PTS', 'REB', 'AST', '3PM', 'STL', 'BLK']
BOX = {'points': 'PTS', 'rebounds': 'REB', 'assists': 'AST', 'three_point_field_goals_made': '3PM', 'steals': 'STL', 'blocks': 'BLK'}
COMBO = {'PTS': ['PTS'], 'REB': ['REB'], 'AST': ['AST'], '3PM': ['3PM'], 'FG3M': ['3PM'], 'STL': ['STL'], 'BLK': ['BLK'],
         'PA': ['PTS', 'AST'], 'PR': ['PTS', 'REB'], 'RA': ['REB', 'AST'], 'PRA': ['PTS', 'REB', 'AST'], 'SB': ['STL', 'BLK']}
DISP = {'PTS': 3.0, 'REB': 1.6, 'AST': 1.6, '3PM': 1.3, 'STL': 1.1, 'BLK': 1.1}   # variance/mean, for the shadow P(over) shift
NBA = {'ATL', 'BOS', 'BKN', 'CHA', 'CHI', 'CLE', 'DAL', 'DEN', 'DET', 'GS', 'HOU', 'IND', 'LAC', 'LAL', 'MEM', 'MIA', 'MIL', 'MIN',
       'NO', 'NY', 'OKC', 'ORL', 'PHI', 'PHX', 'POR', 'SAC', 'SA', 'TOR', 'UTAH', 'WSH'}
TYPES = ['PnR handler', 'Shot creator', 'Spot-up shooter', 'Connector', 'Post big', 'Rim/roll big']
K_MIN, MIN_PRIOR, PRIOR_W, CAP = 360.0, 5, 0.5, 0.15   # factors capped at +/-15% (threes were swinging 0.6-2.1)
SEASONS = (2026, 2027)            # hoopR season = year it ends: 2026 = 2025-26 (prior), 2027 = 2026-27 (current)
LOG, REPORT, TEAM_REPORT = 'def_shadow_log.csv', 'def_shadow_report.md', 'defense_report.md'
_cache = {}


def mmdd(date): return date[5:7] + date[8:10]
def date_of(D):
    md = D.rstrip('/')[-4:]; return f"{2026 if int(md[:2]) >= 9 else 2027}-{md[:2]}-{md[2:]}"


def load():
    if 'box' in _cache: return _cache['box'], _cache['pbp']
    fr = []
    for yr in SEASONS:
        b = pd.read_parquet(f'{ROOT}/player_box/parquet/player_box_{yr}.parquet')
        b = b[b.season_type == 2].copy(); b['yr'] = yr
        b['min'] = pd.to_numeric(b.minutes, errors='coerce')
        for c, s in BOX.items(): b[s] = pd.to_numeric(b[c], errors='coerce')
        b['date'] = b.game_date.astype(str).str[:10]
        fr.append(b[['yr', 'date', 'game_id', 'athlete_id', 'athlete_display_name', 'team_abbreviation',
                     'opponent_team_abbreviation', 'min'] + STATS])
    box = pd.concat(fr).dropna(subset=['min'])
    box = box[(box['min'] > 0) & box.opponent_team_abbreviation.isin(NBA)]
    fr = []
    for yr in SEASONS:
        p = pd.read_parquet(f'{ROOT}/pbp/parquet/play_by_play_{yr}.parquet',
                            columns=['game_date', 'season_type', 'shooter_player_id', 'is_field_goal', 'type_text', 'points_attempted',
                                     'is_pullup', 'is_step_back', 'is_driving', 'is_cutting', 'is_alley_oop', 'is_putback', 'is_tip',
                                     'is_turnaround', 'is_fadeaway', 'is_assisted', 'is_made_shot'])
        p = p[(p.season_type == 2) & (p.is_field_goal == True) & p.shooter_player_id.notna()].copy()
        p['date'] = p.game_date.astype(str).str[:10]; fr.append(p)
    pbp = pd.concat(fr)
    t = pbp.type_text.fillna('')
    f = lambda c: pbp[c].fillna(False).astype(bool)
    pbp['create'] = f('is_pullup') | f('is_step_back') | (f('is_driving') & ~f('is_cutting'))
    pbp['rim'] = f('is_cutting') | f('is_alley_oop') | f('is_putback') | f('is_tip') | t.str.contains('Putback|Tip')
    pbp['post'] = f('is_turnaround') | f('is_fadeaway') | t.str.contains('Hook')
    pbp['three'] = pd.to_numeric(pbp.points_attempted, errors='coerce') == 3
    pbp['pid'] = pd.to_numeric(pbp.shooter_player_id, errors='coerce')
    _cache['box'], _cache['pbp'] = box, pbp[['date', 'pid', 'create', 'rim', 'post', 'three']]
    return _cache['box'], _cache['pbp']


def player_types(box, pbp, date):
    """One type per player, from shots and box before `date` (this season counted double)."""
    s = pbp[pbp.date < date].copy(); s['w'] = np.where(s.date >= '2026-09-01', 2.0, 1.0)
    for c in ('create', 'rim', 'post', 'three'): s[c] = s[c] * s.w
    sh = s.groupby('pid')[['w', 'create', 'rim', 'post', 'three']].sum()
    sh = sh[sh.w >= 100]
    for c in ('create', 'rim', 'post', 'three'): sh[c] = sh[c] / sh.w
    b = box[box.date < date].copy(); b['w'] = np.where(b.yr == SEASONS[-1], 2.0, 1.0)
    for c in ('min', 'AST', 'REB'): b[c + 'w'] = b[c] * b.w
    r = b.groupby('athlete_id')[['minw', 'ASTw', 'REBw']].sum()
    r = r[r.minw > 0]; r['ast36'] = 36 * r.ASTw / r.minw; r['reb36'] = 36 * r.REBw / r.minw
    r.index = pd.to_numeric(r.index, errors='coerce')
    x = sh.join(r[['ast36', 'reb36']], how='inner')
    t = np.select([(x.ast36 >= 6.5) & (x.create >= .40), x.create >= .45, x.post >= .18,
                   (x.rim >= .30) | ((x.reb36 >= 10) & (x.three < .25)), x.three >= .45],
                  ['PnR handler', 'Shot creator', 'Post big', 'Rim/roll big', 'Spot-up shooter'], 'Connector')
    return pd.Series(t, index=x.index, name='ptype'), x


def gaps(box, types, date):
    """Each player-game's per-36 gap vs his own prior games that season."""
    full = box[(box.date < date) & (box['min'] >= 10)].sort_values(['yr', 'athlete_id', 'date']).copy()
    gf = full.groupby(['yr', 'athlete_id'])
    full['n'] = gf.cumcount(); full['pm'] = gf['min'].cumsum() - full['min']
    for s in STATS:
        full['base_' + s] = 36 * (gf[s].cumsum() - full[s]) / full.pm
        full['gap_' + s] = 36 * full[s] / full['min'] - full['base_' + s]
    full = full[full.n >= MIN_PRIOR].copy()
    full['ptype'] = pd.to_numeric(full.athlete_id, errors='coerce').map(types)
    return full.dropna(subset=['ptype'])


def build(date, D=None):
    box, pbp = load()
    types, feats = player_types(box, pbp, date)
    G = gaps(box, types, date)
    rows = []
    for (yr, opp, pt), x in G.groupby(['yr', 'opponent_team_abbreviation', 'ptype']):
        r = {'yr': yr, 'team': opp, 'ptype': pt, 'games': len(x), 'minutes': x['min'].sum()}
        for s in STATS:
            r['gap_' + s] = np.average(x['gap_' + s], weights=x['min'])
            r['below_' + s] = (x['gap_' + s] < 0).mean()
        rows.append(r)
    T = pd.DataFrame(rows)
    lg = G[G.yr == SEASONS[-1]].groupby('ptype').apply(lambda x: pd.Series({s: np.average(x['base_' + s], weights=x['min']) for s in STATS}))
    cur, prev = T[T.yr == SEASONS[-1]].set_index(['team', 'ptype']), T[T.yr == SEASONS[0]].set_index(['team', 'ptype'])
    idx = pd.MultiIndex.from_product([sorted(NBA), TYPES], names=['team', 'ptype'])
    out = pd.DataFrame(index=idx)
    out['games'] = cur.games.reindex(idx).fillna(0).astype(int)
    m = cur.minutes.reindex(idx).fillna(0)
    for s in STATS:
        prior = PRIOR_W * prev['gap_' + s].reindex(idx).fillna(0)
        adj = (m * cur['gap_' + s].reindex(idx).fillna(0) + K_MIN * prior) / (m + K_MIN)
        out['raw_' + s] = cur['gap_' + s].reindex(idx).round(2)
        out['gap_' + s] = adj.round(2)
        out['f_' + s] = (1 + adj / out.index.get_level_values('ptype').map(lg[s]).values).clip(1 - CAP, 1 + CAP).round(3)
        out['below_' + s] = cur['below_' + s].reindex(idx).round(2)
    out = out.reset_index()
    pt = types.rename('ptype').to_frame().join(feats)
    if D:
        out.to_csv(f'{D}/def_profile.csv', index=False)
        names = box.drop_duplicates('athlete_id', keep='last').set_index(pd.to_numeric(box.drop_duplicates('athlete_id', keep='last').athlete_id, errors='coerce')).athlete_display_name
        pt.assign(player=pt.index.map(names)).to_csv(f'{D}/player_types.csv')
    return out, pt


def team_report(out, pt, date):
    L = [f"# What defenses actually allow - all 30 teams (games before {date})\n",
         "Per 36 minutes vs each player's OWN prior average that season, by player type. Shrunk toward half of last season's",
         "number with ~12 games of weight, so small samples barely move. Factor 1.06 = that type plays 6% above his norm.",
         "`raw` = this season unshrunk; `n` = player-games this season; `below` = share of games under his norm.\n",
         "Player types: " + ', '.join(f"{t} {int((pt.ptype == t).sum())}" for t in TYPES) + "\n"]
    for s, lab in (('PTS', 'Points'), ('AST', 'Assists'), ('REB', 'Rebounds'), ('3PM', 'Threes')):
        x = out[out.games >= 8].copy(); x['p'] = (x['f_' + s] - 1) * 100
        L.append(f"## {lab}: biggest matchups (8+ player-games)\n\n| defense | type | n | per 36 vs norm (raw) | factor | below norm |\n|---|---|---|---|---|---|")
        for _, r in pd.concat([x.nsmallest(6, 'p'), x.nlargest(6, 'p')]).iterrows():
            L.append(f"| {r.team} | {r.ptype} | {r.games} | {r['gap_' + s]:+.1f} ({r['raw_' + s]:+.1f}) | {r['f_' + s]:.3f} | {r['below_' + s]:.0%} |")
        L.append('')
    L.append("## Every team: points factor by type\n\n| defense | " + ' | '.join(TYPES) + " |\n|---|" + '---|' * len(TYPES))
    for tm, x in out.groupby('team'):
        x = x.set_index('ptype')
        L.append(f"| {tm} | " + ' | '.join(f"{x.loc[t, 'f_PTS']:.2f} ({x.loc[t, 'games']})" for t in TYPES) + " |")
    L.append("\n## Every team: assists factor by type\n\n| defense | " + ' | '.join(TYPES) + " |\n|---|" + '---|' * len(TYPES))
    for tm, x in out.groupby('team'):
        x = x.set_index('ptype')
        L.append(f"| {tm} | " + ' | '.join(f"{x.loc[t, 'f_AST']:.2f}" for t in TYPES) + " |")
    L.append("\n## Every team: rebounds factor by type\n\n| defense | " + ' | '.join(TYPES) + " |\n|---|" + '---|' * len(TYPES))
    for tm, x in out.groupby('team'):
        x = x.set_index('ptype')
        L.append(f"| {tm} | " + ' | '.join(f"{x.loc[t, 'f_REB']:.2f}" for t in TYPES) + " |")
    open(TEAM_REPORT, 'w').write('\n'.join(L) + '\n')


def run(date, D):
    prof, pt = build(date, D)
    bd = pd.read_csv(f'{D}/board.csv').dropna(subset=['p_over', 'mean'])
    box, _ = load()
    last = box[box.date < date].sort_values('date').drop_duplicates('athlete_id', keep='last')
    pid = {norm(n): pd.to_numeric(a, errors='coerce') for n, a in zip(last.athlete_display_name, last.athlete_id)}
    P = prof.set_index(['team', 'ptype'])
    rows = []
    for _, r in bd.iterrows():
        a, h = r.game.split('@'); opp = h if r.team == a else a
        typ = pt.ptype.get(pid.get(norm(r.player)))
        parts = COMBO.get(r.stat)
        if typ is None or parts is None or (opp, typ) not in P.index: f = 1.0; typ = typ or ''
        else:
            # combo factor weighted by the type's typical mix (approximated by the factors' own stats)
            f = float(np.mean([P.loc[(opp, typ), 'f_' + s] for s in parts])) if len(parts) == 1 else \
                float(sum(P.loc[(opp, typ), 'f_' + s] * W for s, W in zip(parts, [{'PTS': 3, 'REB': 1, 'AST': 1, '3PM': 1, 'STL': .3, 'BLK': .3}[s] for s in parts])) /
                      sum({'PTS': 3, 'REB': 1, 'AST': 1, '3PM': 1, 'STL': .3, 'BLK': .3}[s] for s in parts))
        m2 = r['mean'] * f
        sd = max(1.0, np.sqrt(r['mean'] * max(DISP[s] for s in parts))) if parts else 1.0
        po = float(np.clip(r.p_over, .005, .995))
        p2 = float(N.cdf(N.ppf(po) + (m2 - r['mean']) / sd))
        rows.append({'game': r.game, 'player': r.player, 'stat': r.stat, 'line': r.line, 'opp': opp, 'ptype': typ, 'factor': round(f, 3),
                     'mean_live': r['mean'], 'p_over_live': r.p_over, 'mkt_over': r.get('mkt_over', np.nan),
                     'mean_shadow': round(m2, 2), 'p_over_shadow': round(p2, 3)})
    m = pd.DataFrame(rows); m.to_csv(f'{D}/def_shadow.csv', index=False)
    print(f'defense shadow: {len(m)} props, {(m.factor != 1).sum()} adjusted, avg |factor-1| {(m.factor - 1).abs().mean():.3f}')
    return m


def grade(date):
    D = f'slate/{mmdd(date)}'
    if not os.path.exists(f'{D}/def_shadow.csv') or not os.path.exists(f'{D}/espn_box.csv'):
        print('defense shadow grade: nothing to grade for', date); return
    m = pd.read_csv(f'{D}/def_shadow.csv'); b = pd.read_csv(f'{D}/espn_box.csv'); b['k'] = b.player.map(norm)
    b = b.groupby('k').sum(numeric_only=True)
    m['k'] = m.player.map(norm); m = m[m.k.isin(b.index)].copy()
    m['actual_min'] = m.k.map(b.minutes)
    m['actual'] = [b.loc[k, COMBO[s]].sum() if s in COMBO else np.nan for k, s in zip(m.k, m.stat)]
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
    A = L[L.factor != 1]
    brier = lambda X, c: ((X[c] - X.over) ** 2).mean()
    rng = np.random.default_rng(1); ud = A.date.unique(); idx = {x: np.where(A.date == x)[0] for x in ud}
    dd = (((A.p_over_shadow - A.over) ** 2) - ((A.p_over_live - A.over) ** 2)).values
    bs = [dd[np.concatenate([idx[x] for x in rng.choice(ud, len(ud))])].mean() for _ in range(1000)] if len(ud) > 1 else [0]
    flip = A[(A.p_over_live >= .5) != (A.p_over_shadow >= .5)]
    right = lambda X, c: ((X[c] >= .5) == (X.over == 1)).mean()
    big = A[(A.factor - 1).abs() >= .03]
    rows = [('props graded (adjusted by the factor)', len(A), len(A)),
            ('Brier, adjusted props (lower = better; market %.4f)' % brier(A, 'mkt_over'), brier(A, 'p_over_live'), brier(A, 'p_over_shadow')),
            ('right side, adjusted props', right(A, 'p_over_live'), right(A, 'p_over_shadow')),
            ('right side, factor 3%%+ (n=%d)' % len(big), right(big, 'p_over_live'), right(big, 'p_over_shadow')),
            ('avg P(over)  (actual %.3f)' % A.over.mean(), A.p_over_live.mean(), A.p_over_shadow.mean()),
            ('stat bias, proj - actual', (A.mean_live - A.actual).mean(), (A.mean_shadow - A.actual).mean())]
    t = '\n'.join(f'| {a} | {b:.4g} | {c:.4g} |' for a, b, c in rows)
    ty = '\n'.join(f'| {k} | {len(g)} | {brier(g, "p_over_live"):.4f} | {brier(g, "p_over_shadow"):.4f} |' for k, g in A.groupby('ptype'))
    fr = f"{((flip.p_over_shadow >= .5) == (flip.over == 1)).mean():.1%}" if len(flip) else 'n/a'
    open(REPORT, 'w').write(f"""# Defense-by-player-type shadow vs live ({L.date.min()} to {L.date.max()}, {L.date.nunique()} slates)

Shadow: live mean x factor (opponent vs the player's type, per 36 vs his own norm). Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
{t}

Shadow minus live Brier: {dd.mean():+.4f} (95% by day {np.percentile(bs, 2.5):+.4f} to {np.percentile(bs, 97.5):+.4f}; below 0 = shadow better)
Sides flipped by the factor: {len(flip)}; shadow side won {fr}

| player type | n | live Brier | shadow Brier |
|---|---|---|---|
{ty}

Turn on live only if Brier stays better and the 95% range sits below 0 over 2+ weeks of live (not backfilled) slates.
""")
    print(open(REPORT).read())


def backfill(dirs):
    for D in dirs:
        if not os.path.exists(f'{D}/board.csv') or not os.path.exists(f'{D}/espn_box.csv'): continue
        date = date_of(D); run(date, D); grade(date)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'build':
        o, p = build(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None); team_report(o, p, sys.argv[2])
    elif cmd == 'run':
        m = run(sys.argv[2], sys.argv[3])
        team_report(*build(sys.argv[2]), sys.argv[2])
    elif cmd == 'grade': grade(sys.argv[2])
    elif cmd == 'report': report()
    elif cmd == 'backfill': backfill(sys.argv[2:])
