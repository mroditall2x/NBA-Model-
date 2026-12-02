# Model error report

_Updated 2026-12-02 01:15 CT. 421 graded picks with a model probability (2026-10-21 to 2026-12-01). Report only: nothing here changes the model._

**Overall:** model said 64.5%, picks hit 59.1% (249-172). z = -2.4 -> LIKELY REAL (model too high).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 22 | 54.1% | 45.5% | -8.6% | -0.8 | noise |
| 55-60% | 171 | 57.8% | 59.1% | +1.3% | 0.3 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 3PM | 88 | 62.2% | 52.3% | -9.9% | -1.9 | watch (running cold) |
| REB | 76 | 63.4% | 55.3% | -8.1% | -1.5 | watch (running cold) |
| PA | 11 | 69.7% | 54.5% | -15.2% | -1.1 | watch (running cold) |
| AST | 107 | 64.0% | 59.8% | -4.1% | -0.9 | noise |
| PTS | 16 | 64.3% | 56.2% | -8.1% | -0.7 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| PRA | 11 | 76.3% | 72.7% | -3.6% | -0.3 | noise |
| PR | 22 | 72.7% | 72.7% | -0.0% | -0.0 | noise |
| RA | 67 | 61.5% | 62.7% | +1.2% | 0.2 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 293 | 60.7% | 51.5% | -9.1% | -3.2 | LIKELY REAL (model too high) |
| More | 123 | 72.9% | 75.6% | +2.7% | 0.7 | noise |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 3PM Less | 56 | 62.2% | 48.2% | -14.0% | -2.2 | LIKELY REAL (model too high) |
| AST Less | 81 | 61.3% | 51.9% | -9.5% | -1.8 | watch (running cold) |
| REB Less | 61 | 59.9% | 52.5% | -7.5% | -1.2 | watch (running cold) |
| REB More | 14 | 77.1% | 64.3% | -12.8% | -1.2 | watch (running cold) |
| PTS Less | 10 | 56.5% | 40.0% | -16.5% | -1.1 | watch (running cold) |
| 3PM More | 32 | 62.1% | 59.4% | -2.7% | -0.3 | noise |
| PR More | 12 | 84.4% | 83.3% | -1.1% | -0.1 | noise |
| PR Less | 9 | 55.6% | 55.6% | -0.0% | -0.0 | noise |
| RA Less | 54 | 58.8% | 59.3% | +0.4% | 0.1 | noise |
| RA More | 11 | 70.2% | 72.7% | +2.6% | 0.2 | noise |
| PRA More | 8 | 82.5% | 87.5% | +5.0% | 0.4 | noise |
| AST More | 25 | 71.7% | 84.0% | +12.3% | 1.4 | watch (running hot) |
| SB More | 8 | 79.0% | 100.0% | +21.0% | 1.5 | watch (running hot) |

## 5. By tier

| tier | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| standard | 261 | 59.6% | 50.2% | -9.5% | -3.1 | LIKELY REAL (model too high) |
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
| 3-6.5 | 135 | 63.3% | 56.3% | -7.0% | -1.7 | watch (running cold) |
| 0.5-2.5 | 169 | 65.4% | 60.4% | -5.0% | -1.4 | watch (running cold) |
| 7-15.5 | 84 | 63.3% | 56.0% | -7.3% | -1.4 | watch (running cold) |
| 16+ | 33 | 68.3% | 72.7% | +4.5% | 0.6 | noise |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 78 | 1.61 | 2.08 | +0.47 | 53% | 2.5 | LIKELY REAL (projects too low) |
| AST | 83 | 3.31 | 4.27 | +0.95 | 54% | 3.0 | LIKELY REAL (projects too low) |
| PA | 11 | 15.33 | 18.91 | +3.58 | 55% | 1.2 | watch (projects too low) |
| PR | 20 | 18.04 | 19.2 | +1.16 | 50% | 0.6 | noise |
| PRA | 11 | 22.22 | 25.09 | +2.87 | 64% | 1.5 | watch (projects too low) |
| PTS | 21 | 12.4 | 12.71 | +0.31 | 48% | 0.3 | noise |
| RA | 72 | 8.02 | 8.79 | +0.78 | 61% | 2.0 | watch (projects too low) |
| REB | 64 | 5.01 | 5.47 | +0.46 | 56% | 1.4 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 232 priced picks: hit 50.0% vs average break-even 59.6% (average price -151).
- Model's own EV was **negative at the posted price on 160 of 232** (those went 87-73, -16.55u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 29-43, -21.59u.

## 9. Players picked 4+ times

_Small samples: treat as a heads-up, not a rule._

| player | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Tari Eason | 10 | 62.1% | 30.0% | -32.1% | -2.1 | LIKELY REAL (model too high) |
| Caleb Martin | 5 | 63.2% | 20.0% | -43.2% | -2.0 | LIKELY REAL (model too high) |
| Franz Wagner | 7 | 64.4% | 28.6% | -35.8% | -2.0 | watch (running cold) |
| Jake LaRavia | 4 | 68.1% | 25.0% | -43.1% | -1.9 | watch (running cold) |
| Reed Sheppard | 4 | 63.8% | 25.0% | -38.8% | -1.6 | watch (running cold) |
| Kyshawn George | 4 | 60.6% | 25.0% | -35.6% | -1.5 | watch (running cold) |
| Evan Mobley | 5 | 68.4% | 40.0% | -28.4% | -1.4 | watch (running cold) |
| Tristan da Silva | 4 | 59.8% | 25.0% | -34.8% | -1.4 | watch (running cold) |
| P.J. Washington | 5 | 64.1% | 40.0% | -24.1% | -1.2 | watch (running cold) |
| Myles Turner | 6 | 68.3% | 50.0% | -18.3% | -1.0 | noise |
| Jordan Poole | 5 | 58.3% | 40.0% | -18.3% | -0.8 | noise |
| De'Andre Hunter | 6 | 59.3% | 50.0% | -9.3% | -0.5 | noise |
| Naji Marshall | 6 | 59.1% | 50.0% | -9.1% | -0.5 | noise |
| Kenrich Williams | 4 | 60.2% | 50.0% | -10.2% | -0.4 | noise |
| Tre Johnson | 4 | 59.2% | 50.0% | -9.2% | -0.4 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Cooper Flagg | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Ace Bailey | 8 | 65.6% | 62.5% | -3.1% | -0.2 | noise |
| Devin Booker | 9 | 68.2% | 66.7% | -1.5% | -0.1 | noise |
| Isaiah Jackson | 8 | 62.1% | 62.5% | +0.4% | 0.0 | noise |
| Zach LaVine | 5 | 59.9% | 60.0% | +0.1% | 0.0 | noise |
| Karl-Anthony Towns | 7 | 69.3% | 71.4% | +2.1% | 0.1 | noise |
| Jalen Brunson | 4 | 72.1% | 75.0% | +2.9% | 0.1 | noise |
| Andrew Nembhard | 6 | 63.5% | 66.7% | +3.2% | 0.2 | noise |
| Brandon Miller | 4 | 69.6% | 75.0% | +5.4% | 0.2 | noise |
| Kyle Kuzma | 7 | 65.4% | 71.4% | +6.1% | 0.3 | noise |
| Trae Young | 4 | 59.0% | 75.0% | +16.0% | 0.7 | noise |
| Keyonte George | 4 | 58.4% | 75.0% | +16.6% | 0.7 | noise |
| Brandin Podziemski | 5 | 59.9% | 80.0% | +20.1% | 0.9 | noise |
| Dyson Daniels | 4 | 76.5% | 100.0% | +23.5% | 1.1 | watch (running hot) |
| Jamal Murray | 4 | 78.4% | 100.0% | +21.6% | 1.1 | watch (running hot) |
| Stephon Castle | 4 | 70.9% | 100.0% | +29.1% | 1.3 | watch (running hot) |
| Jayson Tatum | 5 | 73.6% | 100.0% | +26.4% | 1.4 | watch (running hot) |
| Dillon Brooks | 8 | 68.3% | 100.0% | +31.7% | 2.0 | watch (running hot) |

## 10. Out-of-sample check (calibration)

Fit on the oldest 294 picks (2026-10-21 to 2026-11-16), tested on the newest 127 (2026-11-16 to 2026-12-01) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6867, with x0.85: 0.6863 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
