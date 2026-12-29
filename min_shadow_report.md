# Minutes shadow vs live (2026-11-04 to 2026-12-28, 50 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 4311 | 4311 |
| minutes MAE | 4.295 | 4.184 |
| minutes bias (proj - actual) | 0.113 | 0.07861 |
| props graded | 2.681e+04 | 2.681e+04 |
| Brier vs result (lower = better; market 0.2507) | 0.2516 | 0.2502 |
| avg P(over)  (actual 0.479) | 0.4665 | 0.4656 |
| stat bias, proj - actual | -0.03831 | -0.05445 |

Shadow minus live Brier: -0.0014 (95% by day -0.0021 to -0.0006; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 9621 | 0.2506 | 0.2497 |
| live leans Under | 17187 | 0.2521 | 0.2505 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
