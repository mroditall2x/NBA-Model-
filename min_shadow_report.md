# Minutes shadow vs live (2026-11-04 to 2026-12-31, 53 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 4578 | 4578 |
| minutes MAE | 4.271 | 4.164 |
| minutes bias (proj - actual) | 0.1155 | 0.08185 |
| props graded | 2.844e+04 | 2.844e+04 |
| Brier vs result (lower = better; market 0.2507) | 0.2513 | 0.2501 |
| avg P(over)  (actual 0.479) | 0.4661 | 0.4652 |
| stat bias, proj - actual | -0.04643 | -0.0614 |

Shadow minus live Brier: -0.0013 (95% by day -0.0020 to -0.0005; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 10134 | 0.2505 | 0.2497 |
| live leans Under | 18309 | 0.2518 | 0.2502 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
