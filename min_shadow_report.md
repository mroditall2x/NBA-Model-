# Minutes shadow vs live (2026-11-04 to 2026-12-27, 49 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 4204 | 4204 |
| minutes MAE | 4.294 | 4.184 |
| minutes bias (proj - actual) | 0.1025 | 0.07186 |
| props graded | 2.617e+04 | 2.617e+04 |
| Brier vs result (lower = better; market 0.2508) | 0.2517 | 0.2503 |
| avg P(over)  (actual 0.479) | 0.4665 | 0.4657 |
| stat bias, proj - actual | -0.03476 | -0.04944 |

Shadow minus live Brier: -0.0014 (95% by day -0.0022 to -0.0006; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 9364 | 0.2508 | 0.2498 |
| live leans Under | 16806 | 0.2522 | 0.2506 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
