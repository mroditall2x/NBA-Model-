# Minutes shadow vs live (2026-11-04 to 2026-12-13, 36 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3115 | 3115 |
| minutes MAE | 4.229 | 4.127 |
| minutes bias (proj - actual) | 0.2082 | 0.1806 |
| props graded | 1.937e+04 | 1.937e+04 |
| Brier vs result (lower = better; market 0.2504) | 0.2512 | 0.2499 |
| avg P(over)  (actual 0.480) | 0.4712 | 0.4706 |
| stat bias, proj - actual | 0.02381 | 0.0121 |

Shadow minus live Brier: -0.0013 (95% by day -0.0022 to -0.0005; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 7125 | 0.2506 | 0.2494 |
| live leans Under | 12249 | 0.2516 | 0.2502 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
