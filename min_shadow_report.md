# Minutes shadow vs live (2026-11-04 to 2026-12-20, 43 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3610 | 3610 |
| minutes MAE | 4.262 | 4.149 |
| minutes bias (proj - actual) | 0.09241 | 0.06443 |
| props graded | 2.248e+04 | 2.248e+04 |
| Brier vs result (lower = better; market 0.2506) | 0.2518 | 0.2506 |
| avg P(over)  (actual 0.483) | 0.4688 | 0.468 |
| stat bias, proj - actual | -0.04161 | -0.05448 |

Shadow minus live Brier: -0.0012 (95% by day -0.0021 to -0.0004; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 8167 | 0.2502 | 0.2496 |
| live leans Under | 14316 | 0.2527 | 0.2512 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
