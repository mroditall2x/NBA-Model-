# Minutes shadow vs live (2026-11-04 to 2026-12-18, 41 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3424 | 3424 |
| minutes MAE | 4.264 | 4.155 |
| minutes bias (proj - actual) | 0.1909 | 0.1622 |
| props graded | 2.13e+04 | 2.13e+04 |
| Brier vs result (lower = better; market 0.2503) | 0.2514 | 0.2501 |
| avg P(over)  (actual 0.481) | 0.4704 | 0.4697 |
| stat bias, proj - actual | 0.008019 | -0.004316 |

Shadow minus live Brier: -0.0013 (95% by day -0.0022 to -0.0004; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 7831 | 0.2502 | 0.2494 |
| live leans Under | 13465 | 0.2521 | 0.2505 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
