# Minutes shadow vs live (2026-11-04 to 2026-12-19, 42 slates)

Shadow: model minutes pulled 60% toward last 5 games played, then the same 50/50 market blend. Since 2026-12-18 the CARD uses the shadow minutes (Deon); the "live" column is the old minutes, rerun on the side.

| measure | live | shadow |
|---|---|---|
| players graded (minutes) | 3481 | 3481 |
| minutes MAE | 4.283 | 4.172 |
| minutes bias (proj - actual) | 0.1591 | 0.1309 |
| props graded | 2.165e+04 | 2.165e+04 |
| Brier vs result (lower = better; market 0.2504) | 0.2515 | 0.2502 |
| avg P(over)  (actual 0.481) | 0.4698 | 0.4691 |
| stat bias, proj - actual | 0.0004807 | -0.0119 |

Shadow minus live Brier: -0.0013 (95% by day -0.0021 to -0.0005; below 0 = shadow better)

| props | n | live Brier | shadow Brier |
|---|---|---|---|
| live leans Over | 7911 | 0.2503 | 0.2495 |
| live leans Under | 13743 | 0.2522 | 0.2507 |

Switch live only if minutes MAE AND Brier both stay better over 2+ more weeks of live (not backfilled) slates.
