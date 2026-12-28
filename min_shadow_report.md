# Minutes shadow vs live (2026-11-04 to 2026-12-27, 49 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 4251 | 4251 |
| minutes MAE | 4.292 | 4.18 |
| minutes bias (proj - actual) | 0.1124 | 0.07885 |
| props graded | 2.645e+04 | 2.645e+04 |
| Brier vs result (lower = better; market 0.2508) | 0.2516 | 0.2502 |
| avg P(over)  (actual 0.479) | 0.4671 | 0.4661 |
| stat bias, proj - actual | -0.03074 | -0.04664 |

Shadow minus live Brier: -0.0014 (95% by day -0.0022 to -0.0006; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 9516 | 0.2506 | 0.2497 |
| live leans Under | 16933 | 0.2522 | 0.2506 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
