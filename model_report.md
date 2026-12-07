# Model error report

_Updated 2026-12-07 07:54 CT. 455 graded picks with a model probability (2026-10-21 to 2026-12-06). Report only: nothing here changes the model._

**Overall:** model said 64.0%, picks hit 57.6% (262-193). z = -2.9 -> LIKELY REAL (model too high).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 25 | 54.2% | 44.0% | -10.2% | -1.0 | watch (running cold) |
| 55-60% | 202 | 57.7% | 55.9% | -1.8% | -0.5 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 3PM | 98 | 61.9% | 53.1% | -8.8% | -1.8 | watch (running cold) |
| AST | 116 | 63.4% | 56.0% | -7.3% | -1.7 | watch (running cold) |
| REB | 82 | 62.9% | 54.9% | -8.0% | -1.5 | watch (running cold) |
| PTS | 18 | 63.3% | 50.0% | -13.3% | -1.2 | watch (running cold) |
| PA | 11 | 69.7% | 54.5% | -15.2% | -1.1 | watch (running cold) |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| PRA | 11 | 76.3% | 72.7% | -3.6% | -0.3 | noise |
| PR | 24 | 71.3% | 70.8% | -0.5% | -0.1 | noise |
| RA | 72 | 61.1% | 61.1% | -0.0% | -0.0 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 318 | 60.3% | 50.0% | -10.3% | -3.8 | LIKELY REAL (model too high) |
| More | 132 | 72.0% | 74.2% | +2.3% | 0.6 | noise |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST Less | 90 | 60.8% | 47.8% | -13.0% | -2.5 | LIKELY REAL (model too high) |
| 3PM Less | 57 | 62.1% | 49.1% | -12.9% | -2.0 | LIKELY REAL (model too high) |
| PTS Less | 12 | 56.3% | 33.3% | -23.0% | -1.6 | watch (running cold) |
| REB More | 14 | 77.1% | 64.3% | -12.8% | -1.2 | watch (running cold) |
| REB Less | 67 | 59.6% | 52.2% | -7.3% | -1.2 | watch (running cold) |
| 3PM More | 41 | 61.6% | 58.5% | -3.1% | -0.4 | noise |
| PR More | 12 | 84.4% | 83.3% | -1.1% | -0.1 | noise |
| PR Less | 11 | 55.6% | 54.5% | -1.1% | -0.1 | noise |
| RA Less | 59 | 58.6% | 57.6% | -0.9% | -0.1 | noise |
| RA More | 11 | 70.2% | 72.7% | +2.6% | 0.2 | noise |
| PRA More | 8 | 82.5% | 87.5% | +5.0% | 0.4 | noise |
| AST More | 25 | 71.7% | 84.0% | +12.3% | 1.4 | watch (running hot) |
| SB More | 8 | 79.0% | 100.0% | +21.0% | 1.5 | watch (running hot) |

## 5. By tier

| tier | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| standard | 295 | 59.3% | 48.8% | -10.5% | -3.7 | LIKELY REAL (model too high) |
| extra-line | 15 | 65.6% | 46.7% | -19.0% | -1.6 | watch (running cold) |
| 62-65 | 14 | 63.4% | 50.0% | -13.4% | -1.0 | watch (running cold) |
| 65-70 | 14 | 67.4% | 57.1% | -10.2% | -0.8 | noise |
| goblin | 43 | 85.1% | 83.7% | -1.4% | -0.3 | noise |
| 70+ | 11 | 73.7% | 81.8% | +8.1% | 0.6 | noise |
| card-standard | 8 | 62.4% | 75.0% | +12.6% | 0.7 | noise |
| extra-goblin | 11 | 82.0% | 100.0% | +18.0% | 1.6 | watch (running hot) |
| four | 33 | 62.9% | 75.8% | +12.8% | 1.6 | watch (running hot) |

## 6. By line size

| line_size | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 3-6.5 | 144 | 62.9% | 54.2% | -8.7% | -2.2 | LIKELY REAL (model too high) |
| 7-15.5 | 95 | 62.4% | 51.6% | -10.8% | -2.2 | LIKELY REAL (model too high) |
| 0.5-2.5 | 182 | 64.9% | 60.4% | -4.5% | -1.3 | watch (running cold) |
| 16+ | 34 | 67.9% | 73.5% | +5.7% | 0.7 | noise |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 88 | 1.63 | 2.06 | +0.43 | 51% | 2.4 | LIKELY REAL (projects too low) |
| AST | 92 | 3.5 | 4.68 | +1.18 | 58% | 3.8 | LIKELY REAL (projects too low) |
| PA | 11 | 15.33 | 18.91 | +3.58 | 55% | 1.2 | watch (projects too low) |
| PR | 22 | 17.29 | 19.0 | +1.71 | 55% | 1.0 | noise |
| PRA | 11 | 22.22 | 25.09 | +2.87 | 64% | 1.5 | watch (projects too low) |
| PTS | 23 | 11.99 | 12.65 | +0.67 | 52% | 0.6 | noise |
| RA | 77 | 8.13 | 8.96 | +0.83 | 61% | 2.2 | LIKELY REAL (projects too low) |
| REB | 70 | 5.0 | 5.53 | +0.53 | 56% | 1.6 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 266 priced picks: hit 48.5% vs average break-even 59.4% (average price -149).
- Model's own EV was **negative at the posted price on 184 of 266** (those went 96-88, -25.44u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 33-49, -24.19u.

## 9. Players picked 4+ times

_Small samples: treat as a heads-up, not a rule._

| player | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Tari Eason | 10 | 62.1% | 30.0% | -32.1% | -2.1 | LIKELY REAL (model too high) |
| Caleb Martin | 5 | 63.2% | 20.0% | -43.2% | -2.0 | LIKELY REAL (model too high) |
| Franz Wagner | 7 | 64.4% | 28.6% | -35.8% | -2.0 | watch (running cold) |
| Jake LaRavia | 4 | 68.1% | 25.0% | -43.1% | -1.9 | watch (running cold) |
| Kyshawn George | 5 | 60.0% | 20.0% | -40.0% | -1.8 | watch (running cold) |
| Reed Sheppard | 4 | 63.8% | 25.0% | -38.8% | -1.6 | watch (running cold) |
| Onyeka Okongwu | 4 | 60.0% | 25.0% | -35.0% | -1.4 | watch (running cold) |
| Evan Mobley | 5 | 68.4% | 40.0% | -28.4% | -1.4 | watch (running cold) |
| Tristan da Silva | 4 | 59.8% | 25.0% | -34.8% | -1.4 | watch (running cold) |
| Myles Turner | 6 | 68.3% | 50.0% | -18.3% | -1.0 | noise |
| De'Andre Hunter | 7 | 58.7% | 42.9% | -15.8% | -0.9 | noise |
| Jordan Poole | 5 | 58.3% | 40.0% | -18.3% | -0.8 | noise |
| Ace Bailey | 9 | 65.0% | 55.6% | -9.4% | -0.6 | noise |
| Naji Marshall | 6 | 59.1% | 50.0% | -9.1% | -0.5 | noise |
| Tre Johnson | 4 | 59.2% | 50.0% | -9.2% | -0.4 | noise |
| Kenrich Williams | 4 | 60.2% | 50.0% | -10.2% | -0.4 | noise |
| P.J. Washington | 7 | 62.9% | 57.1% | -5.8% | -0.3 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Cooper Flagg | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Devin Booker | 9 | 68.2% | 66.7% | -1.5% | -0.1 | noise |
| Kyle Kuzma | 8 | 64.7% | 62.5% | -2.2% | -0.1 | noise |
| Zach LaVine | 5 | 59.9% | 60.0% | +0.1% | 0.0 | noise |
| Isaiah Jackson | 8 | 62.1% | 62.5% | +0.4% | 0.0 | noise |
| Trae Young | 5 | 58.1% | 60.0% | +1.9% | 0.1 | noise |
| Jalen Brunson | 4 | 72.1% | 75.0% | +2.9% | 0.1 | noise |
| Karl-Anthony Towns | 7 | 69.3% | 71.4% | +2.1% | 0.1 | noise |
| Brandon Miller | 4 | 69.6% | 75.0% | +5.4% | 0.2 | noise |
| Andrew Nembhard | 6 | 63.5% | 66.7% | +3.2% | 0.2 | noise |
| Dyson Daniels | 5 | 72.4% | 80.0% | +7.6% | 0.4 | noise |
| Keyonte George | 4 | 58.4% | 75.0% | +16.6% | 0.7 | noise |
| Brandin Podziemski | 5 | 59.9% | 80.0% | +20.1% | 0.9 | noise |
| Jamal Murray | 4 | 78.4% | 100.0% | +21.6% | 1.1 | watch (running hot) |
| Stephon Castle | 4 | 70.9% | 100.0% | +29.1% | 1.3 | watch (running hot) |
| Jayson Tatum | 5 | 73.6% | 100.0% | +26.4% | 1.4 | watch (running hot) |
| Dillon Brooks | 8 | 68.3% | 100.0% | +31.7% | 2.0 | watch (running hot) |

## 10. Out-of-sample check (calibration)

Fit on the oldest 318 picks (2026-10-21 to 2026-11-19), tested on the newest 137 (2026-11-19 to 2026-12-06) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6826, with x0.85: 0.6829 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
