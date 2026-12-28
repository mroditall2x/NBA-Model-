# Model error report

_Updated 2026-12-28 01:30 CT. 567 graded picks with a model probability (2026-10-21 to 2026-12-27). Report only: nothing here changes the model._

**Overall:** model said 61.9%, picks hit 57.8% (328-239). z = -2.0 -> LIKELY REAL (model too high).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 105 | 52.2% | 55.2% | +3.0% | 0.6 | noise |
| 55-60% | 234 | 57.7% | 56.4% | -1.3% | -0.4 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST | 132 | 62.2% | 53.8% | -8.4% | -2.0 | LIKELY REAL (model too high) |
| PA | 17 | 63.9% | 41.2% | -22.7% | -2.0 | LIKELY REAL (model too high) |
| 3PM | 115 | 61.0% | 56.5% | -4.5% | -1.0 | noise |
| PRA | 22 | 64.5% | 59.1% | -5.4% | -0.6 | noise |
| REB | 99 | 61.1% | 58.6% | -2.5% | -0.5 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| PTS | 26 | 59.9% | 57.7% | -2.2% | -0.2 | noise |
| PR | 34 | 65.6% | 67.6% | +2.1% | 0.3 | noise |
| RA | 99 | 59.0% | 60.6% | +1.6% | 0.3 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 377 | 59.4% | 49.9% | -9.5% | -3.8 | LIKELY REAL (model too high) |
| More | 185 | 66.4% | 73.0% | +6.6% | 2.0 | watch (running hot) |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST Less | 98 | 60.5% | 45.9% | -14.6% | -3.0 | LIKELY REAL (model too high) |
| 3PM Less | 59 | 61.7% | 49.2% | -12.5% | -2.0 | watch (running cold) |
| PA Less | 10 | 56.3% | 30.0% | -26.3% | -1.7 | watch (running cold) |
| PRA Less | 11 | 55.4% | 36.4% | -19.0% | -1.3 | watch (running cold) |
| PTS Less | 15 | 55.5% | 40.0% | -15.5% | -1.2 | watch (running cold) |
| RA Less | 76 | 57.8% | 55.3% | -2.5% | -0.5 | noise |
| REB Less | 79 | 58.6% | 55.7% | -2.9% | -0.5 | noise |
| REB More | 19 | 70.1% | 68.4% | -1.7% | -0.2 | noise |
| PR Less | 16 | 54.7% | 56.2% | +1.5% | 0.1 | noise |
| PR More | 17 | 74.5% | 76.5% | +1.9% | 0.2 | noise |
| 3PM More | 56 | 60.3% | 64.3% | +4.0% | 0.6 | noise |
| PRA More | 11 | 73.7% | 81.8% | +8.1% | 0.7 | noise |
| AST More | 33 | 66.5% | 75.8% | +9.3% | 1.2 | watch (running hot) |
| PTS More | 11 | 65.9% | 81.8% | +16.0% | 1.2 | watch (running hot) |
| RA More | 21 | 60.7% | 76.2% | +15.5% | 1.5 | watch (running hot) |
| SB More | 8 | 79.0% | 100.0% | +21.0% | 1.5 | watch (running hot) |

## 5. By tier

| tier | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| standard | 335 | 59.0% | 49.9% | -9.2% | -3.4 | LIKELY REAL (model too high) |
| extra-line | 15 | 65.6% | 46.7% | -19.0% | -1.6 | watch (running cold) |
| value | 22 | 53.2% | 40.9% | -12.3% | -1.2 | watch (running cold) |
| 62-65 | 14 | 63.4% | 50.0% | -13.4% | -1.0 | watch (running cold) |
| 65-70 | 14 | 67.4% | 57.1% | -10.2% | -0.8 | noise |
| goblin | 43 | 85.1% | 83.7% | -1.4% | -0.3 | noise |
| 70+ | 11 | 73.7% | 81.8% | +8.1% | 0.6 | noise |
| card-standard | 8 | 62.4% | 75.0% | +12.6% | 0.7 | noise |
| even | 30 | 50.3% | 60.0% | +9.7% | 1.1 | watch (running hot) |
| extra-goblin | 11 | 82.0% | 100.0% | +18.0% | 1.6 | watch (running hot) |
| four | 33 | 62.9% | 75.8% | +12.8% | 1.6 | watch (running hot) |
| star | 20 | 51.5% | 80.0% | +28.5% | 2.6 | LIKELY REAL (model too low) |

## 6. By line size

| line_size | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 7-15.5 | 141 | 59.3% | 52.5% | -6.8% | -1.7 | watch (running cold) |
| 3-6.5 | 170 | 61.4% | 56.5% | -4.9% | -1.3 | watch (running cold) |
| 0.5-2.5 | 204 | 63.9% | 60.8% | -3.2% | -1.0 | noise |
| 16+ | 52 | 62.4% | 65.4% | +3.0% | 0.5 | noise |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 105 | 1.67 | 2.17 | +0.50 | 53% | 3.1 | LIKELY REAL (projects too low) |
| AST | 108 | 3.85 | 4.97 | +1.12 | 58% | 4.0 | LIKELY REAL (projects too low) |
| PA | 17 | 15.09 | 17.12 | +2.03 | 53% | 0.9 | noise |
| PR | 32 | 18.06 | 18.88 | +0.82 | 53% | 0.6 | noise |
| PRA | 22 | 22.36 | 24.64 | +2.27 | 64% | 1.6 | watch (projects too low) |
| PTS | 31 | 11.64 | 12.48 | +0.85 | 58% | 0.9 | noise |
| RA | 104 | 8.14 | 9.14 | +1.00 | 62% | 3.2 | LIKELY REAL (projects too low) |
| REB | 87 | 5.28 | 5.71 | +0.43 | 53% | 1.5 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 374 priced picks: hit 51.1% vs average break-even 57.7% (average price -123).
- Model's own EV was **negative at the posted price on 248 of 374** (those went 133-115, -24.00u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 58-68, -17.50u.

## 9. Players picked 4+ times

_Small samples: treat as a heads-up, not a rule._

| player | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Jake LaRavia | 6 | 62.9% | 16.7% | -46.2% | -2.4 | LIKELY REAL (model too high) |
| Immanuel Quickley | 4 | 59.6% | 0.0% | -59.6% | -2.4 | LIKELY REAL (model too high) |
| Tari Eason | 10 | 62.1% | 30.0% | -32.1% | -2.1 | LIKELY REAL (model too high) |
| Caleb Martin | 5 | 63.2% | 20.0% | -43.2% | -2.0 | LIKELY REAL (model too high) |
| Franz Wagner | 7 | 64.4% | 28.6% | -35.8% | -2.0 | watch (running cold) |
| Kyshawn George | 5 | 60.0% | 20.0% | -40.0% | -1.8 | watch (running cold) |
| Saddiq Bey | 5 | 56.8% | 20.0% | -36.8% | -1.7 | watch (running cold) |
| Reed Sheppard | 4 | 63.8% | 25.0% | -38.8% | -1.6 | watch (running cold) |
| Evan Mobley | 5 | 68.4% | 40.0% | -28.4% | -1.4 | watch (running cold) |
| Tristan da Silva | 4 | 59.8% | 25.0% | -34.8% | -1.4 | watch (running cold) |
| Cedric Coward | 4 | 53.8% | 25.0% | -28.8% | -1.2 | watch (running cold) |
| Nikola Jokic | 4 | 53.4% | 25.0% | -28.4% | -1.1 | watch (running cold) |
| Myles Turner | 6 | 68.3% | 50.0% | -18.3% | -1.0 | noise |
| Kenrich Williams | 5 | 59.7% | 40.0% | -19.7% | -0.9 | noise |
| De'Andre Hunter | 7 | 58.7% | 42.9% | -15.8% | -0.9 | noise |
| Bam Adebayo | 4 | 68.6% | 50.0% | -18.6% | -0.9 | noise |
| Onyeka Okongwu | 5 | 60.0% | 40.0% | -20.0% | -0.9 | noise |
| Jordan Poole | 5 | 58.3% | 40.0% | -18.3% | -0.8 | noise |
| Jock Landale | 4 | 64.5% | 50.0% | -14.5% | -0.6 | noise |
| Jaden McDaniels | 5 | 53.7% | 40.0% | -13.7% | -0.6 | noise |
| Ace Bailey | 9 | 65.0% | 55.6% | -9.4% | -0.6 | noise |
| Devin Booker | 10 | 67.1% | 60.0% | -7.1% | -0.5 | noise |
| Naji Marshall | 6 | 59.1% | 50.0% | -9.1% | -0.5 | noise |
| Pascal Siakam | 6 | 60.1% | 50.0% | -10.1% | -0.5 | noise |
| Tre Johnson | 4 | 59.2% | 50.0% | -9.2% | -0.4 | noise |
| Trae Young | 6 | 57.9% | 50.0% | -7.9% | -0.4 | noise |
| Derik Queen | 6 | 58.4% | 50.0% | -8.4% | -0.4 | noise |
| Cam Spencer | 5 | 49.6% | 40.0% | -9.6% | -0.4 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Karl-Anthony Towns | 8 | 67.3% | 62.5% | -4.8% | -0.3 | noise |
| P.J. Washington | 7 | 62.9% | 57.1% | -5.8% | -0.3 | noise |
| Sidy Cissoko | 4 | 55.8% | 50.0% | -5.8% | -0.2 | noise |
| Zach LaVine | 5 | 59.9% | 60.0% | +0.1% | 0.0 | noise |
| Isaiah Jackson | 8 | 62.1% | 62.5% | +0.4% | 0.0 | noise |
| Brandon Miller | 4 | 69.6% | 75.0% | +5.4% | 0.2 | noise |
| Kyle Kuzma | 9 | 63.8% | 66.7% | +2.9% | 0.2 | noise |
| Obi Toppin | 6 | 58.3% | 66.7% | +8.4% | 0.4 | noise |
| Dyson Daniels | 5 | 72.4% | 80.0% | +7.6% | 0.4 | noise |
| Cooper Flagg | 6 | 55.2% | 66.7% | +11.5% | 0.6 | noise |
| Ryan Kalkbrenner | 4 | 60.1% | 75.0% | +14.9% | 0.6 | noise |
| Jalen Brunson | 5 | 69.2% | 80.0% | +10.8% | 0.6 | noise |
| Andrew Nembhard | 10 | 59.3% | 70.0% | +10.7% | 0.7 | noise |
| Keyonte George | 4 | 58.4% | 75.0% | +16.6% | 0.7 | noise |
| Day'Ron Sharpe | 4 | 56.4% | 75.0% | +18.6% | 0.8 | noise |
| Kelly Oubre Jr. | 4 | 55.6% | 75.0% | +19.4% | 0.8 | noise |
| Brandin Podziemski | 5 | 59.9% | 80.0% | +20.1% | 0.9 | noise |
| Jeremiah Fears | 5 | 57.7% | 80.0% | +22.3% | 1.0 | watch (running hot) |
| Jamal Murray | 4 | 78.4% | 100.0% | +21.6% | 1.1 | watch (running hot) |
| Stephon Castle | 4 | 70.9% | 100.0% | +29.1% | 1.3 | watch (running hot) |
| Jayson Tatum | 5 | 73.6% | 100.0% | +26.4% | 1.4 | watch (running hot) |
| Julius Randle | 4 | 57.4% | 100.0% | +42.6% | 1.7 | watch (running hot) |
| Dillon Brooks | 8 | 68.3% | 100.0% | +31.7% | 2.0 | watch (running hot) |

## 10. Out-of-sample check (calibration)

Fit on the oldest 396 picks (2026-10-21 to 2026-11-29), tested on the newest 171 (2026-11-29 to 2026-12-27) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6877, with x0.85: 0.6877 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
