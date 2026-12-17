# Minutes shadow vs live (2026-11-04 to 2026-12-16, 39 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3222 | 3222 |
| minutes MAE | 4.227 | 4.121 |
| minutes bias (proj - actual) | 0.2195 | 0.1934 |
| props graded | 2.002e+04 | 2.002e+04 |
| Brier vs result (lower = better; market 0.2503) | 0.2512 | 0.2499 |
| avg P(over)  (actual 0.479) | 0.4709 | 0.4704 |
| stat bias, proj - actual | 0.03057 | 0.01972 |

Shadow minus live Brier: -0.0013 (95% by day -0.0022 to -0.0005; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 7368 | 0.2508 | 0.2496 |
| live leans Under | 12649 | 0.2514 | 0.2500 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
