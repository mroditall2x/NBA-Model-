# Minutes shadow vs live (2026-11-04 to 2026-12-29, 51 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 4434 | 4434 |
| minutes MAE | 4.285 | 4.176 |
| minutes bias (proj - actual) | 0.1113 | 0.08042 |
| props graded | 2.757e+04 | 2.757e+04 |
| Brier vs result (lower = better; market 0.2507) | 0.2514 | 0.2501 |
| avg P(over)  (actual 0.479) | 0.4656 | 0.4648 |
| stat bias, proj - actual | -0.04275 | -0.0572 |

Shadow minus live Brier: -0.0013 (95% by day -0.0021 to -0.0007; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 9781 | 0.2506 | 0.2497 |
| live leans Under | 17791 | 0.2519 | 0.2503 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
