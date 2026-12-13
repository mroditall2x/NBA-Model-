"""Join each slate's projected minutes to actual minutes. Out: research/minutes/minutes_joined.csv
model = pass-1 minutes (rotations after sim scaling), implied = market-implied from PRA/PTS line, final = 50/50 blend used by the card."""
import json, glob, os, sys, numpy as np, pandas as pd
sys.path.insert(0, '.')
from slate_names import norm
rows = []
for d in sorted(x for x in os.listdir('slate') if x.isdigit()):
    S = f'slate/{d}'
    if not os.path.exists(f'{S}/espn_box.csv'): continue
    date = f'2026-{d[:2]}-{d[2:]}'
    ov = json.load(open(f'{S}/min_override.json')); gap = json.load(open(f'{S}/min_gap.json'))
    B = pd.read_csv(f'{S}/board_all.csv'); B['k'] = B.player.map(norm)
    info = B.groupby('k').agg(player=('player', 'first'), team=('team', 'first'), game=('game', 'first'), board_min=('min', 'first'),
                              flags=('flags', lambda s: ';'.join(sorted(set(';'.join(s.fillna('').astype(str)).split(';')) - {''}))))
    box = pd.read_csv(f'{S}/espn_box.csv'); box['k'] = box.player.map(norm)
    act = box.groupby('k').minutes.sum()
    played_games = set(box.game)
    ret = {}
    fr = f'slate/{date}_returning.json'
    if os.path.exists(fr):
        for tm, L in json.load(open(fr)).items():
            for r in L: ret[norm(r['player'])] = r.get('missed')
    for k, r in info.iterrows():
        if r.game not in played_games or k not in ov or k not in gap: continue
        g = gap[k]; o = ov[k]
        model = o - g / 2 if (o - g / 2 + g) <= 40 else None
        if model is None:   # implied capped at 40: ov = .5m + 20
            model = 2 * o - 40
        rows.append(dict(date=date, player=r.player, team=r.team, game=r.game, model=round(model, 1), implied=round(model + g, 1),
                         final=o, board_min=r.board_min, actual=act.get(k, 0.0), played=k in act.index and act.get(k, 0) > 0,
                         starter='starter' in r['flags'], returning=k in ret, flags=r['flags']))
df = pd.DataFrame(rows)
df.to_csv('research/minutes/minutes_joined.csv', index=False)
print(len(df), 'player-games;', df.played.mean().round(3), 'played; dates', df.date.min(), df.date.max())

# add game context: market spread (abs, from the player's side), actual final margin
import numpy as np
ctx = []
for d in sorted(x for x in os.listdir('slate') if x.isdigit()):
    S = f'slate/{d}'
    if not os.path.exists(f'{S}/games.csv') or not os.path.exists(f'{S}/espn_box.csv'): continue
    G = pd.read_csv(f'{S}/games.csv'); box = pd.read_csv(f'{S}/espn_box.csv')
    pts = box.groupby(['game', 'team']).PTS.sum()
    for g in G.itertuples():
        a, h = g.game.split('@')
        sp = g.mkt_spread_home if pd.notna(g.mkt_spread_home) else g.model_spread_home
        for tm, side_sp in ((h, sp), (a, -sp)):
            opp = a if tm == h else h
            m = pts.get((g.game, tm), np.nan) - pts.get((g.game, opp), np.nan)
            ctx.append(dict(date=f'2026-{d[:2]}-{d[2:]}', game=g.game, team=tm, team_spread=side_sp, final_margin=m, total=g.mkt_total))
C = pd.DataFrame(ctx)
df = df.merge(C, on=['date', 'game', 'team'], how='left')
# back-to-back from hoopR schedule of team games (played the previous day)
dates = df.groupby('team').date.apply(set).to_dict()
df.to_csv('research/minutes/minutes_joined.csv', index=False)
print('with context:', df.team_spread.notna().mean().round(3))
