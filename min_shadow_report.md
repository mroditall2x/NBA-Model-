# Minutes shadow vs live (2026-11-04 to 2026-12-15, 38 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3181 | 3181 |
| minutes MAE | 4.226 | 4.121 |
| minutes bias (proj - actual) | 0.1864 | 0.1611 |
| props graded | 1.976e+04 | 1.976e+04 |
| Brier vs result (lower = better; market 0.2503) | 0.2513 | 0.2499 |
| avg P(over)  (actual 0.480) | 0.4706 | 0.4701 |
| stat bias, proj - actual | 0.02067 | 0.01012 |

Shadow minus live Brier: -0.0014 (95% by day -0.0022 to -0.0005; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 7247 | 0.2507 | 0.2496 |
| live leans Under | 12514 | 0.2516 | 0.2501 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
