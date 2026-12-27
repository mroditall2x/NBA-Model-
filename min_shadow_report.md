# Minutes shadow vs live (2026-11-04 to 2026-12-26, 48 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 4106 | 4106 |
| minutes MAE | 4.294 | 4.185 |
| minutes bias (proj - actual) | 0.09815 | 0.06629 |
| props graded | 2.556e+04 | 2.556e+04 |
| Brier vs result (lower = better; market 0.2507) | 0.2518 | 0.2504 |
| avg P(over)  (actual 0.479) | 0.4669 | 0.466 |
| stat bias, proj - actual | -0.03253 | -0.04758 |

Shadow minus live Brier: -0.0014 (95% by day -0.0022 to -0.0006; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 9142 | 0.2509 | 0.2499 |
| live leans Under | 16413 | 0.2523 | 0.2507 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
