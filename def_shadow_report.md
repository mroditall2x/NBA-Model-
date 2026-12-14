# Defense-by-player-type shadow vs live (2026-10-31 to 2026-12-13, 39 slates)

Shadow: live mean x factor (opponent vs the player's type, per 36 vs his own norm). Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| props graded (adjusted by the factor) | 1.936e+04 | 1.936e+04 |
| Brier, adjusted props (lower = better; market 0.2504) | 0.2523 | 0.255 |
| right side, adjusted props | 0.527 | 0.5237 |
| right side, factor 3%+ (n=12574) | 0.5231 | 0.5192 |
| avg P(over)  (actual 0.480) | 0.4711 | 0.4736 |
| stat bias, proj - actual | 0.02137 | 0.0628 |

Shadow minus live Brier: +0.0027 (95% by day +0.0016 to +0.0038; below 0 = shadow better)
Sides flipped by the factor: 3335; shadow side won 49.1%

| player type | n | live Brier | shadow Brier |
|---|---|---|---|
| Connector | 3223 | 0.2547 | 0.2576 |
| PnR handler | 2739 | 0.2497 | 0.2536 |
| Post big | 722 | 0.2696 | 0.2724 |
| Rim/roll big | 1956 | 0.2484 | 0.2506 |
| Shot creator | 5492 | 0.2533 | 0.2559 |
| Spot-up shooter | 5227 | 0.2503 | 0.2524 |

Turn on live only if Brier stays better and the 95% range sits below 0 over 2+ weeks of live (not backfilled) slates.
