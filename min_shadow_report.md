# Minutes shadow vs live (2026-11-04 to 2026-12-30, 52 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 4516 | 4516 |
| minutes MAE | 4.271 | 4.165 |
| minutes bias (proj - actual) | 0.1094 | 0.07662 |
| props graded | 2.806e+04 | 2.806e+04 |
| Brier vs result (lower = better; market 0.2507) | 0.2512 | 0.25 |
| avg P(over)  (actual 0.479) | 0.466 | 0.4651 |
| stat bias, proj - actual | -0.04386 | -0.05897 |

Shadow minus live Brier: -0.0013 (95% by day -0.0020 to -0.0005; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 9989 | 0.2503 | 0.2497 |
| live leans Under | 18074 | 0.2517 | 0.2502 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
