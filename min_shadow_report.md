# Minutes shadow vs live (2026-11-04 to 2026-12-22, 45 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3776 | 3776 |
| minutes MAE | 4.263 | 4.151 |
| minutes bias (proj - actual) | 0.09706 | 0.06703 |
| props graded | 2.351e+04 | 2.351e+04 |
| Brier vs result (lower = better; market 0.2506) | 0.2518 | 0.2504 |
| avg P(over)  (actual 0.481) | 0.4682 | 0.4674 |
| stat bias, proj - actual | -0.0353 | -0.04926 |

Shadow minus live Brier: -0.0014 (95% by day -0.0023 to -0.0007; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 8491 | 0.2504 | 0.2496 |
| live leans Under | 15023 | 0.2526 | 0.2508 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
