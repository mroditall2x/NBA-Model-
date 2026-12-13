# Blend-weight sweep — 12/13/26 (research/blend_sweep.py, results in blend_sweep.csv)

Question (from a Bayesian-inference betting thread): should the model weight this season vs last season, and
recent vs older games, differently? `player_profile` already does this (PLAYER_HL 30, SEASON_DISC 0.4, RATE_K 60).
SEASON_DISC 0.4 was picked on 10 days in Nov, so this re-checks all three knobs on fresh games.

Test: pre-game per-minute rates x ACTUAL minutes (isolates the rate blend from minutes), 3,372 player-games with
20+ min, 11/04-12/12, 45 settings (SEASON_DISC .2-.7, RATE_K 30/60/100, PLAYER_HL 15/30/60).

## Result: keep the live settings — no shadow card
- Best setting (SEASON_DISC 0.2, RATE_K 30, HL 30) beats live by 0.017 PTS MAE (4.523 -> 4.506, ~0.4%), and REB slightly worse.
  Every top-10 setting is within ~0.5% of live. Too small to move a prop probability; not worth a shadow card.
- Rates given minutes are NOT biased low: live bias PTS +0.17, REB +0.10, AST +0.03, 3PM -0.04.
  So the Under lean (prove_wrong_audit.md) is not coming from stale or over-shrunk rates.
- AST projections running low in the audit (3.67 vs 3.81) most likely come from MINUTES, not the AST rate (rate bias +0.03 here; different sample, so not proven).
  Next place to look: minutes projections (audit: 34+ min run ~2 high, under-20 run ~1 low) and the shadow calibration.
- Lowering SEASON_DISC trims the small PTS over-bias; if anything changes later, 0.3 is the safe step. Re-run in Jan.
