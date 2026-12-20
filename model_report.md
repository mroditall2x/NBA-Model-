# Model error report

_Updated 2026-12-20 01:15 CT. 515 graded picks with a model probability (2026-10-21 to 2026-12-19). Report only: nothing here changes the model._

**Overall:** model said 62.9%, picks hit 57.9% (298-217). z = -2.4 -> LIKELY REAL (model too high).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 57 | 53.1% | 50.9% | -2.2% | -0.3 | noise |
| 55-60% | 230 | 57.7% | 57.0% | -0.7% | -0.2 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST | 125 | 62.7% | 53.6% | -9.1% | -2.1 | LIKELY REAL (model too high) |
| PA | 14 | 66.3% | 42.9% | -23.4% | -1.9 | watch (running cold) |
| 3PM | 108 | 61.6% | 55.6% | -6.1% | -1.3 | watch (running cold) |
| PTS | 22 | 61.3% | 54.5% | -6.8% | -0.7 | noise |
| REB | 93 | 61.8% | 59.1% | -2.6% | -0.5 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| PR | 27 | 69.2% | 66.7% | -2.6% | -0.3 | noise |
| PRA | 16 | 68.7% | 68.8% | +0.1% | 0.0 | noise |
| RA | 87 | 60.0% | 60.9% | +0.9% | 0.2 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 358 | 59.7% | 50.3% | -9.4% | -3.6 | LIKELY REAL (model too high) |
| More | 152 | 69.7% | 74.3% | +4.6% | 1.3 | watch (running hot) |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST Less | 97 | 60.5% | 46.4% | -14.1% | -2.9 | LIKELY REAL (model too high) |
| 3PM Less | 57 | 62.1% | 49.1% | -12.9% | -2.0 | LIKELY REAL (model too high) |
| PA Less | 8 | 57.1% | 25.0% | -32.1% | -1.8 | watch (running cold) |
| PTS Less | 15 | 55.5% | 40.0% | -15.5% | -1.2 | watch (running cold) |
| REB More | 16 | 74.0% | 68.8% | -5.2% | -0.5 | noise |
| REB Less | 76 | 58.9% | 56.6% | -2.3% | -0.4 | noise |
| PR Less | 14 | 54.9% | 50.0% | -4.9% | -0.4 | noise |
| RA Less | 72 | 58.0% | 56.9% | -1.1% | -0.2 | noise |
| PR More | 12 | 84.4% | 83.3% | -1.1% | -0.1 | noise |
| 3PM More | 51 | 61.1% | 62.7% | +1.7% | 0.2 | noise |
| RA More | 13 | 67.2% | 76.9% | +9.8% | 0.8 | noise |
| AST More | 27 | 70.0% | 77.8% | +7.8% | 0.9 | noise |
| PRA More | 10 | 76.0% | 90.0% | +14.0% | 1.1 | watch (running hot) |
| SB More | 8 | 79.0% | 100.0% | +21.0% | 1.5 | watch (running hot) |

## 5. By tier

| tier | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| standard | 334 | 59.0% | 50.0% | -9.0% | -3.4 | LIKELY REAL (model too high) |
| extra-line | 15 | 65.6% | 46.7% | -19.0% | -1.6 | watch (running cold) |
| 62-65 | 14 | 63.4% | 50.0% | -13.4% | -1.0 | watch (running cold) |
| 65-70 | 14 | 67.4% | 57.1% | -10.2% | -0.8 | noise |
| goblin | 43 | 85.1% | 83.7% | -1.4% | -0.3 | noise |
| even | 10 | 50.4% | 50.0% | -0.4% | -0.0 | noise |
| 70+ | 11 | 73.7% | 81.8% | +8.1% | 0.6 | noise |
| card-standard | 8 | 62.4% | 75.0% | +12.6% | 0.7 | noise |
| four | 33 | 62.9% | 75.8% | +12.8% | 1.6 | watch (running hot) |
| extra-goblin | 11 | 82.0% | 100.0% | +18.0% | 1.6 | watch (running hot) |

## 6. By line size

| line_size | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 7-15.5 | 120 | 60.7% | 51.7% | -9.0% | -2.1 | LIKELY REAL (model too high) |
| 3-6.5 | 160 | 62.0% | 55.6% | -6.4% | -1.7 | watch (running cold) |
| 0.5-2.5 | 196 | 64.4% | 60.7% | -3.7% | -1.1 | watch (running cold) |
| 16+ | 39 | 65.8% | 71.8% | +6.0% | 0.8 | noise |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 98 | 1.65 | 2.1 | +0.45 | 53% | 2.7 | LIKELY REAL (projects too low) |
| AST | 101 | 3.64 | 4.75 | +1.11 | 57% | 3.8 | LIKELY REAL (projects too low) |
| PA | 14 | 14.96 | 17.43 | +2.47 | 57% | 1.0 | noise |
| PR | 25 | 16.55 | 18.36 | +1.81 | 60% | 1.2 | watch (projects too low) |
| PRA | 16 | 22.37 | 24.69 | +2.32 | 62% | 1.5 | watch (projects too low) |
| PTS | 27 | 11.54 | 12.11 | +0.58 | 56% | 0.6 | noise |
| RA | 92 | 8.06 | 9.04 | +0.98 | 62% | 2.9 | LIKELY REAL (projects too low) |
| REB | 81 | 5.04 | 5.41 | +0.36 | 53% | 1.2 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 322 priced picks: hit 50.0% vs average break-even 58.7% (average price -139).
- Model's own EV was **negative at the posted price on 226 of 322** (those went 118-108, -29.36u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 43-53, -18.32u.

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
| Derik Queen | 5 | 59.2% | 40.0% | -19.2% | -0.9 | noise |
| Onyeka Okongwu | 5 | 60.0% | 40.0% | -20.0% | -0.9 | noise |
| De'Andre Hunter | 7 | 58.7% | 42.9% | -15.8% | -0.9 | noise |
| Jordan Poole | 5 | 58.3% | 40.0% | -18.3% | -0.8 | noise |
| Ace Bailey | 9 | 65.0% | 55.6% | -9.4% | -0.6 | noise |
| Devin Booker | 10 | 67.1% | 60.0% | -7.1% | -0.5 | noise |
| Naji Marshall | 6 | 59.1% | 50.0% | -9.1% | -0.5 | noise |
| Trae Young | 6 | 57.9% | 50.0% | -7.9% | -0.4 | noise |
| Tre Johnson | 4 | 59.2% | 50.0% | -9.2% | -0.4 | noise |
| Kenrich Williams | 4 | 60.2% | 50.0% | -10.2% | -0.4 | noise |
| P.J. Washington | 7 | 62.9% | 57.1% | -5.8% | -0.3 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Sidy Cissoko | 4 | 55.8% | 50.0% | -5.8% | -0.2 | noise |
| Pascal Siakam | 5 | 61.3% | 60.0% | -1.3% | -0.1 | noise |
| Isaiah Jackson | 8 | 62.1% | 62.5% | +0.4% | 0.0 | noise |
| Zach LaVine | 5 | 59.9% | 60.0% | +0.1% | 0.0 | noise |
| Obi Toppin | 5 | 59.0% | 60.0% | +1.0% | 0.0 | noise |
| Karl-Anthony Towns | 7 | 69.3% | 71.4% | +2.1% | 0.1 | noise |
| Cooper Flagg | 5 | 55.9% | 60.0% | +4.1% | 0.2 | noise |
| Brandon Miller | 4 | 69.6% | 75.0% | +5.4% | 0.2 | noise |
| Kyle Kuzma | 9 | 63.8% | 66.7% | +2.9% | 0.2 | noise |
| Dyson Daniels | 5 | 72.4% | 80.0% | +7.6% | 0.4 | noise |
| Andrew Nembhard | 9 | 60.1% | 66.7% | +6.6% | 0.4 | noise |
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

Fit on the oldest 360 picks (2026-10-21 to 2026-11-23), tested on the newest 155 (2026-11-23 to 2026-12-19) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6800, with x0.85: 0.6808 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
