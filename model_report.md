# Model error report

_Updated 2026-12-26 01:30 CT. 548 graded picks with a model probability (2026-10-21 to 2026-12-25). Report only: nothing here changes the model._

**Overall:** model said 62.2%, picks hit 57.5% (315-233). z = -2.3 -> LIKELY REAL (model too high).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 88 | 52.5% | 52.3% | -0.3% | -0.0 | noise |
| 55-60% | 232 | 57.7% | 56.5% | -1.2% | -0.4 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST | 131 | 62.2% | 53.4% | -8.8% | -2.1 | LIKELY REAL (model too high) |
| PA | 14 | 66.3% | 42.9% | -23.4% | -1.9 | watch (running cold) |
| 3PM | 114 | 61.1% | 56.1% | -5.0% | -1.1 | watch (running cold) |
| PRA | 20 | 65.6% | 55.0% | -10.6% | -1.1 | watch (running cold) |
| REB | 95 | 61.6% | 57.9% | -3.7% | -0.8 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| PTS | 25 | 60.2% | 56.0% | -4.2% | -0.4 | noise |
| RA | 93 | 59.5% | 60.2% | +0.7% | 0.1 | noise |
| PR | 33 | 66.0% | 69.7% | +3.7% | 0.5 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 370 | 59.5% | 49.5% | -10.0% | -3.9 | LIKELY REAL (model too high) |
| More | 173 | 67.5% | 73.4% | +5.9% | 1.7 | watch (running hot) |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST Less | 98 | 60.5% | 45.9% | -14.6% | -3.0 | LIKELY REAL (model too high) |
| 3PM Less | 58 | 61.9% | 48.3% | -13.6% | -2.1 | LIKELY REAL (model too high) |
| PRA Less | 9 | 55.7% | 22.2% | -33.5% | -2.0 | LIKELY REAL (model too high) |
| PA Less | 8 | 57.1% | 25.0% | -32.1% | -1.8 | watch (running cold) |
| PTS Less | 15 | 55.5% | 40.0% | -15.5% | -1.2 | watch (running cold) |
| REB Less | 78 | 58.7% | 55.1% | -3.6% | -0.7 | noise |
| REB More | 16 | 74.0% | 68.8% | -5.2% | -0.5 | noise |
| RA Less | 75 | 57.8% | 56.0% | -1.8% | -0.3 | noise |
| PR Less | 16 | 54.7% | 56.2% | +1.5% | 0.1 | noise |
| PR More | 16 | 76.0% | 81.2% | +5.2% | 0.5 | noise |
| 3PM More | 56 | 60.3% | 64.3% | +4.0% | 0.6 | noise |
| PRA More | 11 | 73.7% | 81.8% | +8.1% | 0.7 | noise |
| RA More | 16 | 64.1% | 75.0% | +10.9% | 0.9 | noise |
| PTS More | 10 | 67.2% | 80.0% | +12.8% | 0.9 | noise |
| AST More | 32 | 66.9% | 75.0% | +8.1% | 1.0 | watch (running hot) |
| SB More | 8 | 79.0% | 100.0% | +21.0% | 1.5 | watch (running hot) |

## 5. By tier

| tier | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| standard | 335 | 59.0% | 49.9% | -9.2% | -3.4 | LIKELY REAL (model too high) |
| extra-line | 15 | 65.6% | 46.7% | -19.0% | -1.6 | watch (running cold) |
| value | 18 | 52.9% | 38.9% | -14.0% | -1.2 | watch (running cold) |
| 62-65 | 14 | 63.4% | 50.0% | -13.4% | -1.0 | watch (running cold) |
| 65-70 | 14 | 67.4% | 57.1% | -10.2% | -0.8 | noise |
| goblin | 43 | 85.1% | 83.7% | -1.4% | -0.3 | noise |
| even | 20 | 50.5% | 50.0% | -0.5% | -0.0 | noise |
| 70+ | 11 | 73.7% | 81.8% | +8.1% | 0.6 | noise |
| card-standard | 8 | 62.4% | 75.0% | +12.6% | 0.7 | noise |
| extra-goblin | 11 | 82.0% | 100.0% | +18.0% | 1.6 | watch (running hot) |
| four | 33 | 62.9% | 75.8% | +12.8% | 1.6 | watch (running hot) |
| star | 15 | 51.3% | 86.7% | +35.4% | 2.7 | LIKELY REAL (model too low) |

## 6. By line size

| line_size | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 7-15.5 | 131 | 59.9% | 50.4% | -9.5% | -2.3 | LIKELY REAL (model too high) |
| 3-6.5 | 165 | 61.7% | 56.4% | -5.3% | -1.4 | watch (running cold) |
| 0.5-2.5 | 203 | 64.0% | 60.6% | -3.4% | -1.0 | watch (running cold) |
| 16+ | 49 | 63.0% | 67.3% | +4.3% | 0.7 | noise |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 104 | 1.68 | 2.19 | +0.52 | 54% | 3.2 | LIKELY REAL (projects too low) |
| AST | 107 | 3.81 | 4.92 | +1.10 | 58% | 3.9 | LIKELY REAL (projects too low) |
| PA | 14 | 14.96 | 17.43 | +2.47 | 57% | 1.0 | noise |
| PR | 31 | 18.05 | 19.32 | +1.27 | 55% | 0.9 | noise |
| PRA | 20 | 22.51 | 25.15 | +2.64 | 65% | 1.8 | watch (projects too low) |
| PTS | 30 | 11.68 | 12.1 | +0.42 | 57% | 0.5 | noise |
| RA | 98 | 8.15 | 9.23 | +1.08 | 63% | 3.3 | LIKELY REAL (projects too low) |
| REB | 83 | 5.17 | 5.67 | +0.50 | 54% | 1.7 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 355 priced picks: hit 50.1% vs average break-even 58.1% (average price -130).
- Model's own EV was **negative at the posted price on 242 of 355** (those went 130-112, -23.37u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 48-65, -25.13u.

## 9. Players picked 4+ times

_Small samples: treat as a heads-up, not a rule._

| player | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Immanuel Quickley | 4 | 59.6% | 0.0% | -59.6% | -2.4 | LIKELY REAL (model too high) |
| Jake LaRavia | 6 | 62.9% | 16.7% | -46.2% | -2.4 | LIKELY REAL (model too high) |
| Tari Eason | 10 | 62.1% | 30.0% | -32.1% | -2.1 | LIKELY REAL (model too high) |
| Franz Wagner | 7 | 64.4% | 28.6% | -35.8% | -2.0 | watch (running cold) |
| Caleb Martin | 5 | 63.2% | 20.0% | -43.2% | -2.0 | LIKELY REAL (model too high) |
| Kyshawn George | 5 | 60.0% | 20.0% | -40.0% | -1.8 | watch (running cold) |
| Reed Sheppard | 4 | 63.8% | 25.0% | -38.8% | -1.6 | watch (running cold) |
| Evan Mobley | 5 | 68.4% | 40.0% | -28.4% | -1.4 | watch (running cold) |
| Tristan da Silva | 4 | 59.8% | 25.0% | -34.8% | -1.4 | watch (running cold) |
| Saddiq Bey | 4 | 58.0% | 25.0% | -33.0% | -1.3 | watch (running cold) |
| Nikola Jokic | 4 | 53.4% | 25.0% | -28.4% | -1.1 | watch (running cold) |
| Myles Turner | 6 | 68.3% | 50.0% | -18.3% | -1.0 | noise |
| Kenrich Williams | 5 | 59.7% | 40.0% | -19.7% | -0.9 | noise |
| Cam Spencer | 4 | 48.7% | 25.0% | -23.7% | -0.9 | noise |
| Onyeka Okongwu | 5 | 60.0% | 40.0% | -20.0% | -0.9 | noise |
| De'Andre Hunter | 7 | 58.7% | 42.9% | -15.8% | -0.9 | noise |
| Jordan Poole | 5 | 58.3% | 40.0% | -18.3% | -0.8 | noise |
| Jaden McDaniels | 5 | 53.7% | 40.0% | -13.7% | -0.6 | noise |
| Ace Bailey | 9 | 65.0% | 55.6% | -9.4% | -0.6 | noise |
| Pascal Siakam | 6 | 60.1% | 50.0% | -10.1% | -0.5 | noise |
| Devin Booker | 10 | 67.1% | 60.0% | -7.1% | -0.5 | noise |
| Naji Marshall | 6 | 59.1% | 50.0% | -9.1% | -0.5 | noise |
| Tre Johnson | 4 | 59.2% | 50.0% | -9.2% | -0.4 | noise |
| Trae Young | 6 | 57.9% | 50.0% | -7.9% | -0.4 | noise |
| Derik Queen | 6 | 58.4% | 50.0% | -8.4% | -0.4 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| P.J. Washington | 7 | 62.9% | 57.1% | -5.8% | -0.3 | noise |
| Karl-Anthony Towns | 8 | 67.3% | 62.5% | -4.8% | -0.3 | noise |
| Sidy Cissoko | 4 | 55.8% | 50.0% | -5.8% | -0.2 | noise |
| Obi Toppin | 5 | 59.0% | 60.0% | +1.0% | 0.0 | noise |
| Isaiah Jackson | 8 | 62.1% | 62.5% | +0.4% | 0.0 | noise |
| Zach LaVine | 5 | 59.9% | 60.0% | +0.1% | 0.0 | noise |
| Kyle Kuzma | 9 | 63.8% | 66.7% | +2.9% | 0.2 | noise |
| Brandon Miller | 4 | 69.6% | 75.0% | +5.4% | 0.2 | noise |
| Dyson Daniels | 5 | 72.4% | 80.0% | +7.6% | 0.4 | noise |
| Jalen Brunson | 5 | 69.2% | 80.0% | +10.8% | 0.6 | noise |
| Cooper Flagg | 6 | 55.2% | 66.7% | +11.5% | 0.6 | noise |
| Andrew Nembhard | 10 | 59.3% | 70.0% | +10.7% | 0.7 | noise |
| Keyonte George | 4 | 58.4% | 75.0% | +16.6% | 0.7 | noise |
| Kelly Oubre Jr. | 4 | 55.6% | 75.0% | +19.4% | 0.8 | noise |
| Brandin Podziemski | 5 | 59.9% | 80.0% | +20.1% | 0.9 | noise |
| Jeremiah Fears | 5 | 57.7% | 80.0% | +22.3% | 1.0 | watch (running hot) |
| Jamal Murray | 4 | 78.4% | 100.0% | +21.6% | 1.1 | watch (running hot) |
| Stephon Castle | 4 | 70.9% | 100.0% | +29.1% | 1.3 | watch (running hot) |
| Jayson Tatum | 5 | 73.6% | 100.0% | +26.4% | 1.4 | watch (running hot) |
| Dillon Brooks | 8 | 68.3% | 100.0% | +31.7% | 2.0 | watch (running hot) |

## 10. Out-of-sample check (calibration)

Fit on the oldest 383 picks (2026-10-21 to 2026-11-27), tested on the newest 165 (2026-11-27 to 2026-12-25) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6847, with x0.85: 0.6850 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
