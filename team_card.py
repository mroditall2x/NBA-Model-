"""By-team list ("team card"), 12/23/26 (Deon: same fixes as the main card, everywhere).
run_day.py calls select(pool) with its filtered board; research/team_card_replay.py replays old vs new on saved slates.
New rules (the main card's 12/16-12/18 rules):
  price   = book price for our side, nothing worse than MAX_JUICE (-134 = 1.75x); junk feed prices (|odds| < 100) dropped
  Overs   need the model 6+ points over that price's break-even (edge_be >= .06)
  Unders  need edge_be .10 to .16 (16+ = minutes probably wrong), at most U_TEAM per team
  order   Overs first, then Unders, best model chance first; up to N_TEAM per team, one prop per player
"""
import numpy as np, pandas as pd

MAX_JUICE, N_TEAM, U_TEAM = -134, 4, 2
O_EDGE, U_LO, U_HI = 0.06, 0.10, 0.16


def priced(pool):
    p = pool.copy()
    p['price'] = np.where(p.side == 'More', p.o, p.u)
    p = p[p.price.abs() >= 100]
    p['need'] = np.where(p.price > 0, 100 / (p.price + 100), p.price.abs() / (p.price.abs() + 100))
    p['edge_be'] = (p.model - p.need).round(4)
    return p


def select(pool):
    p = priced(pool)
    p = p[(p.price >= MAX_JUICE) & (((p.side == 'More') & (p.edge_be >= O_EDGE)) | ((p.side == 'Less') & (p.edge_be >= U_LO) & (p.edge_be < U_HI)))]
    p = p.assign(_u=p.side == 'Less').sort_values(['_u', 'model'], ascending=[True, False]).drop_duplicates('player')
    rows = []
    for t, x in p.groupby('team'):
        rows.append(pd.concat([x[~x._u], x[x._u].head(U_TEAM)]).head(N_TEAM))
    return pd.concat(rows).drop(columns='_u') if rows else p.drop(columns='_u').iloc[:0]
