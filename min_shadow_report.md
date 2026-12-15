# Minutes shadow vs live (2026-11-04 to 2026-12-14, 37 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3155 | 3155 |
| minutes MAE | 4.233 | 4.129 |
| minutes bias (proj - actual) | 0.1917 | 0.1666 |
| props graded | 1.962e+04 | 1.962e+04 |
| Brier vs result (lower = better; market 0.2504) | 0.2512 | 0.2499 |
| avg P(over)  (actual 0.480) | 0.4708 | 0.4703 |
| stat bias, proj - actual | 0.019 | 0.00861 |

Shadow minus live Brier: -0.0013 (95% by day -0.0022 to -0.0004; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 7199 | 0.2505 | 0.2494 |
| live leans Under | 12417 | 0.2516 | 0.2502 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
