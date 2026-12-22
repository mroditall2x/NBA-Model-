# Model error report

_Updated 2026-12-22 01:45 CT. 534 graded picks with a model probability (2026-10-21 to 2026-12-21). Report only: nothing here changes the model._

**Overall:** model said 62.5%, picks hit 57.7% (308-226). z = -2.4 -> LIKELY REAL (model too high).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 75 | 52.7% | 52.0% | -0.7% | -0.1 | noise |
| 55-60% | 231 | 57.7% | 56.7% | -1.0% | -0.3 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST | 127 | 62.5% | 52.8% | -9.8% | -2.3 | LIKELY REAL (model too high) |
| PA | 14 | 66.3% | 42.9% | -23.4% | -1.9 | watch (running cold) |
| 3PM | 111 | 61.4% | 55.9% | -5.5% | -1.2 | watch (running cold) |
| PRA | 18 | 67.0% | 61.1% | -5.9% | -0.6 | noise |
| REB | 94 | 61.7% | 58.5% | -3.2% | -0.6 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| PTS | 24 | 60.5% | 58.3% | -2.2% | -0.2 | noise |
| RA | 91 | 59.7% | 60.4% | +0.8% | 0.2 | noise |
| PR | 32 | 66.5% | 68.8% | +2.2% | 0.3 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 366 | 59.5% | 50.0% | -9.5% | -3.7 | LIKELY REAL (model too high) |
| More | 163 | 68.5% | 73.6% | +5.2% | 1.5 | watch (running hot) |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST Less | 97 | 60.5% | 46.4% | -14.1% | -2.9 | LIKELY REAL (model too high) |
| 3PM Less | 57 | 62.1% | 49.1% | -12.9% | -2.0 | LIKELY REAL (model too high) |
| PRA Less | 8 | 55.8% | 25.0% | -30.8% | -1.8 | watch (running cold) |
| PA Less | 8 | 57.1% | 25.0% | -32.1% | -1.8 | watch (running cold) |
| PTS Less | 15 | 55.5% | 40.0% | -15.5% | -1.2 | watch (running cold) |
| REB Less | 77 | 58.8% | 55.8% | -3.0% | -0.5 | noise |
| REB More | 16 | 74.0% | 68.8% | -5.2% | -0.5 | noise |
| RA Less | 75 | 57.8% | 56.0% | -1.8% | -0.3 | noise |
| PR Less | 16 | 54.7% | 56.2% | +1.5% | 0.1 | noise |
| PR More | 15 | 77.8% | 80.0% | +2.2% | 0.2 | noise |
| 3PM More | 54 | 60.6% | 63.0% | +2.4% | 0.4 | noise |
| AST More | 29 | 68.5% | 72.4% | +3.9% | 0.5 | noise |
| RA More | 14 | 65.8% | 78.6% | +12.7% | 1.1 | watch (running hot) |
| PRA More | 10 | 76.0% | 90.0% | +14.0% | 1.1 | watch (running hot) |
| PTS More | 9 | 68.9% | 88.9% | +19.9% | 1.4 | watch (running hot) |
| SB More | 8 | 79.0% | 100.0% | +21.0% | 1.5 | watch (running hot) |

## 5. By tier

| tier | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| standard | 335 | 59.0% | 49.9% | -9.2% | -3.4 | LIKELY REAL (model too high) |
| extra-line | 15 | 65.6% | 46.7% | -19.0% | -1.6 | watch (running cold) |
| 62-65 | 14 | 63.4% | 50.0% | -13.4% | -1.0 | watch (running cold) |
| 65-70 | 14 | 67.4% | 57.1% | -10.2% | -0.8 | noise |
| value | 11 | 53.1% | 45.5% | -7.6% | -0.5 | noise |
| goblin | 43 | 85.1% | 83.7% | -1.4% | -0.3 | noise |
| even | 18 | 50.4% | 55.6% | +5.2% | 0.4 | noise |
| 70+ | 11 | 73.7% | 81.8% | +8.1% | 0.6 | noise |
| card-standard | 8 | 62.4% | 75.0% | +12.6% | 0.7 | noise |
| extra-goblin | 11 | 82.0% | 100.0% | +18.0% | 1.6 | watch (running hot) |
| four | 33 | 62.9% | 75.8% | +12.8% | 1.6 | watch (running hot) |
| star | 10 | 51.2% | 80.0% | +28.8% | 1.8 | watch (running hot) |

## 6. By line size

| line_size | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 7-15.5 | 128 | 60.1% | 50.0% | -10.1% | -2.4 | LIKELY REAL (model too high) |
| 3-6.5 | 162 | 61.9% | 56.2% | -5.7% | -1.5 | watch (running cold) |
| 0.5-2.5 | 199 | 64.2% | 60.8% | -3.4% | -1.0 | watch (running cold) |
| 16+ | 45 | 64.0% | 71.1% | +7.1% | 1.0 | watch (running hot) |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 101 | 1.68 | 2.13 | +0.45 | 52% | 2.8 | LIKELY REAL (projects too low) |
| AST | 103 | 3.73 | 4.8 | +1.07 | 56% | 3.7 | LIKELY REAL (projects too low) |
| PA | 14 | 14.96 | 17.43 | +2.47 | 57% | 1.0 | noise |
| PR | 30 | 17.81 | 19.07 | +1.26 | 53% | 0.9 | noise |
| PRA | 18 | 22.19 | 25.22 | +3.03 | 67% | 2.0 | watch (projects too low) |
| PTS | 29 | 11.2 | 11.79 | +0.59 | 59% | 0.6 | noise |
| RA | 96 | 8.12 | 9.22 | +1.10 | 64% | 3.3 | LIKELY REAL (projects too low) |
| REB | 82 | 5.12 | 5.57 | +0.46 | 54% | 1.5 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 341 priced picks: hit 50.1% vs average break-even 58.3% (average price -132).
- Model's own EV was **negative at the posted price on 234 of 341** (those went 124-110, -26.32u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 47-60, -21.04u.

## 9. Players picked 4+ times

_Small samples: treat as a heads-up, not a rule._

| player | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Immanuel Quickley | 4 | 59.6% | 0.0% | -59.6% | -2.4 | LIKELY REAL (model too high) |
| Jake LaRavia | 5 | 65.2% | 20.0% | -45.2% | -2.2 | LIKELY REAL (model too high) |
| Tari Eason | 10 | 62.1% | 30.0% | -32.1% | -2.1 | LIKELY REAL (model too high) |
| Franz Wagner | 7 | 64.4% | 28.6% | -35.8% | -2.0 | watch (running cold) |
| Caleb Martin | 5 | 63.2% | 20.0% | -43.2% | -2.0 | LIKELY REAL (model too high) |
| Kyshawn George | 5 | 60.0% | 20.0% | -40.0% | -1.8 | watch (running cold) |
| Reed Sheppard | 4 | 63.8% | 25.0% | -38.8% | -1.6 | watch (running cold) |
| Evan Mobley | 5 | 68.4% | 40.0% | -28.4% | -1.4 | watch (running cold) |
| Tristan da Silva | 4 | 59.8% | 25.0% | -34.8% | -1.4 | watch (running cold) |
| Jaden McDaniels | 4 | 54.5% | 25.0% | -29.5% | -1.2 | watch (running cold) |
| Myles Turner | 6 | 68.3% | 50.0% | -18.3% | -1.0 | noise |
| De'Andre Hunter | 7 | 58.7% | 42.9% | -15.8% | -0.9 | noise |
| Onyeka Okongwu | 5 | 60.0% | 40.0% | -20.0% | -0.9 | noise |
| Jordan Poole | 5 | 58.3% | 40.0% | -18.3% | -0.8 | noise |
| Ace Bailey | 9 | 65.0% | 55.6% | -9.4% | -0.6 | noise |
| Naji Marshall | 6 | 59.1% | 50.0% | -9.1% | -0.5 | noise |
| Devin Booker | 10 | 67.1% | 60.0% | -7.1% | -0.5 | noise |
| Pascal Siakam | 6 | 60.1% | 50.0% | -10.1% | -0.5 | noise |
| Trae Young | 6 | 57.9% | 50.0% | -7.9% | -0.4 | noise |
| Tre Johnson | 4 | 59.2% | 50.0% | -9.2% | -0.4 | noise |
| Kenrich Williams | 4 | 60.2% | 50.0% | -10.2% | -0.4 | noise |
| Derik Queen | 6 | 58.4% | 50.0% | -8.4% | -0.4 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Karl-Anthony Towns | 8 | 67.3% | 62.5% | -4.8% | -0.3 | noise |
| P.J. Washington | 7 | 62.9% | 57.1% | -5.8% | -0.3 | noise |
| Sidy Cissoko | 4 | 55.8% | 50.0% | -5.8% | -0.2 | noise |
| Isaiah Jackson | 8 | 62.1% | 62.5% | +0.4% | 0.0 | noise |
| Obi Toppin | 5 | 59.0% | 60.0% | +1.0% | 0.0 | noise |
| Zach LaVine | 5 | 59.9% | 60.0% | +0.1% | 0.0 | noise |
| Cooper Flagg | 5 | 55.9% | 60.0% | +4.1% | 0.2 | noise |
| Brandon Miller | 4 | 69.6% | 75.0% | +5.4% | 0.2 | noise |
| Kyle Kuzma | 9 | 63.8% | 66.7% | +2.9% | 0.2 | noise |
| Dyson Daniels | 5 | 72.4% | 80.0% | +7.6% | 0.4 | noise |
| Andrew Nembhard | 9 | 60.1% | 66.7% | +6.6% | 0.4 | noise |
| Jalen Brunson | 5 | 69.2% | 80.0% | +10.8% | 0.6 | noise |
| Keyonte George | 4 | 58.4% | 75.0% | +16.6% | 0.7 | noise |
| Kelly Oubre Jr. | 4 | 55.6% | 75.0% | +19.4% | 0.8 | noise |
| Brandin Podziemski | 5 | 59.9% | 80.0% | +20.1% | 0.9 | noise |
| Jeremiah Fears | 5 | 57.7% | 80.0% | +22.3% | 1.0 | watch (running hot) |
| Jamal Murray | 4 | 78.4% | 100.0% | +21.6% | 1.1 | watch (running hot) |
| Stephon Castle | 4 | 70.9% | 100.0% | +29.1% | 1.3 | watch (running hot) |
| Jayson Tatum | 5 | 73.6% | 100.0% | +26.4% | 1.4 | watch (running hot) |
| Dillon Brooks | 8 | 68.3% | 100.0% | +31.7% | 2.0 | watch (running hot) |

## 10. Out-of-sample check (calibration)

Fit on the oldest 373 picks (2026-10-21 to 2026-11-25), tested on the newest 161 (2026-11-25 to 2026-12-21) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6814, with x0.85: 0.6821 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
