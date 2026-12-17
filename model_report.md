# Model error report

_Updated 2026-12-17 01:00 CT. 495 graded picks with a model probability (2026-10-21 to 2026-12-16). Report only: nothing here changes the model._

**Overall:** model said 63.4%, picks hit 57.6% (285-210). z = -2.7 -> LIKELY REAL (model too high).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 37 | 54.0% | 43.2% | -10.8% | -1.3 | watch (running cold) |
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
| REB | 89 | 62.3% | 57.3% | -5.0% | -1.0 | noise |
| PTS | 19 | 62.8% | 52.6% | -10.1% | -0.9 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| PR | 25 | 70.6% | 68.0% | -2.6% | -0.3 | noise |
| PRA | 12 | 74.5% | 75.0% | +0.5% | 0.0 | noise |
| RA | 83 | 60.4% | 60.2% | -0.2% | -0.0 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 348 | 59.9% | 50.3% | -9.6% | -3.7 | LIKELY REAL (model too high) |
| More | 142 | 71.1% | 73.9% | +2.9% | 0.8 | noise |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST Less | 97 | 60.5% | 46.4% | -14.1% | -2.9 | LIKELY REAL (model too high) |
| 3PM Less | 57 | 62.1% | 49.1% | -12.9% | -2.0 | LIKELY REAL (model too high) |
| PA Less | 8 | 57.1% | 25.0% | -32.1% | -1.8 | watch (running cold) |
| PTS Less | 13 | 56.1% | 38.5% | -17.6% | -1.3 | watch (running cold) |
| REB More | 14 | 77.1% | 64.3% | -12.8% | -1.2 | watch (running cold) |
| REB Less | 74 | 59.2% | 55.4% | -3.8% | -0.7 | noise |
| PR Less | 12 | 55.5% | 50.0% | -5.5% | -0.4 | noise |
| RA Less | 70 | 58.1% | 57.1% | -1.0% | -0.2 | noise |
| PR More | 12 | 84.4% | 83.3% | -1.1% | -0.1 | noise |
| 3PM More | 50 | 61.3% | 62.0% | +0.7% | 0.1 | noise |
| RA More | 11 | 70.2% | 72.7% | +2.6% | 0.2 | noise |
| PRA More | 8 | 82.5% | 87.5% | +5.0% | 0.4 | noise |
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
| 3-6.5 | 154 | 62.4% | 53.9% | -8.5% | -2.2 | LIKELY REAL (model too high) |
| 7-15.5 | 111 | 61.4% | 53.2% | -8.3% | -1.8 | watch (running cold) |
| 0.5-2.5 | 194 | 64.5% | 60.3% | -4.2% | -1.3 | watch (running cold) |
| 16+ | 36 | 67.1% | 72.2% | +5.1% | 0.7 | noise |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 97 | 1.65 | 2.1 | +0.45 | 53% | 2.7 | LIKELY REAL (projects too low) |
| AST | 100 | 3.6 | 4.77 | +1.17 | 58% | 4.0 | LIKELY REAL (projects too low) |
| PA | 13 | 15.23 | 18.54 | +3.31 | 62% | 1.3 | watch (projects too low) |
| PR | 23 | 17.08 | 19.0 | +1.92 | 57% | 1.1 | watch (projects too low) |
| PRA | 12 | 22.23 | 24.08 | +1.85 | 58% | 0.9 | noise |
| PTS | 24 | 11.78 | 12.42 | +0.64 | 54% | 0.6 | noise |
| RA | 88 | 8.03 | 8.86 | +0.83 | 61% | 2.5 | LIKELY REAL (projects too low) |
| REB | 77 | 5.08 | 5.49 | +0.41 | 53% | 1.4 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 303 priced picks: hit 49.2% vs average break-even 59.3% (average price -148).
- Model's own EV was **negative at the posted price on 218 of 303** (those went 113-105, -30.85u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 36-49, -21.62u.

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
| Obi Toppin | 4 | 61.7% | 50.0% | -11.7% | -0.5 | noise |
| Naji Marshall | 6 | 59.1% | 50.0% | -9.1% | -0.5 | noise |
| Trae Young | 6 | 57.9% | 50.0% | -7.9% | -0.4 | noise |
| Tre Johnson | 4 | 59.2% | 50.0% | -9.2% | -0.4 | noise |
| Kenrich Williams | 4 | 60.2% | 50.0% | -10.2% | -0.4 | noise |
| Cooper Flagg | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| P.J. Washington | 7 | 62.9% | 57.1% | -5.8% | -0.3 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Pascal Siakam | 5 | 61.3% | 60.0% | -1.3% | -0.1 | noise |
| Zach LaVine | 5 | 59.9% | 60.0% | +0.1% | 0.0 | noise |
| Isaiah Jackson | 8 | 62.1% | 62.5% | +0.4% | 0.0 | noise |
| Karl-Anthony Towns | 7 | 69.3% | 71.4% | +2.1% | 0.1 | noise |
| Andrew Nembhard | 8 | 61.2% | 62.5% | +1.3% | 0.1 | noise |
| Kyle Kuzma | 9 | 63.8% | 66.7% | +2.9% | 0.2 | noise |
| Brandon Miller | 4 | 69.6% | 75.0% | +5.4% | 0.2 | noise |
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

Fit on the oldest 346 picks (2026-10-21 to 2026-11-22), tested on the newest 149 (2026-11-22 to 2026-12-16) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6842, with x0.85: 0.6842 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
