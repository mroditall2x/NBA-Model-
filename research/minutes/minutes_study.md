# Minutes study — 12/13/26 (research/minutes/)

Why: rates are fine given minutes (research/blend_sweep.md), so the production misses come from minutes.
Data: 35 slates 10/31-12/10, 3,103 prop players joined to ESPN box minutes (build.py).
model = our pass-1 minutes, implied = market minutes backed out of the PRA/PTS line, live = 50/50 blend the sim uses.

## Where the model's own minutes miss (MAE: model 4.68, market-implied 4.09)
| flag | n | model bias | model MAE | market MAE |
|---|---|---|---|---|
| projected starter (new) | 190 | -4.8 | 6.8 | 4.9 |
| role up | 859 | -2.5 | 5.4 | 4.2 |
| role down | 732 | +3.0 | 5.4 | 4.7 |
| small sample | 257 | -1.4 | 5.6 | 4.4 |
| teammate back | 139 | -1.5 | 4.6 | 3.5 |
The model is slow to react when a player's role changes (rot_blend: 60/40 with last season, 8-game window).
When model and market disagree by 6+ min, the model misses by ~7 min. Pre-game spread does NOT explain the
34+ min over-projection; real blowouts do (close games: +0.1, 20+ pt blowouts: +5.6) and those aren't knowable pre-game.

## Fixes, walk-forward 11/11-12/10 (each day fit on earlier days only; recent_fix.py, walkforward.py)
| version | minutes MAE |
|---|---|
| model alone | 4.70 |
| model pulled ~60% toward last 5 games played | 4.19 |
| live board (sim) | 4.21 |
| more market weight only (~0.7) | 4.00 |
| last-5 pull + 50/50 market (shadow) | 3.96 |
Straight calibration (shrink big projections) made it worse. Role-up/down bias goes to ~0 with the last-5 pull.
The last-5 pull keeps the model's minutes independent of the market (more market weight just copies the line).

## Full prop-sim backfill (min_shadow.py backfill; same lines, today's code for both)
19,058 props, 11/04-12/10: minutes MAE 4.23 -> 4.13; Brier 0.2509 -> 0.2497 (market 0.2504), 95% by day -0.0021 to -0.0003.
Biggest gain: players the shadow bumps up 2+ min (live said 34% Over, actual 50%; shadow 42%) = confident Unders on
growing roles, i.e. part of the Under problem. Simple 5-pt-edge pick win rate unchanged (54.1% both).
Caveat: PULL 0.6 / last 5 picked on the same period (walk-forward fits ranged 0.55-0.70), so expect a bit less live.
Now runs daily as a shadow (min_shadow_report.md). Switch only if it stays ahead on live slates for 2+ weeks.
