# Model error report

_Updated 2026-12-29 01:30 CT. 571 graded picks with a model probability (2026-10-21 to 2026-12-28). Report only: nothing here changes the model._

**Overall:** model said 61.8%, picks hit 57.8% (330-241). z = -2.0 -> LIKELY REAL (model too high).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 109 | 52.2% | 55.0% | +2.8% | 0.6 | noise |
| 55-60% | 234 | 57.7% | 56.4% | -1.3% | -0.4 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| PA | 18 | 63.1% | 38.9% | -24.2% | -2.2 | LIKELY REAL (model too high) |
| AST | 132 | 62.2% | 53.8% | -8.4% | -2.0 | LIKELY REAL (model too high) |
| 3PM | 115 | 61.0% | 56.5% | -4.5% | -1.0 | noise |
| PRA | 22 | 64.5% | 59.1% | -5.4% | -0.6 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| REB | 100 | 61.0% | 59.0% | -2.0% | -0.4 | noise |
| PTS | 26 | 59.9% | 57.7% | -2.2% | -0.2 | noise |
| PR | 34 | 65.6% | 67.6% | +2.1% | 0.3 | noise |
| RA | 101 | 58.8% | 60.4% | +1.5% | 0.3 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 380 | 59.3% | 50.0% | -9.3% | -3.7 | LIKELY REAL (model too high) |
| More | 186 | 66.3% | 72.6% | +6.3% | 1.9 | watch (running hot) |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST Less | 98 | 60.5% | 45.9% | -14.6% | -3.0 | LIKELY REAL (model too high) |
| 3PM Less | 59 | 61.7% | 49.2% | -12.5% | -2.0 | watch (running cold) |
| PA Less | 11 | 55.8% | 27.3% | -28.6% | -1.9 | watch (running cold) |
| PRA Less | 11 | 55.4% | 36.4% | -19.0% | -1.3 | watch (running cold) |
| PTS Less | 15 | 55.5% | 40.0% | -15.5% | -1.2 | watch (running cold) |
| REB Less | 80 | 58.6% | 56.2% | -2.3% | -0.4 | noise |
| RA Less | 77 | 57.7% | 55.8% | -1.9% | -0.3 | noise |
| REB More | 19 | 70.1% | 68.4% | -1.7% | -0.2 | noise |
| PR Less | 16 | 54.7% | 56.2% | +1.5% | 0.1 | noise |
| PR More | 17 | 74.5% | 76.5% | +1.9% | 0.2 | noise |
| 3PM More | 56 | 60.3% | 64.3% | +4.0% | 0.6 | noise |
| PRA More | 11 | 73.7% | 81.8% | +8.1% | 0.7 | noise |
| AST More | 33 | 66.5% | 75.8% | +9.3% | 1.2 | watch (running hot) |
| PTS More | 11 | 65.9% | 81.8% | +16.0% | 1.2 | watch (running hot) |
| RA More | 22 | 60.2% | 72.7% | +12.5% | 1.2 | watch (running hot) |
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
| even | 33 | 50.4% | 60.6% | +10.2% | 1.2 | watch (running hot) |
| extra-goblin | 11 | 82.0% | 100.0% | +18.0% | 1.6 | watch (running hot) |
| four | 33 | 62.9% | 75.8% | +12.8% | 1.6 | watch (running hot) |
| star | 21 | 51.4% | 76.2% | +24.8% | 2.3 | LIKELY REAL (model too low) |

## 6. By line size

| line_size | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 7-15.5 | 145 | 59.0% | 52.4% | -6.6% | -1.7 | watch (running cold) |
| 3-6.5 | 170 | 61.4% | 56.5% | -4.9% | -1.3 | watch (running cold) |
| 0.5-2.5 | 204 | 63.9% | 60.8% | -3.2% | -1.0 | noise |
| 16+ | 52 | 62.4% | 65.4% | +3.0% | 0.5 | noise |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 105 | 1.67 | 2.17 | +0.50 | 53% | 3.1 | LIKELY REAL (projects too low) |
| AST | 108 | 3.85 | 4.97 | +1.12 | 58% | 4.0 | LIKELY REAL (projects too low) |
| PA | 18 | 14.92 | 17.17 | +2.25 | 56% | 1.1 | watch (projects too low) |
| PR | 32 | 18.06 | 18.88 | +0.82 | 53% | 0.6 | noise |
| PRA | 22 | 22.36 | 24.64 | +2.27 | 64% | 1.6 | watch (projects too low) |
| PTS | 31 | 11.64 | 12.48 | +0.85 | 58% | 0.9 | noise |
| RA | 106 | 8.17 | 9.12 | +0.95 | 60% | 3.1 | LIKELY REAL (projects too low) |
| REB | 88 | 5.33 | 5.73 | +0.40 | 52% | 1.4 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 378 priced picks: hit 51.1% vs average break-even 57.7% (average price -121).
- Model's own EV was **negative at the posted price on 249 of 378** (those went 133-116, -25.00u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 60-69, -16.42u.

## 9. Players picked 4+ times

_Small samples: treat as a heads-up, not a rule._

| player | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Jake LaRavia | 6 | 62.9% | 16.7% | -46.2% | -2.4 | LIKELY REAL (model too high) |
| Immanuel Quickley | 4 | 59.6% | 0.0% | -59.6% | -2.4 | LIKELY REAL (model too high) |
| Tari Eason | 10 | 62.1% | 30.0% | -32.1% | -2.1 | LIKELY REAL (model too high) |
| Caleb Martin | 5 | 63.2% | 20.0% | -43.2% | -2.0 | LIKELY REAL (model too high) |
| Franz Wagner | 7 | 64.4% | 28.6% | -35.8% | -2.0 | watch (running cold) |
| Saddiq Bey | 6 | 55.8% | 16.7% | -39.2% | -1.9 | watch (running cold) |
| Kyshawn George | 5 | 60.0% | 20.0% | -40.0% | -1.8 | watch (running cold) |
| Reed Sheppard | 4 | 63.8% | 25.0% | -38.8% | -1.6 | watch (running cold) |
| Evan Mobley | 5 | 68.4% | 40.0% | -28.4% | -1.4 | watch (running cold) |
| Tristan da Silva | 4 | 59.8% | 25.0% | -34.8% | -1.4 | watch (running cold) |
| Cedric Coward | 4 | 53.8% | 25.0% | -28.8% | -1.2 | watch (running cold) |
| Myles Turner | 6 | 68.3% | 50.0% | -18.3% | -1.0 | noise |
| Jaden McDaniels | 6 | 53.2% | 33.3% | -19.8% | -1.0 | noise |
| Kenrich Williams | 5 | 59.7% | 40.0% | -19.7% | -0.9 | noise |
| De'Andre Hunter | 7 | 58.7% | 42.9% | -15.8% | -0.9 | noise |
| Bam Adebayo | 4 | 68.6% | 50.0% | -18.6% | -0.9 | noise |
| Onyeka Okongwu | 5 | 60.0% | 40.0% | -20.0% | -0.9 | noise |
| Jordan Poole | 5 | 58.3% | 40.0% | -18.3% | -0.8 | noise |
| Nikola Jokic | 5 | 53.1% | 40.0% | -13.1% | -0.6 | noise |
| Jock Landale | 4 | 64.5% | 50.0% | -14.5% | -0.6 | noise |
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

Fit on the oldest 399 picks (2026-10-21 to 2026-11-29), tested on the newest 172 (2026-11-29 to 2026-12-28) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6882, with x0.85: 0.6882 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
