# Minutes shadow vs live (2026-11-04 to 2026-12-17, 40 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3263 | 3263 |
| minutes MAE | 4.239 | 4.132 |
| minutes bias (proj - actual) | 0.2186 | 0.1916 |
| props graded | 2.027e+04 | 2.027e+04 |
| Brier vs result (lower = better; market 0.2503) | 0.2513 | 0.2499 |
| avg P(over)  (actual 0.480) | 0.4711 | 0.4705 |
| stat bias, proj - actual | 0.03011 | 0.01897 |

Shadow minus live Brier: -0.0014 (95% by day -0.0024 to -0.0006; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 7488 | 0.2506 | 0.2494 |
| live leans Under | 12780 | 0.2518 | 0.2502 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
