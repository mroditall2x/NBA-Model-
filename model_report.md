# Model error report

_Updated 2026-12-18 01:00 CT. 502 graded picks with a model probability (2026-10-21 to 2026-12-17). Report only: nothing here changes the model._

**Overall:** model said 63.2%, picks hit 57.6% (289-213). z = -2.7 -> LIKELY REAL (model too high).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 44 | 53.4% | 45.5% | -7.9% | -1.1 | watch (running cold) |
| 55-60% | 230 | 57.7% | 57.0% | -0.7% | -0.2 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST | 124 | 62.9% | 54.0% | -8.8% | -2.1 | LIKELY REAL (model too high) |
| PA | 13 | 67.3% | 46.2% | -21.2% | -1.7 | watch (running cold) |
| 3PM | 107 | 61.7% | 55.1% | -6.6% | -1.4 | watch (running cold) |
| PTS | 20 | 62.1% | 50.0% | -12.1% | -1.2 | watch (running cold) |
| REB | 91 | 62.0% | 58.2% | -3.8% | -0.8 | noise |
| PR | 26 | 69.8% | 65.4% | -4.4% | -0.5 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| PRA | 14 | 71.1% | 71.4% | +0.3% | 0.0 | noise |
| RA | 84 | 60.3% | 60.7% | +0.4% | 0.1 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 352 | 59.8% | 50.0% | -9.8% | -3.8 | LIKELY REAL (model too high) |
| More | 145 | 70.7% | 74.5% | +3.8% | 1.1 | watch (running hot) |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST Less | 97 | 60.5% | 46.4% | -14.1% | -2.9 | LIKELY REAL (model too high) |
| 3PM Less | 57 | 62.1% | 49.1% | -12.9% | -2.0 | LIKELY REAL (model too high) |
| PA Less | 8 | 57.1% | 25.0% | -32.1% | -1.8 | watch (running cold) |
| PTS Less | 14 | 55.6% | 35.7% | -19.9% | -1.5 | watch (running cold) |
| REB More | 15 | 75.4% | 66.7% | -8.7% | -0.8 | noise |
| PR Less | 13 | 55.0% | 46.2% | -8.8% | -0.6 | noise |
| REB Less | 75 | 59.0% | 56.0% | -3.0% | -0.5 | noise |
| RA Less | 70 | 58.1% | 57.1% | -1.0% | -0.2 | noise |
| PR More | 12 | 84.4% | 83.3% | -1.1% | -0.1 | noise |
| 3PM More | 50 | 61.3% | 62.0% | +0.7% | 0.1 | noise |
| RA More | 12 | 68.6% | 75.0% | +6.4% | 0.5 | noise |
| PRA More | 9 | 78.9% | 88.9% | +10.0% | 0.8 | noise |
| AST More | 26 | 70.8% | 80.8% | +9.9% | 1.2 | watch (running hot) |
| SB More | 8 | 79.0% | 100.0% | +21.0% | 1.5 | watch (running hot) |

## 5. By tier

| tier | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| standard | 334 | 59.0% | 50.0% | -9.0% | -3.4 | LIKELY REAL (model too high) |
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
| 3-6.5 | 155 | 62.3% | 54.2% | -8.1% | -2.1 | LIKELY REAL (model too high) |
| 7-15.5 | 114 | 61.1% | 52.6% | -8.5% | -1.9 | watch (running cold) |
| 0.5-2.5 | 195 | 64.5% | 60.5% | -4.0% | -1.2 | watch (running cold) |
| 16+ | 38 | 66.3% | 71.1% | +4.8% | 0.7 | noise |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 97 | 1.65 | 2.1 | +0.45 | 53% | 2.7 | LIKELY REAL (projects too low) |
| AST | 100 | 3.6 | 4.77 | +1.17 | 58% | 4.0 | LIKELY REAL (projects too low) |
| PA | 13 | 15.23 | 18.54 | +3.31 | 62% | 1.3 | watch (projects too low) |
| PR | 24 | 16.84 | 18.71 | +1.87 | 58% | 1.1 | watch (projects too low) |
| PRA | 14 | 22.8 | 24.5 | +1.70 | 57% | 1.0 | noise |
| PTS | 25 | 11.75 | 12.4 | +0.65 | 56% | 0.6 | noise |
| RA | 89 | 8.07 | 8.92 | +0.86 | 62% | 2.6 | LIKELY REAL (projects too low) |
| REB | 79 | 5.05 | 5.42 | +0.37 | 53% | 1.2 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 309 priced picks: hit 49.2% vs average break-even 59.1% (average price -144).
- Model's own EV was **negative at the posted price on 222 of 309** (those went 115-107, -31.02u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 37-50, -21.53u.

## 9. Players picked 4+ times

_Small samples: treat as a heads-up, not a rule._

| player | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Immanuel Quickley | 4 | 59.6% | 0.0% | -59.6% | -2.4 | LIKELY REAL (model too high) |
| Tari Eason | 10 | 62.1% | 30.0% | -32.1% | -2.1 | LIKELY REAL (model too high) |
| Franz Wagner | 7 | 64.4% | 28.6% | -35.8% | -2.0 | watch (running cold) |
| Caleb Martin | 5 | 63.2% | 20.0% | -43.2% | -2.0 | LIKELY REAL (model too high) |
| Jake LaRavia | 4 | 68.1% | 25.0% | -43.1% | -1.9 | watch (running cold) |
| Kyshawn George | 5 | 60.0% | 20.0% | -40.0% | -1.8 | watch (running cold) |
| Reed Sheppard | 4 | 63.8% | 25.0% | -38.8% | -1.6 | watch (running cold) |
| Derik Queen | 4 | 60.4% | 25.0% | -35.4% | -1.5 | watch (running cold) |
| Evan Mobley | 5 | 68.4% | 40.0% | -28.4% | -1.4 | watch (running cold) |
| Tristan da Silva | 4 | 59.8% | 25.0% | -34.8% | -1.4 | watch (running cold) |
| Myles Turner | 6 | 68.3% | 50.0% | -18.3% | -1.0 | noise |
| De'Andre Hunter | 7 | 58.7% | 42.9% | -15.8% | -0.9 | noise |
| Onyeka Okongwu | 5 | 60.0% | 40.0% | -20.0% | -0.9 | noise |
| Jordan Poole | 5 | 58.3% | 40.0% | -18.3% | -0.8 | noise |
| Ace Bailey | 9 | 65.0% | 55.6% | -9.4% | -0.6 | noise |
| Devin Booker | 10 | 67.1% | 60.0% | -7.1% | -0.5 | noise |
| Naji Marshall | 6 | 59.1% | 50.0% | -9.1% | -0.5 | noise |
| Trae Young | 6 | 57.9% | 50.0% | -7.9% | -0.4 | noise |
| Kenrich Williams | 4 | 60.2% | 50.0% | -10.2% | -0.4 | noise |
| Tre Johnson | 4 | 59.2% | 50.0% | -9.2% | -0.4 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Cooper Flagg | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| P.J. Washington | 7 | 62.9% | 57.1% | -5.8% | -0.3 | noise |
| Pascal Siakam | 5 | 61.3% | 60.0% | -1.3% | -0.1 | noise |
| Zach LaVine | 5 | 59.9% | 60.0% | +0.1% | 0.0 | noise |
| Isaiah Jackson | 8 | 62.1% | 62.5% | +0.4% | 0.0 | noise |
| Obi Toppin | 5 | 59.0% | 60.0% | +1.0% | 0.0 | noise |
| Karl-Anthony Towns | 7 | 69.3% | 71.4% | +2.1% | 0.1 | noise |
| Brandon Miller | 4 | 69.6% | 75.0% | +5.4% | 0.2 | noise |
| Kyle Kuzma | 9 | 63.8% | 66.7% | +2.9% | 0.2 | noise |
| Andrew Nembhard | 9 | 60.1% | 66.7% | +6.6% | 0.4 | noise |
| Dyson Daniels | 5 | 72.4% | 80.0% | +7.6% | 0.4 | noise |
| Jeremiah Fears | 4 | 59.4% | 75.0% | +15.6% | 0.6 | noise |
| Jalen Brunson | 5 | 69.2% | 80.0% | +10.8% | 0.6 | noise |
| Keyonte George | 4 | 58.4% | 75.0% | +16.6% | 0.7 | noise |
| Kelly Oubre Jr. | 4 | 55.6% | 75.0% | +19.4% | 0.8 | noise |
| Brandin Podziemski | 5 | 59.9% | 80.0% | +20.1% | 0.9 | noise |
| Jamal Murray | 4 | 78.4% | 100.0% | +21.6% | 1.1 | watch (running hot) |
| Stephon Castle | 4 | 70.9% | 100.0% | +29.1% | 1.3 | watch (running hot) |
| Jayson Tatum | 5 | 73.6% | 100.0% | +26.4% | 1.4 | watch (running hot) |
| Dillon Brooks | 8 | 68.3% | 100.0% | +31.7% | 2.0 | watch (running hot) |

## 10. Out-of-sample check (calibration)

Fit on the oldest 351 picks (2026-10-21 to 2026-11-22), tested on the newest 151 (2026-11-22 to 2026-12-17) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6829, with x0.85: 0.6832 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
