# Defense-by-player-type shadow vs live (2026-10-31 to 2026-12-10, 38 slates)

Shadow: live mean x factor (opponent vs the player's type, per 36 vs his own norm). Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| props graded (adjusted by the factor) | 1.912e+04 | 1.912e+04 |
| Brier, adjusted props (lower = better; market 0.2504) | 0.2521 | 0.2548 |
| right side, adjusted props | 0.5281 | 0.5248 |
| right side, factor 3%+ (n=12406) | 0.5241 | 0.5206 |
| avg P(over)  (actual 0.480) | 0.4711 | 0.4737 |
| stat bias, proj - actual | 0.03539 | 0.07928 |

Shadow minus live Brier: +0.0026 (95% by day +0.0015 to +0.0038; below 0 = shadow better)
Sides flipped by the factor: 3286; shadow side won 49.1%

| player type | n | live Brier | shadow Brier |
|---|---|---|---|
| Connector | 3179 | 0.2549 | 0.2579 |
| PnR handler | 2701 | 0.2493 | 0.2536 |
| Post big | 696 | 0.2686 | 0.2712 |
| Rim/roll big | 1947 | 0.2481 | 0.2501 |
| Shot creator | 5457 | 0.2532 | 0.2559 |
| Spot-up shooter | 5137 | 0.2501 | 0.2519 |

Turn on live only if Brier stays better and the 95% range sits below 0 over 2+ weeks of live (not backfilled) slates.
