# Minutes shadow vs live (2026-11-04 to 2026-12-21, 44 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3737 | 3737 |
| minutes MAE | 4.273 | 4.162 |
| minutes bias (proj - actual) | 0.1147 | 0.08453 |
| props graded | 2.326e+04 | 2.326e+04 |
| Brier vs result (lower = better; market 0.2506) | 0.2517 | 0.2503 |
| avg P(over)  (actual 0.481) | 0.4684 | 0.4676 |
| stat bias, proj - actual | -0.02145 | -0.0355 |

Shadow minus live Brier: -0.0014 (95% by day -0.0022 to -0.0006; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 8417 | 0.2504 | 0.2497 |
| live leans Under | 14843 | 0.2524 | 0.2507 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
