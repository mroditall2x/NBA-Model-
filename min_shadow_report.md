# Minutes shadow vs live (2026-11-04 to 2026-12-13, 36 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3126 | 3126 |
| minutes MAE | 4.232 | 4.128 |
| minutes bias (proj - actual) | 0.2056 | 0.1789 |
| props graded | 1.944e+04 | 1.944e+04 |
| Brier vs result (lower = better; market 0.2504) | 0.2511 | 0.2497 |
| avg P(over)  (actual 0.480) | 0.471 | 0.4705 |
| stat bias, proj - actual | 0.02516 | 0.01385 |

Shadow minus live Brier: -0.0013 (95% by day -0.0022 to -0.0005; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 7139 | 0.2505 | 0.2493 |
| live leans Under | 12297 | 0.2514 | 0.2500 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
