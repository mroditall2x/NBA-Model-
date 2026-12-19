"""Who moves first? (12/19, Deon: "be ahead of the lines"). Reads research/lines/history.csv.gz (line_history.py build).

  python3 line_lag.py      -> research/lines/lag_report.md (+ lag_props.csv, lag_games.csv)

PROPS: at each pull, compare the PrizePicks / Underdog line with the sportsbook consensus for the same player and stat.
  gap  = median sportsbook line - DFS line  (>= +0.5: books higher -> DFS Over; <= -0.5 -> DFS Under)
  same line: sportsbook no-vig Over chance (average) >= 0.56 -> Over, <= 0.44 -> Under
  Graded against the box score at the DFS line (flat 1.84x needs 54.3%). Also: did the DFS line move toward the
  books by the last pull before tip ("caught up")?
GAMES: Pinnacle vs the median of the other sportsbooks (spread, total) at each pull that has Pinnacle. Side = where
  Pinnacle is stronger than the soft books; graded at the soft median line, plus whether the soft books moved toward
  Pinnacle by the last pull.
"""
import os, glob
import numpy as np, pandas as pd

H = 'research/lines/history.csv.gz'
DFS = {'prizepicks': 'PP', 'underdog': 'UD'}
NOT_BOOK = {'prizepicks', 'underdog', 'dabble_us_dfs', 'parlayplay', 'pick6', 'betr_us_dfs', 'pinnacle', 'kalshi', 'novig'}
PARTS = {'PTS': ['PTS'], 'REB': ['REB'], 'AST': ['AST'], '3PM': ['3PM'], 'STL': ['STL'], 'BLK': ['BLK'],
         'PRA': ['PTS', 'REB', 'AST'], 'PR': ['PTS', 'REB'], 'PA': ['PTS', 'AST'], 'RA': ['REB', 'AST']}


def imp(p):
    p = np.asarray(p, float)
    with np.errstate(divide='ignore', invalid='ignore'):
        return np.where(p < 0, -p / (-p + 100), 100 / (p + 100))


def boxes():
    out = {}
    for f in glob.glob('slate/[0-9][0-9][0-9][0-9]/espn_box.csv'):
        md = f.split('/')[1]
        X = pd.read_csv(f)
        X = X[pd.to_numeric(X.minutes, errors='coerce').fillna(0) > 0]
        for r in X.to_dict('records'):
            out[(md, r['player'])] = r
    return out


def props(h, B):
    p = h[h.player.notna() & h.market.isin(PARTS)].copy()
    p['t'] = pd.to_datetime(p.pulled_at, utc=True); p['tipt'] = pd.to_datetime(p.tip, utc=True)
    p = p[p.t < p.tipt]
    ov = p[p.side == 'Over'].rename(columns={'price': 'po'})
    un = p[p.side == 'Under'][['md', 'pulled_at', 'game', 'market', 'player', 'book', 'point', 'price']].rename(columns={'price': 'pu'})
    x = ov.merge(un, on=['md', 'pulled_at', 'game', 'market', 'player', 'book', 'point'], how='left')
    bk = x[~x.book.isin(NOT_BOOK)].dropna(subset=['pu']).copy()
    # one main line per book: the pair closest to even
    bk['juice'] = (imp(bk.po) - imp(bk.pu)).__abs__()
    bk = bk.sort_values('juice').drop_duplicates(['md', 'pulled_at', 'market', 'player', 'book'])
    bk['nv'] = imp(bk.po) / (imp(bk.po) + imp(bk.pu))
    cons = bk.groupby(['md', 'pulled_at', 't', 'tipt', 'game', 'market', 'player']).agg(bline=('point', 'median'), nbooks=('book', 'nunique')).reset_index()
    rows = []
    for app, lab in DFS.items():
        d = x[x.book == app].drop_duplicates(['md', 'pulled_at', 'market', 'player'])[['md', 'pulled_at', 'market', 'player', 'point']].rename(columns={'point': 'dline'})
        m = cons.merge(d, on=['md', 'pulled_at', 'market', 'player'])
        same = bk.merge(d, on=['md', 'pulled_at', 'market', 'player'])
        same = same[same.point == same.dline].groupby(['md', 'pulled_at', 'market', 'player']).nv.mean().rename('nv_same').reset_index()
        m = m.merge(same, on=['md', 'pulled_at', 'market', 'player'], how='left')
        m['app'] = lab
        rows.append(m)
    M = pd.concat(rows)
    M = M[M.nbooks >= 2]
    M['gap'] = M.bline - M.dline
    M['sig'] = np.select([M.gap >= 0.5, M.gap <= -0.5, M.nv_same >= 0.56, M.nv_same <= 0.44],
                         ['Over', 'Under', 'Over', 'Under'], '')
    M['kind'] = np.where(M.gap.abs() >= 0.5, 'line gap', np.where(M.sig != '', 'same line, price', ''))
    # first and last pull of the day for each player/stat/app
    M = M.sort_values('t')
    first = M.groupby(['md', 'app', 'market', 'player']).head(1).set_index(['md', 'app', 'market', 'player'])
    last = M.groupby(['md', 'app', 'market', 'player']).tail(1).set_index(['md', 'app', 'market', 'player'])
    act = []
    for (md, app, st, pl), r in last.iterrows():
        b = B.get((md, pl))
        act.append(sum(b[c] for c in PARTS[st]) if b is not None else np.nan)
    last = last.assign(actual=act)
    first = first.join(last[['dline', 'actual']].rename(columns={'dline': 'dline_last'}))
    for F in (first, last):
        F['res'] = np.where(F.actual.isna() | (F.sig == '') | (F.actual == F.dline), '',
                            np.where((F.actual > F.dline) == (F.sig == 'Over'), 'W', 'L'))
    first['caught_up'] = np.where(first.sig == 'Over', first.dline_last > first.dline,
                                  np.where(first.sig == 'Under', first.dline_last < first.dline, False))
    first['moved_away'] = np.where(first.sig == 'Over', first.dline_last < first.dline,
                                   np.where(first.sig == 'Under', first.dline_last > first.dline, False))
    return first.reset_index(), last.reset_index()


def games(h):
    g = h[h.market.isin(['spreads', 'totals'])].copy()
    g['t'] = pd.to_datetime(g.pulled_at, utc=True); g['tipt'] = pd.to_datetime(g.tip, utc=True)
    g = g[g.t < g.tipt]
    g = g[((g.market == 'spreads') & (g.side == 'home')) | ((g.market == 'totals') & (g.side == 'Over'))]
    pin = g[g.book == 'pinnacle'].groupby(['md', 'pulled_at', 't', 'game', 'market']).point.median().rename('pin')
    soft = g[~g.book.isin(NOT_BOOK)].groupby(['md', 'pulled_at', 't', 'game', 'market']).point.median().rename('soft')
    m = pd.concat([pin, soft], axis=1).dropna().reset_index().sort_values('t')
    lastsoft = g[~g.book.isin(NOT_BOOK)].sort_values('t').groupby(['md', 'game', 'market', 'pulled_at']).point.median().reset_index()
    lastsoft = lastsoft.sort_values('pulled_at').groupby(['md', 'game', 'market']).tail(1).set_index(['md', 'game', 'market']).point.rename('soft_close')
    m = m.join(lastsoft, on=['md', 'game', 'market'])
    m['gap'] = m.pin - m.soft           # spreads: <0 Pinnacle has home stronger ; totals: >0 Pinnacle higher
    A = pd.read_csv('ats_log.csv'); A['md'] = A.date.str[5:7] + A.date.str[8:10]
    m = m.merge(A[['md', 'game', 'home_score', 'away_score']], on=['md', 'game'])
    sp = m.market == 'spreads'
    m['side'] = np.where(sp, np.where(m.gap < 0, 'home', np.where(m.gap > 0, 'away', '')), np.where(m.gap > 0, 'over', np.where(m.gap < 0, 'under', '')))
    marg = m.home_score - m.away_score; tot = m.home_score + m.away_score
    cov = np.where(sp, marg + m.soft, tot - m.soft)          # >0 home covered / over
    m['res'] = np.where((m.side == '') | (cov == 0), '', np.where((cov > 0) == m.side.isin(['home', 'over']), 'W', 'L'))
    mv = m.soft_close - m.soft
    m['followed'] = np.where(m.side == '', '', np.where(np.sign(mv) == np.sign(m.gap), 'toward', np.where(mv == 0, 'flat', 'away')))
    first = m.groupby(['md', 'game', 'market']).head(1)
    return first


def rec(x):
    w, l = (x.res == 'W').sum(), (x.res == 'L').sum()
    return w, l, (w / (w + l) if w + l else np.nan)


def main():
    h = pd.read_csv(H, low_memory=False)
    h['md'] = h.md.astype(str).str.zfill(4)
    B = boxes()
    first, last = props(h, B)
    G = games(h)
    os.makedirs('research/lines', exist_ok=True)
    first.to_csv('research/lines/lag_props_first.csv', index=False); last.to_csv('research/lines/lag_props_last.csv', index=False)
    G.to_csv('research/lines/lag_games.csv', index=False)
    md = ['# Who moves first? (line_lag.py)', '',
          f'Saved snapshots {h.md.min()}-{h.md.max()}. Props graded on espn_box.csv at the DFS line (1.84x needs 54.3%). '
          'One row per player/stat/app per day. Rules picked before looking: line gap 0.5+, or same line with books at 56%+.', '']
    for lab, F in (('Last pull before tip (what you could still bet)', last), ('First pull of the day', first)):
        md += [f'## Props: {lab}', '', '| app | signal | side | record | hit % |', '|---|---|---|---|---|']
        for app in ['PP', 'UD']:
            for kind in ['line gap', 'same line, price']:
                for side in ['Over', 'Under']:
                    x = F[(F.app == app) & (F.kind == kind) & (F.sig == side)]
                    w, l, p = rec(x)
                    if w + l: md.append(f'| {app} | {kind} | {side} | {w}-{l} | {p:.1%} |')
            x = F[(F.app == app) & (F.kind == 'line gap') & (F.gap.abs() >= 1)]
            w, l, p = rec(x)
            if w + l: md.append(f'| {app} | line gap 1+ | both | {w}-{l} | {p:.1%} |')
        md.append('')
    md += ['## Props: did the DFS line catch up to the books by the last pull? (first-pull signals)', '',
           '| app | signal | n | DFS moved toward books | moved away | record at the first-pull line |', '|---|---|---|---|---|---|']
    for app in ['PP', 'UD']:
        for kind in ['line gap', 'same line, price']:
            x = first[(first.app == app) & (first.kind == kind)]
            if len(x):
                w, l, p = rec(x)
                md.append(f'| {app} | {kind} | {len(x)} | {x.caught_up.mean():.0%} | {x.moved_away.mean():.0%} | {w}-{l} ({p:.1%}) |')
    md += ['', '## Games: Pinnacle vs the other sportsbooks (first pull with Pinnacle)', '',
           '| market | gap | n | soft books moved toward Pinnacle | away | record at the soft line |', '|---|---|---|---|---|---|']
    for mk in ['spreads', 'totals']:
        for lo, lab in ((0.5, '0.5+'), (1.0, '1+')):
            x = G[(G.market == mk) & (G.gap.abs() >= lo)]
            if len(x):
                w, l, p = rec(x)
                md.append(f'| {mk} | {lab} | {len(x)} | {(x.followed == "toward").mean():.0%} | {(x.followed == "away").mean():.0%} | {w}-{l} ({p:.1%}) |')
    open('research/lines/lag_report.md', 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md))


if __name__ == '__main__':
    main()
