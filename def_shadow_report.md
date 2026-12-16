# Defense-by-player-type shadow vs live (2026-10-31 to 2026-12-15, 41 slates)

**Stopped 2026-12-16.** Predictions were worse than the live model (Brier +0.0027, flipped sides won 49.0%). No longer run or graded; `defense_profile.py` and the log are kept for reference.

Shadow: live mean x factor (opponent vs the player's type, per 36 vs his own norm). Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| props graded (adjusted by the factor) | 1.981e+04 | 1.981e+04 |
| Brier, adjusted props (lower = better; market 0.2503) | 0.2524 | 0.2552 |
| right side, adjusted props | 0.527 | 0.5237 |
| right side, factor 3%+ (n=12836) | 0.5235 | 0.5196 |
| avg P(over)  (actual 0.480) | 0.4705 | 0.473 |
| stat bias, proj - actual | 0.0232 | 0.06543 |

Shadow minus live Brier: +0.0027 (95% by day +0.0017 to +0.0038; below 0 = shadow better)
Sides flipped by the factor: 3390; shadow side won 49.0%

| player type | n | live Brier | shadow Brier |
|---|---|---|---|
| Connector | 3285 | 0.2544 | 0.2574 |
| PnR handler | 2806 | 0.2500 | 0.2541 |
| Post big | 722 | 0.2696 | 0.2724 |
| Rim/roll big | 2021 | 0.2493 | 0.2516 |
| Shot creator | 5641 | 0.2538 | 0.2563 |
| Spot-up shooter | 5334 | 0.2501 | 0.2523 |

Turn on live only if Brier stays better and the 95% range sits below 0 over 2+ weeks of live (not backfilled) slates.
