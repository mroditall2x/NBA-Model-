# Minutes shadow vs live (2026-11-04 to 2026-12-13, 36 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3104 | 3104 |
| minutes MAE | 4.225 | 4.124 |
| minutes bias (proj - actual) | 0.2169 | 0.1896 |
| props graded | 1.931e+04 | 1.931e+04 |
| Brier vs result (lower = better; market 0.2504) | 0.2511 | 0.2499 |
| avg P(over)  (actual 0.481) | 0.4713 | 0.4707 |
| stat bias, proj - actual | 0.01865 | 0.007061 |

Shadow minus live Brier: -0.0012 (95% by day -0.0021 to -0.0004; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 7108 | 0.2505 | 0.2494 |
| live leans Under | 12201 | 0.2516 | 0.2502 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
