# Defense-by-player-type shadow vs live (2026-10-31 to 2026-12-13, 39 slates)

Shadow: live mean x factor (opponent vs the player's type, per 36 vs his own norm). Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| props graded (adjusted by the factor) | 1.942e+04 | 1.942e+04 |
| Brier, adjusted props (lower = better; market 0.2504) | 0.2524 | 0.2551 |
| right side, adjusted props | 0.527 | 0.5234 |
| right side, factor 3%+ (n=12615) | 0.5235 | 0.5191 |
| avg P(over)  (actual 0.480) | 0.471 | 0.4735 |
| stat bias, proj - actual | 0.0265 | 0.06783 |

Shadow minus live Brier: +0.0027 (95% by day +0.0016 to +0.0039; below 0 = shadow better)
Sides flipped by the factor: 3345; shadow side won 48.9%

| player type | n | live Brier | shadow Brier |
|---|---|---|---|
| Connector | 3223 | 0.2547 | 0.2576 |
| PnR handler | 2753 | 0.2496 | 0.2536 |
| Post big | 722 | 0.2696 | 0.2724 |
| Rim/roll big | 1967 | 0.2480 | 0.2503 |
| Shot creator | 5506 | 0.2538 | 0.2564 |
| Spot-up shooter | 5253 | 0.2503 | 0.2524 |

Turn on live only if Brier stays better and the 95% range sits below 0 over 2+ weeks of live (not backfilled) slates.
