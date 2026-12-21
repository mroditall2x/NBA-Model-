# Model error report

_Updated 2026-12-20 23:39 CT. 526 graded picks with a model probability (2026-10-21 to 2026-12-20). Report only: nothing here changes the model._

**Overall:** model said 62.7%, picks hit 57.6% (303-223). z = -2.5 -> LIKELY REAL (model too high).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 67 | 52.9% | 50.7% | -2.2% | -0.4 | noise |
| 55-60% | 231 | 57.7% | 56.7% | -1.0% | -0.3 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST | 126 | 62.6% | 53.2% | -9.5% | -2.2 | LIKELY REAL (model too high) |
| PA | 14 | 66.3% | 42.9% | -23.4% | -1.9 | watch (running cold) |
| 3PM | 110 | 61.5% | 55.5% | -6.0% | -1.3 | watch (running cold) |
| PRA | 18 | 67.0% | 61.1% | -5.9% | -0.6 | noise |
| REB | 93 | 61.8% | 59.1% | -2.6% | -0.5 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| PTS | 23 | 60.9% | 56.5% | -4.4% | -0.4 | noise |
| RA | 89 | 59.9% | 59.6% | -0.3% | -0.1 | noise |
| PR | 30 | 67.4% | 70.0% | +2.6% | 0.3 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 363 | 59.6% | 49.9% | -9.7% | -3.8 | LIKELY REAL (model too high) |
| More | 158 | 69.1% | 74.1% | +5.0% | 1.4 | watch (running hot) |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST Less | 97 | 60.5% | 46.4% | -14.1% | -2.9 | LIKELY REAL (model too high) |
| 3PM Less | 57 | 62.1% | 49.1% | -12.9% | -2.0 | LIKELY REAL (model too high) |
| PRA Less | 8 | 55.8% | 25.0% | -30.8% | -1.8 | watch (running cold) |
| PA Less | 8 | 57.1% | 25.0% | -32.1% | -1.8 | watch (running cold) |
| PTS Less | 15 | 55.5% | 40.0% | -15.5% | -1.2 | watch (running cold) |
| REB More | 16 | 74.0% | 68.8% | -5.2% | -0.5 | noise |
| RA Less | 74 | 57.9% | 55.4% | -2.5% | -0.4 | noise |
| REB Less | 76 | 58.9% | 56.6% | -2.3% | -0.4 | noise |
| PR Less | 15 | 54.7% | 53.3% | -1.4% | -0.1 | noise |
| 3PM More | 53 | 60.9% | 62.3% | +1.4% | 0.2 | noise |
| PR More | 14 | 79.6% | 85.7% | +6.1% | 0.6 | noise |
| AST More | 28 | 69.2% | 75.0% | +5.8% | 0.7 | noise |
| RA More | 13 | 67.2% | 76.9% | +9.8% | 0.8 | noise |
| PRA More | 10 | 76.0% | 90.0% | +14.0% | 1.1 | watch (running hot) |
| PTS More | 8 | 71.1% | 87.5% | +16.4% | 1.1 | watch (running hot) |
| SB More | 8 | 79.0% | 100.0% | +21.0% | 1.5 | watch (running hot) |

## 5. By tier

| tier | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| standard | 335 | 59.0% | 49.9% | -9.2% | -3.4 | LIKELY REAL (model too high) |
| extra-line | 15 | 65.6% | 46.7% | -19.0% | -1.6 | watch (running cold) |
| 62-65 | 14 | 63.4% | 50.0% | -13.4% | -1.0 | watch (running cold) |
| 65-70 | 14 | 67.4% | 57.1% | -10.2% | -0.8 | noise |
| goblin | 43 | 85.1% | 83.7% | -1.4% | -0.3 | noise |
| even | 13 | 50.6% | 46.2% | -4.5% | -0.3 | noise |
| value | 10 | 53.0% | 50.0% | -3.0% | -0.2 | noise |
| 70+ | 11 | 73.7% | 81.8% | +8.1% | 0.6 | noise |
| card-standard | 8 | 62.4% | 75.0% | +12.6% | 0.7 | noise |
| extra-goblin | 11 | 82.0% | 100.0% | +18.0% | 1.6 | watch (running hot) |
| four | 33 | 62.9% | 75.8% | +12.8% | 1.6 | watch (running hot) |
| star | 8 | 51.1% | 87.5% | +36.4% | 2.1 | LIKELY REAL (model too low) |

## 6. By line size

| line_size | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 7-15.5 | 124 | 60.4% | 50.0% | -10.4% | -2.4 | LIKELY REAL (model too high) |
| 3-6.5 | 161 | 61.9% | 55.9% | -6.0% | -1.6 | watch (running cold) |
| 0.5-2.5 | 198 | 64.3% | 60.6% | -3.7% | -1.1 | watch (running cold) |
| 16+ | 43 | 64.5% | 72.1% | +7.6% | 1.1 | watch (running hot) |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 100 | 1.67 | 2.12 | +0.45 | 53% | 2.8 | LIKELY REAL (projects too low) |
| AST | 102 | 3.69 | 4.77 | +1.09 | 57% | 3.7 | LIKELY REAL (projects too low) |
| PA | 14 | 14.96 | 17.43 | +2.47 | 57% | 1.0 | noise |
| PR | 28 | 17.42 | 19.25 | +1.83 | 57% | 1.3 | watch (projects too low) |
| PRA | 18 | 22.19 | 25.22 | +3.03 | 67% | 2.0 | watch (projects too low) |
| PTS | 28 | 11.36 | 11.96 | +0.60 | 57% | 0.6 | noise |
| RA | 94 | 8.12 | 9.19 | +1.07 | 63% | 3.2 | LIKELY REAL (projects too low) |
| REB | 81 | 5.04 | 5.41 | +0.36 | 53% | 1.2 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 333 priced picks: hit 49.8% vs average break-even 58.5% (average price -135).
- Model's own EV was **negative at the posted price on 231 of 333** (those went 122-109, -27.09u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 44-58, -22.32u.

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
| Pascal Siakam | 6 | 60.1% | 50.0% | -10.1% | -0.5 | noise |
| Trae Young | 6 | 57.9% | 50.0% | -7.9% | -0.4 | noise |
| Kenrich Williams | 4 | 60.2% | 50.0% | -10.2% | -0.4 | noise |
| Tre Johnson | 4 | 59.2% | 50.0% | -9.2% | -0.4 | noise |
| P.J. Washington | 7 | 62.9% | 57.1% | -5.8% | -0.3 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Sidy Cissoko | 4 | 55.8% | 50.0% | -5.8% | -0.2 | noise |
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

Fit on the oldest 368 picks (2026-10-21 to 2026-11-24), tested on the newest 158 (2026-11-25 to 2026-12-20) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6804, with x0.85: 0.6813 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
