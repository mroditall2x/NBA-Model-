# Minutes shadow vs live (2026-11-04 to 2026-12-26, 48 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 4068 | 4068 |
| minutes MAE | 4.292 | 4.181 |
| minutes bias (proj - actual) | 0.09749 | 0.0661 |
| props graded | 2.532e+04 | 2.532e+04 |
| Brier vs result (lower = better; market 0.2508) | 0.2519 | 0.2505 |
| avg P(over)  (actual 0.480) | 0.467 | 0.4661 |
| stat bias, proj - actual | -0.03689 | -0.0518 |

Shadow minus live Brier: -0.0014 (95% by day -0.0022 to -0.0006; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 9052 | 0.2507 | 0.2498 |
| live leans Under | 16263 | 0.2526 | 0.2509 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
