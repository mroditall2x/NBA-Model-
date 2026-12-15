# Defense-by-player-type shadow vs live (2026-10-31 to 2026-12-14, 40 slates)

Shadow: live mean x factor (opponent vs the player's type, per 36 vs his own norm). Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| props graded (adjusted by the factor) | 1.967e+04 | 1.967e+04 |
| Brier, adjusted props (lower = better; market 0.2504) | 0.2524 | 0.2551 |
| right side, adjusted props | 0.5268 | 0.5235 |
| right side, factor 3%+ (n=12752) | 0.5238 | 0.5198 |
| avg P(over)  (actual 0.480) | 0.4706 | 0.4731 |
| stat bias, proj - actual | 0.02167 | 0.06419 |

Shadow minus live Brier: +0.0027 (95% by day +0.0016 to +0.0037; below 0 = shadow better)
Sides flipped by the factor: 3380; shadow side won 49.0%

| player type | n | live Brier | shadow Brier |
|---|---|---|---|
| Connector | 3246 | 0.2545 | 0.2575 |
| PnR handler | 2774 | 0.2495 | 0.2537 |
| Post big | 722 | 0.2696 | 0.2724 |
| Rim/roll big | 2005 | 0.2492 | 0.2513 |
| Shot creator | 5615 | 0.2537 | 0.2562 |
| Spot-up shooter | 5304 | 0.2500 | 0.2522 |

Turn on live only if Brier stays better and the 95% range sits below 0 over 2+ weeks of live (not backfilled) slates.
