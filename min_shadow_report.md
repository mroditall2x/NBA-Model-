# Minutes shadow vs live (2026-11-04 to 2026-12-23, 46 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3971 | 3971 |
| minutes MAE | 4.295 | 4.184 |
| minutes bias (proj - actual) | 0.1255 | 0.09305 |
| props graded | 2.473e+04 | 2.473e+04 |
| Brier vs result (lower = better; market 0.2508) | 0.2518 | 0.2504 |
| avg P(over)  (actual 0.480) | 0.4678 | 0.4669 |
| stat bias, proj - actual | -0.02736 | -0.04268 |

Shadow minus live Brier: -0.0014 (95% by day -0.0023 to -0.0007; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 8894 | 0.2508 | 0.2498 |
| live leans Under | 15836 | 0.2524 | 0.2507 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
