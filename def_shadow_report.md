# Defense-by-player-type shadow vs live (2026-10-31 to 2026-12-13, 39 slates)

Shadow: live mean x factor (opponent vs the player's type, per 36 vs his own norm). Test only; card unchanged.

| measure | live | shadow |
|---|---|---|
| props graded (adjusted by the factor) | 1.949e+04 | 1.949e+04 |
| Brier, adjusted props (lower = better; market 0.2504) | 0.2522 | 0.255 |
| right side, adjusted props | 0.5275 | 0.524 |
| right side, factor 3%+ (n=12649) | 0.5241 | 0.5197 |
| avg P(over)  (actual 0.479) | 0.4709 | 0.4734 |
| stat bias, proj - actual | 0.02784 | 0.07028 |

Shadow minus live Brier: +0.0027 (95% by day +0.0017 to +0.0039; below 0 = shadow better)
Sides flipped by the factor: 3352; shadow side won 49.0%

| player type | n | live Brier | shadow Brier |
|---|---|---|---|
| Connector | 3226 | 0.2546 | 0.2575 |
| PnR handler | 2760 | 0.2496 | 0.2536 |
| Post big | 722 | 0.2696 | 0.2724 |
| Rim/roll big | 1976 | 0.2481 | 0.2504 |
| Shot creator | 5539 | 0.2533 | 0.2560 |
| Spot-up shooter | 5263 | 0.2502 | 0.2524 |

Turn on live only if Brier stays better and the 95% range sits below 0 over 2+ weeks of live (not backfilled) slates.
