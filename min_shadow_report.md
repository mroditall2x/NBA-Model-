# Minutes shadow vs live (2026-11-04 to 2026-12-25, 47 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 4013 | 4013 |
| minutes MAE | 4.29 | 4.18 |
| minutes bias (proj - actual) | 0.1292 | 0.09669 |
| props graded | 2.498e+04 | 2.498e+04 |
| Brier vs result (lower = better; market 0.2507) | 0.2518 | 0.2504 |
| avg P(over)  (actual 0.480) | 0.4678 | 0.4669 |
| stat bias, proj - actual | -0.02497 | -0.04021 |

Shadow minus live Brier: -0.0014 (95% by day -0.0022 to -0.0006; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 8975 | 0.2508 | 0.2499 |
| live leans Under | 16004 | 0.2523 | 0.2507 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
