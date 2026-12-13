# Minutes shadow vs live (2026-11-04 to 2026-12-10, 35 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3064 | 3064 |
| minutes MAE | 4.231 | 4.13 |
| minutes bias (proj - actual) | 0.2439 | 0.2158 |
| props graded | 1.906e+04 | 1.906e+04 |
| Brier vs result (lower = better; market 0.2504) | 0.2509 | 0.2497 |
| avg P(over)  (actual 0.480) | 0.4713 | 0.4707 |
| stat bias, proj - actual | 0.03421 | 0.0223 |

Shadow minus live Brier: -0.0012 (95% by day -0.0022 to -0.0003; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 7017 | 0.2503 | 0.2492 |
| live leans Under | 12041 | 0.2512 | 0.2500 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
