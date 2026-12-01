# Model error report

_Updated 2026-12-01 01:00 CT. 411 graded picks with a model probability (2026-10-21 to 2026-11-30). Report only: nothing here changes the model._

**Overall:** model said 64.7%, picks hit 58.6% (241-170). z = -2.6 -> LIKELY REAL (model too high).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 19 | 54.0% | 36.8% | -17.2% | -1.5 | watch (running cold) |
| 55-60% | 164 | 57.8% | 58.5% | +0.7% | 0.2 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 3PM | 85 | 62.3% | 52.9% | -9.3% | -1.8 | watch (running cold) |
| REB | 74 | 63.6% | 54.1% | -9.6% | -1.7 | watch (running cold) |
| PA | 11 | 69.7% | 54.5% | -15.2% | -1.1 | watch (running cold) |
| AST | 106 | 64.0% | 59.4% | -4.6% | -1.0 | watch (running cold) |
| PTS | 15 | 64.9% | 53.3% | -11.6% | -1.0 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| PRA | 11 | 76.3% | 72.7% | -3.6% | -0.3 | noise |
| PR | 21 | 73.6% | 71.4% | -2.2% | -0.2 | noise |
| RA | 65 | 61.6% | 61.5% | -0.1% | -0.0 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 285 | 60.8% | 50.5% | -10.3% | -3.6 | LIKELY REAL (model too high) |
| More | 121 | 73.1% | 76.0% | +3.0% | 0.8 | noise |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 3PM Less | 55 | 62.3% | 49.1% | -13.2% | -2.0 | LIKELY REAL (model too high) |
| AST Less | 80 | 61.4% | 51.2% | -10.2% | -1.9 | watch (running cold) |
| REB Less | 59 | 60.1% | 50.8% | -9.2% | -1.5 | watch (running cold) |
| PTS Less | 9 | 56.7% | 33.3% | -23.3% | -1.4 | watch (running cold) |
| REB More | 14 | 77.1% | 64.3% | -12.8% | -1.2 | watch (running cold) |
| 3PM More | 30 | 62.2% | 60.0% | -2.2% | -0.3 | noise |
| PR Less | 8 | 55.8% | 50.0% | -5.8% | -0.3 | noise |
| RA Less | 52 | 58.9% | 57.7% | -1.2% | -0.2 | noise |
| PR More | 12 | 84.4% | 83.3% | -1.1% | -0.1 | noise |
| RA More | 11 | 70.2% | 72.7% | +2.6% | 0.2 | noise |
| PRA More | 8 | 82.5% | 87.5% | +5.0% | 0.4 | noise |
| AST More | 25 | 71.7% | 84.0% | +12.3% | 1.4 | watch (running hot) |
| SB More | 8 | 79.0% | 100.0% | +21.0% | 1.5 | watch (running hot) |

## 5. By tier

| tier | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| standard | 251 | 59.8% | 49.0% | -10.8% | -3.5 | LIKELY REAL (model too high) |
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
| 3-6.5 | 134 | 63.4% | 56.0% | -7.4% | -1.8 | watch (running cold) |
| 7-15.5 | 82 | 63.4% | 54.9% | -8.5% | -1.6 | watch (running cold) |
| 0.5-2.5 | 164 | 65.6% | 60.4% | -5.3% | -1.4 | watch (running cold) |
| 16+ | 31 | 69.1% | 71.0% | +1.8% | 0.2 | noise |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 75 | 1.6 | 2.08 | +0.48 | 52% | 2.4 | LIKELY REAL (projects too low) |
| AST | 82 | 3.34 | 4.3 | +0.97 | 55% | 3.0 | LIKELY REAL (projects too low) |
| PA | 11 | 15.33 | 18.91 | +3.58 | 55% | 1.2 | watch (projects too low) |
| PR | 19 | 18.13 | 19.84 | +1.71 | 53% | 0.9 | noise |
| PRA | 11 | 22.22 | 25.09 | +2.87 | 64% | 1.5 | watch (projects too low) |
| PTS | 20 | 12.27 | 12.85 | +0.58 | 50% | 0.5 | noise |
| RA | 70 | 8.03 | 8.81 | +0.79 | 61% | 1.9 | watch (projects too low) |
| REB | 62 | 5.05 | 5.55 | +0.50 | 58% | 1.4 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 222 priced picks: hit 48.6% vs average break-even 59.7% (average price -151).
- Model's own EV was **negative at the posted price on 152 of 222** (those went 81-71, -18.93u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 27-43, -23.21u.

## 9. Players picked 4+ times

_Small samples: treat as a heads-up, not a rule._

| player | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Tari Eason | 10 | 62.1% | 30.0% | -32.1% | -2.1 | LIKELY REAL (model too high) |
| Caleb Martin | 5 | 63.2% | 20.0% | -43.2% | -2.0 | LIKELY REAL (model too high) |
| Franz Wagner | 7 | 64.4% | 28.6% | -35.8% | -2.0 | watch (running cold) |
| Jake LaRavia | 4 | 68.1% | 25.0% | -43.1% | -1.9 | watch (running cold) |
| Kyshawn George | 4 | 60.6% | 25.0% | -35.6% | -1.5 | watch (running cold) |
| Tristan da Silva | 4 | 59.8% | 25.0% | -34.8% | -1.4 | watch (running cold) |
| Evan Mobley | 5 | 68.4% | 40.0% | -28.4% | -1.4 | watch (running cold) |
| P.J. Washington | 5 | 64.1% | 40.0% | -24.1% | -1.2 | watch (running cold) |
| Myles Turner | 6 | 68.3% | 50.0% | -18.3% | -1.0 | noise |
| Jordan Poole | 5 | 58.3% | 40.0% | -18.3% | -0.8 | noise |
| De'Andre Hunter | 6 | 59.3% | 50.0% | -9.3% | -0.5 | noise |
| Naji Marshall | 6 | 59.1% | 50.0% | -9.1% | -0.5 | noise |
| Ace Bailey | 7 | 66.4% | 57.1% | -9.3% | -0.5 | noise |
| Kenrich Williams | 4 | 60.2% | 50.0% | -10.2% | -0.4 | noise |
| Tre Johnson | 4 | 59.2% | 50.0% | -9.2% | -0.4 | noise |
| Cooper Flagg | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Andrew Nembhard | 5 | 65.3% | 60.0% | -5.3% | -0.3 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Devin Booker | 9 | 68.2% | 66.7% | -1.5% | -0.1 | noise |
| Isaiah Jackson | 8 | 62.1% | 62.5% | +0.4% | 0.0 | noise |
| Zach LaVine | 5 | 59.9% | 60.0% | +0.1% | 0.0 | noise |
| Karl-Anthony Towns | 7 | 69.3% | 71.4% | +2.1% | 0.1 | noise |
| Jalen Brunson | 4 | 72.1% | 75.0% | +2.9% | 0.1 | noise |
| Brandon Miller | 4 | 69.6% | 75.0% | +5.4% | 0.2 | noise |
| Kyle Kuzma | 7 | 65.4% | 71.4% | +6.1% | 0.3 | noise |
| Trae Young | 4 | 59.0% | 75.0% | +16.0% | 0.7 | noise |
| Keyonte George | 4 | 58.4% | 75.0% | +16.6% | 0.7 | noise |
| Brandin Podziemski | 5 | 59.9% | 80.0% | +20.1% | 0.9 | noise |
| Jamal Murray | 4 | 78.4% | 100.0% | +21.6% | 1.1 | watch (running hot) |
| Dyson Daniels | 4 | 76.5% | 100.0% | +23.5% | 1.1 | watch (running hot) |
| Stephon Castle | 4 | 70.9% | 100.0% | +29.1% | 1.3 | watch (running hot) |
| Jayson Tatum | 5 | 73.6% | 100.0% | +26.4% | 1.4 | watch (running hot) |
| Dillon Brooks | 8 | 68.3% | 100.0% | +31.7% | 2.0 | watch (running hot) |

## 10. Out-of-sample check (calibration)

Fit on the oldest 287 picks (2026-10-21 to 2026-11-16), tested on the newest 124 (2026-11-16 to 2026-11-30) that the fit never saw.

- Best extra shrink on the old picks: x0.9 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6967, with x0.9: 0.6954 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
