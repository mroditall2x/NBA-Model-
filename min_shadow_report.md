# Minutes shadow vs live (2026-11-04 to 2027-01-01, 54 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 4648 | 4648 |
| minutes MAE | 4.27 | 4.163 |
| minutes bias (proj - actual) | 0.1299 | 0.09408 |
| props graded | 2.888e+04 | 2.888e+04 |
| Brier vs result (lower = better; market 0.2508) | 0.2515 | 0.2502 |
| avg P(over)  (actual 0.481) | 0.4666 | 0.4657 |
| stat bias, proj - actual | -0.04369 | -0.05896 |

Shadow minus live Brier: -0.0013 (95% by day -0.0020 to -0.0006; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 10352 | 0.2506 | 0.2498 |
| live leans Under | 18528 | 0.2520 | 0.2505 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
