"""Full-game shadow model (12/19, Deon: "full games as good as props"). TRACKING ONLY, no units.

Idea: the market already prices injuries, so a full-game number only helps if it reads tonight's roster better
than the team-level sim does. This builds the spread from:
  1. team strength (opponent-adjusted margin, ridge "SRS"), recency weighted, current season + last season at half weight
  2. a roster adjustment: for every player, (tonight's projected minutes - his average minutes in the games behind
     that strength) / 48 x his on/off impact (on-court margin per 48 minus off-court margin per 48, shrunk hard
     toward 0). Out players (0 min), bigger roles and traded players (new team: 0 base minutes; old team: 0 tonight)
     all go through the same term.
  3. home court from the same window.
Total: same ridge on points scored/allowed (offense/defense), no roster term yet.

Usage:
  python3 fullgame_shadow.py slate/1218            -> writes slate/1218/fullgame_shadow.csv (pre-game; minutes from the slate)
  python3 fullgame_shadow.py replay                -> replays every saved slate vs ats_log.csv, writes research/fullgame/replay.csv
"""
import json, os, sys, glob
import numpy as np, pandas as pd

ROOT = os.environ.get('NBA_DATA', '/home/claude/nba/repo/nba')
HL_DAYS = 45          # recency half-life for team strength
PREV_W = 0.5          # last season weight
RIDGE = 8.0           # team-strength shrink (games-equivalent at 0)
K_MIN = float(os.environ.get('FG_KMIN', 3000))       # on/off shrink: impact x on_min / (on_min + K_MIN)
IMPACT_CAP = 12.0     # per-48 cap on shrunk on/off


def load():
    P, T = [], []
    for s in (2026, 2027):
        f = f'{ROOT}/player_box/parquet/player_box_{s}.parquet'
        if os.path.exists(f): P.append(pd.read_parquet(f))
    p = pd.concat(P)
    p = p[(p.season_type == 2)].copy()
    p['game_date'] = pd.to_datetime(p.game_date)
    p['min'] = pd.to_numeric(p.minutes, errors='coerce').fillna(0)
    p['pm'] = pd.to_numeric(p.plus_minus, errors='coerce').fillna(0)
    p = p.rename(columns={'team_abbreviation': 'team', 'opponent_team_abbreviation': 'opp', 'athlete_display_name': 'name'})
    p['margin'] = p.team_score.astype(float) - p.opponent_team_score.astype(float)
    g = p.drop_duplicates(['game_id', 'team'])[['game_id', 'season', 'game_date', 'team', 'opp', 'home_away', 'team_score', 'opponent_team_score', 'margin']]
    g = g[g.home_away == 'home'].rename(columns={'team': 'home', 'opp': 'away', 'team_score': 'hs', 'opponent_team_score': 'as_'})
    g['hs'] = g.hs.astype(float); g['as_'] = g.as_.astype(float)
    return p[p['min'] > 0], g


def weights(g, asof):
    cur = g.season.max() if len(g) else 2027
    age = (asof - g.game_date).dt.days.values
    w = 0.5 ** (age / HL_DAYS)
    return w * np.where(g.season.values < cur, PREV_W, 1.0)


def ridge_ratings(g, w, y_home, teams):
    """y = h + r_home - r_away (spread) ; returns ratings dict and h."""
    idx = {t: i for i, t in enumerate(teams)}
    n = len(teams)
    X = np.zeros((len(g), n + 1))
    for k, (h, a) in enumerate(zip(g.home, g.away)):
        X[k, idx[h]] += 1; X[k, idx[a]] -= 1
    X[:, n] = 1
    W = np.sqrt(w)[:, None]
    A = (X * W).T @ (X * W) + np.diag([RIDGE] * n + [0.01])
    b = (X * W).T @ (y_home * np.sqrt(w))
    sol = np.linalg.solve(A, b)
    return {t: sol[idx[t]] for t in teams}, sol[n]


def ridge_offdef(g, w, teams):
    """points: hs = mu + hpts + off_home + def_away ; as = mu + off_away + def_home"""
    idx = {t: i for i, t in enumerate(teams)}; n = len(teams)
    rows, y, ww = [], [], []
    for (h, a, hs, as_), wi in zip(g[['home', 'away', 'hs', 'as_']].values, w):
        r = np.zeros(2 * n + 2); r[idx[h]] = 1; r[n + idx[a]] = 1; r[2 * n] = 1; r[2 * n + 1] = 1; rows.append(r); y.append(hs); ww.append(wi)
        r = np.zeros(2 * n + 2); r[idx[a]] = 1; r[n + idx[h]] = 1; r[2 * n] = 1; rows.append(r); y.append(as_); ww.append(wi)
    X = np.array(rows); y = np.array(y); W = np.sqrt(np.array(ww))[:, None]
    A = (X * W).T @ (X * W) + np.diag([RIDGE] * (2 * n) + [0.01, 0.01])
    sol = np.linalg.solve(A, (X * W).T @ (y * W[:, 0]))
    return {t: sol[idx[t]] for t in teams}, {t: sol[n + idx[t]] for t in teams}, sol[2 * n], sol[2 * n + 1]


def onoff(p, g, asof):
    """shrunk on/off per 48 for every player, from games before asof (weighted like the team window)."""
    gg = g[g.game_date < asof]
    w = pd.Series(weights(gg, asof), index=gg.game_id.values)
    x = p[p.game_date < asof].copy()
    x['w'] = x.game_id.map(w).fillna(0)
    x['tm'] = x.margin  # team margin for that game
    x['off_m'] = (48 - x['min']).clip(lower=0)
    # team games the player missed while on that team count as full off-court time
    agg = x.groupby(['athlete_id']).apply(lambda d: pd.Series(dict(
        on_min=(d.w * d['min']).sum(), on_pm=(d.w * d.pm).sum(),
        off_min=(d.w * d.off_m).sum(), off_pm=(d.w * (d.tm - d.pm)).sum(), raw_min=d['min'].sum())), include_groups=False)
    on48 = 48 * agg.on_pm / agg.on_min.clip(lower=1)
    off48 = 48 * agg.off_pm / agg.off_min.clip(lower=1)
    imp = (on48 - off48) * agg.raw_min / (agg.raw_min + K_MIN)
    return imp.clip(-IMPACT_CAP, IMPACT_CAP)


def base_minutes(p, g, asof, team):
    """player's weighted average minutes per team game in the window (0 in games he missed)."""
    gg = g[(g.game_date < asof) & ((g.home == team) | (g.away == team))]
    if not len(gg): return pd.Series(dtype=float)
    w = pd.Series(weights(gg, asof), index=gg.game_id.values)
    x = p[(p.team == team) & p.game_id.isin(gg.game_id)]
    s = x.groupby('athlete_id').apply(lambda d: (d['min'] * d.game_id.map(w)).sum(), include_groups=False)
    return s / w.sum()


def tonight_minutes(D, date):
    """{team: {name: minutes}} from the slate's rotation file, minutes overridden by min_override.json."""
    rot = f'slate/{date}_rotations.json'
    R = json.load(open(rot)) if os.path.exists(rot) else {}
    ov = json.load(open(f'{D}/min_override.json')) if os.path.exists(f'{D}/min_override.json') else {}
    # a traded player can sit in two teams' rotation lists: keep the team the prop board has him on
    home = {}
    if os.path.exists(f'{D}/board_all.csv'):
        b = pd.read_csv(f'{D}/board_all.csv', usecols=['team', 'player'])
        home = dict(zip(b.player, b.team))
    seen = {}
    for t, d in R.items():
        for n in d: seen.setdefault(n, []).append(t)
    out = {}
    for t, d in R.items():
        out[t] = {n: float(ov.get(n.lower(), m)) for n, m in d.items()
                  if len(seen[n]) == 1 or home.get(n, t) == t}
    return out


class Model:
    def __init__(self, p, g):
        self.p, self.g = p, g
        self.id2name = p.drop_duplicates('athlete_id').set_index('athlete_id').name
        self.name2id = {v.lower(): k for k, v in p.sort_values('game_date').drop_duplicates('athlete_id', keep='last').set_index('athlete_id').name.items()}

    def slate(self, asof, games, mins):
        g = self.g[self.g.game_date < asof]
        g = g[g.season >= g.season.max() - 1]
        w = weights(g, asof)
        teams = sorted(set(g.home) | set(g.away))
        R, hca = ridge_ratings(g, w, g.margin.values if 'margin' in g else (g.hs - g.as_).values, teams)
        OFF, DEF, mu, hpts = ridge_offdef(g, w, teams)
        imp = onoff(self.p, self.g, asof)
        rows = []
        for home, away, spread, total in games:
            adj = {}
            det = {}
            for t in (home, away):
                bm = base_minutes(self.p, self.g, asof, t)
                tm = mins.get(t, {})
                tonight = {}
                for n, m in tm.items():
                    pid = self.name2id.get(n.lower())
                    if pid is not None: tonight[pid] = m
                a, moves = 0.0, []
                for pid in set(bm.index) | set(tonight):
                    d = tonight.get(pid, 0.0) - float(bm.get(pid, 0.0))
                    i = float(imp.get(pid, 0.0))
                    c = d / 48 * i
                    a += c
                    if abs(c) >= 0.75: moves.append(f"{self.id2name.get(pid, pid)} {d:+.0f}m x {i:+.1f}")
                adj[t] = a if tm else 0.0
                det[t] = '; '.join(moves) if tm else 'no minutes file'
            base = hca + R.get(home, 0) - R.get(away, 0)
            margin = base + adj[home] - adj[away]
            tot = 2 * mu + hpts + OFF.get(home, 0) + DEF.get(away, 0) + OFF.get(away, 0) + DEF.get(home, 0)
            rows.append(dict(game=f'{away}@{home}', home=home, away=away, mkt_spread_home=spread, mkt_total=total,
                             base_spread_home=round(-base, 1), roster_adj=round(adj[home] - adj[away], 1),
                             shadow_spread_home=round(-margin, 1), shadow_total=round(tot, 1),
                             edge=round(spread - (-margin), 1) if spread is not None else None,
                             home_moves=det[home], away_moves=det[away]))
        return pd.DataFrame(rows)


def slate_date(D):
    md = os.path.basename(D.rstrip('/'))   # 2026-27 season: Aug-Dec = 2026, Jan-Jul = 2027
    return pd.Timestamp(f"{2026 if int(md[:2]) >= 8 else 2027}-{md[:2]}-{md[2:]}")


def run_slate(D, M=None):
    if M is None: M = Model(*load())
    asof = slate_date(D)
    L = json.load(open(f'{D}/lines.json'))['games']
    games = [(x['home'], x['away'], x.get('home_spread'), x.get('total')) for x in L]
    mins = tonight_minutes(D, asof.strftime('%Y-%m-%d'))
    return M.slate(asof, games, mins)


def replay():
    M = Model(*load())
    A = pd.read_csv('ats_log.csv')
    out = []
    for D in sorted(glob.glob('slate/[0-9][0-9][0-9][0-9]')):
        if not os.path.exists(f'{D}/lines.json'): continue
        asof = slate_date(D)
        try:
            S = run_slate(D, M)
        except Exception as e:
            print(D, 'fail', e); continue
        S['date'] = asof.strftime('%Y-%m-%d')
        out.append(S)
        print(D, len(S))
    S = pd.concat(out)
    m = S.merge(A[['date', 'game', 'home_score', 'away_score', 'home_spread', 'total', 'final_total', 'model_edge', 'model_ats', 'skip_note']], on=['date', 'game'])
    os.makedirs('research/fullgame', exist_ok=True)
    m.to_csv('research/fullgame/replay.csv', index=False)
    return m


if __name__ == '__main__':
    if sys.argv[1] == 'replay':
        replay()
    else:
        D = sys.argv[1].rstrip('/')
        S = run_slate(D)
        S.to_csv(f'{D}/fullgame_shadow.csv', index=False)
        print(S[['game', 'mkt_spread_home', 'shadow_spread_home', 'roster_adj', 'edge', 'mkt_total', 'shadow_total']].to_string(index=False))
