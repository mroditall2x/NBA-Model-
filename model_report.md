# Model error report

_Updated 2027-01-02 01:30 CT. 605 graded picks with a model probability (2026-10-21 to 2027-01-01). Report only: nothing here changes the model._

**Overall:** model said 61.2%, picks hit 57.4% (347-258). z = -2.0 -> watch (running cold).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 140 | 52.0% | 54.3% | +2.3% | 0.6 | noise |
| 55-60% | 237 | 57.7% | 56.1% | -1.6% | -0.5 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST | 139 | 61.6% | 54.0% | -7.7% | -1.9 | watch (running cold) |
| PA | 19 | 62.7% | 42.1% | -20.6% | -1.9 | watch (running cold) |
| 3PM | 118 | 60.8% | 55.9% | -4.9% | -1.1 | watch (running cold) |
| REB | 106 | 60.4% | 56.6% | -3.8% | -0.8 | noise |
| PRA | 26 | 62.9% | 57.7% | -5.2% | -0.6 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| RA | 107 | 58.4% | 58.9% | +0.5% | 0.1 | noise |
| PR | 37 | 64.4% | 67.6% | +3.2% | 0.4 | noise |
| PTS | 30 | 58.7% | 63.3% | +4.6% | 0.5 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 393 | 59.1% | 49.6% | -9.4% | -3.8 | LIKELY REAL (model too high) |
| More | 207 | 64.7% | 71.0% | +6.3% | 2.0 | watch (running hot) |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST Less | 101 | 60.3% | 45.5% | -14.7% | -3.0 | LIKELY REAL (model too high) |
| 3PM Less | 60 | 61.5% | 48.3% | -13.2% | -2.1 | LIKELY REAL (model too high) |
| PA Less | 12 | 55.7% | 33.3% | -22.4% | -1.6 | watch (running cold) |
| PRA Less | 15 | 54.9% | 40.0% | -14.9% | -1.2 | watch (running cold) |
| PTS Less | 15 | 55.5% | 40.0% | -15.5% | -1.2 | watch (running cold) |
| REB More | 24 | 65.8% | 58.3% | -7.5% | -0.8 | noise |
| REB Less | 81 | 58.5% | 55.6% | -2.9% | -0.5 | noise |
| RA Less | 79 | 57.5% | 55.7% | -1.8% | -0.3 | noise |
| PR Less | 17 | 54.5% | 52.9% | -1.6% | -0.1 | noise |
| 3PM More | 58 | 60.1% | 63.8% | +3.7% | 0.6 | noise |
| RA More | 26 | 58.8% | 65.4% | +6.5% | 0.7 | noise |
| PR More | 19 | 72.0% | 78.9% | +6.9% | 0.7 | noise |
| PRA More | 11 | 73.7% | 81.8% | +8.1% | 0.7 | noise |
| AST More | 37 | 64.7% | 75.7% | +10.9% | 1.5 | watch (running hot) |
| SB More | 8 | 79.0% | 100.0% | +21.0% | 1.5 | watch (running hot) |
| PTS More | 15 | 62.0% | 86.7% | +24.7% | 2.1 | LIKELY REAL (model too low) |

## 5. By tier

| tier | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| standard | 336 | 59.0% | 49.7% | -9.3% | -3.5 | LIKELY REAL (model too high) |
| extra-line | 15 | 65.6% | 46.7% | -19.0% | -1.6 | watch (running cold) |
| value | 29 | 53.5% | 41.4% | -12.1% | -1.3 | watch (running cold) |
| 62-65 | 14 | 63.4% | 50.0% | -13.4% | -1.0 | watch (running cold) |
| 65-70 | 14 | 67.4% | 57.1% | -10.2% | -0.8 | noise |
| goblin | 43 | 85.1% | 83.7% | -1.4% | -0.3 | noise |
| even | 45 | 50.2% | 48.9% | -1.4% | -0.2 | noise |
| 70+ | 11 | 73.7% | 81.8% | +8.1% | 0.6 | noise |
| card-standard | 8 | 62.4% | 75.0% | +12.6% | 0.7 | noise |
| extra-goblin | 11 | 82.0% | 100.0% | +18.0% | 1.6 | watch (running hot) |
| four | 33 | 62.9% | 75.8% | +12.8% | 1.6 | watch (running hot) |
| star | 35 | 51.3% | 80.0% | +28.7% | 3.4 | LIKELY REAL (model too low) |

## 6. By line size

| line_size | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 3-6.5 | 179 | 60.9% | 54.7% | -6.1% | -1.7 | watch (running cold) |
| 7-15.5 | 157 | 58.4% | 52.9% | -5.6% | -1.4 | watch (running cold) |
| 0.5-2.5 | 212 | 63.5% | 60.4% | -3.1% | -1.0 | noise |
| 16+ | 57 | 61.6% | 66.7% | +5.1% | 0.8 | noise |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 108 | 1.66 | 2.2 | +0.54 | 54% | 3.4 | LIKELY REAL (projects too low) |
| AST | 115 | 3.79 | 4.88 | +1.08 | 59% | 4.1 | LIKELY REAL (projects too low) |
| PA | 19 | 15.77 | 17.42 | +1.65 | 53% | 0.8 | noise |
| PR | 35 | 18.26 | 19.4 | +1.14 | 57% | 0.9 | noise |
| PRA | 26 | 21.71 | 23.88 | +2.17 | 62% | 1.6 | watch (projects too low) |
| PTS | 35 | 11.84 | 13.06 | +1.22 | 63% | 1.4 | watch (projects too low) |
| RA | 112 | 8.21 | 9.11 | +0.89 | 59% | 2.9 | LIKELY REAL (projects too low) |
| REB | 93 | 5.36 | 5.7 | +0.34 | 51% | 1.2 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 412 priced picks: hit 51.0% vs average break-even 57.2% (average price -114).
- Model's own EV was **negative at the posted price on 265 of 412** (those went 145-120, -19.14u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 65-82, -24.56u.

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
| Jaden McDaniels | 7 | 52.5% | 28.6% | -24.0% | -1.3 | watch (running cold) |
| Egor Demin | 4 | 55.2% | 25.0% | -30.2% | -1.2 | watch (running cold) |
| Cedric Coward | 4 | 53.8% | 25.0% | -28.8% | -1.2 | watch (running cold) |
| Myles Turner | 6 | 68.3% | 50.0% | -18.3% | -1.0 | noise |
| De'Andre Hunter | 7 | 58.7% | 42.9% | -15.8% | -0.9 | noise |
| Bam Adebayo | 4 | 68.6% | 50.0% | -18.6% | -0.9 | noise |
| Onyeka Okongwu | 5 | 60.0% | 40.0% | -20.0% | -0.9 | noise |
| Kenrich Williams | 5 | 59.7% | 40.0% | -19.7% | -0.9 | noise |
| Derik Queen | 7 | 58.0% | 42.9% | -15.1% | -0.8 | noise |
| Jordan Poole | 5 | 58.3% | 40.0% | -18.3% | -0.8 | noise |
| Jock Landale | 4 | 64.5% | 50.0% | -14.5% | -0.6 | noise |
| Ace Bailey | 9 | 65.0% | 55.6% | -9.4% | -0.6 | noise |
| Pascal Siakam | 6 | 60.1% | 50.0% | -10.1% | -0.5 | noise |
| Naji Marshall | 6 | 59.1% | 50.0% | -9.1% | -0.5 | noise |
| Devin Booker | 10 | 67.1% | 60.0% | -7.1% | -0.5 | noise |
| Trae Young | 6 | 57.9% | 50.0% | -7.9% | -0.4 | noise |
| Tre Johnson | 4 | 59.2% | 50.0% | -9.2% | -0.4 | noise |
| Cam Spencer | 5 | 49.6% | 40.0% | -9.6% | -0.4 | noise |
| Karl-Anthony Towns | 8 | 67.3% | 62.5% | -4.8% | -0.3 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| P.J. Washington | 7 | 62.9% | 57.1% | -5.8% | -0.3 | noise |
| Joel Embiid | 4 | 56.0% | 50.0% | -6.0% | -0.2 | noise |
| Sidy Cissoko | 4 | 55.8% | 50.0% | -5.8% | -0.2 | noise |
| Nikola Jokic | 6 | 53.3% | 50.0% | -3.3% | -0.2 | noise |
| Isaiah Jackson | 8 | 62.1% | 62.5% | +0.4% | 0.0 | noise |
| Zach LaVine | 5 | 59.9% | 60.0% | +0.1% | 0.0 | noise |
| Ryan Kalkbrenner | 5 | 58.9% | 60.0% | +1.1% | 0.1 | noise |
| Brandon Miller | 4 | 69.6% | 75.0% | +5.4% | 0.2 | noise |
| Kyle Kuzma | 9 | 63.8% | 66.7% | +2.9% | 0.2 | noise |
| Obi Toppin | 6 | 58.3% | 66.7% | +8.4% | 0.4 | noise |
| Dyson Daniels | 5 | 72.4% | 80.0% | +7.6% | 0.4 | noise |
| Christian Braun | 4 | 63.8% | 75.0% | +11.2% | 0.5 | noise |
| Alex Sarr | 4 | 63.7% | 75.0% | +11.3% | 0.5 | noise |
| Jalen Brunson | 5 | 69.2% | 80.0% | +10.8% | 0.6 | noise |
| Andrew Nembhard | 10 | 59.3% | 70.0% | +10.7% | 0.7 | noise |
| Keyonte George | 4 | 58.4% | 75.0% | +16.6% | 0.7 | noise |
| Kelly Oubre Jr. | 4 | 55.6% | 75.0% | +19.4% | 0.8 | noise |
| Day'Ron Sharpe | 4 | 56.4% | 75.0% | +18.6% | 0.8 | noise |
| Quentin Grimes | 4 | 56.3% | 75.0% | +18.7% | 0.8 | noise |
| Cooper Flagg | 7 | 54.6% | 71.4% | +16.8% | 0.9 | noise |
| Collin Murray-Boyles | 4 | 53.3% | 75.0% | +21.7% | 0.9 | noise |
| Brandin Podziemski | 5 | 59.9% | 80.0% | +20.1% | 0.9 | noise |
| Jeremiah Fears | 5 | 57.7% | 80.0% | +22.3% | 1.0 | watch (running hot) |
| Jamal Murray | 4 | 78.4% | 100.0% | +21.6% | 1.1 | watch (running hot) |
| Stephon Castle | 4 | 70.9% | 100.0% | +29.1% | 1.3 | watch (running hot) |
| Jayson Tatum | 5 | 73.6% | 100.0% | +26.4% | 1.4 | watch (running hot) |
| Dillon Brooks | 8 | 68.3% | 100.0% | +31.7% | 2.0 | watch (running hot) |
| Julius Randle | 5 | 56.6% | 100.0% | +43.4% | 2.0 | watch (running hot) |
| Kel'el Ware | 4 | 50.9% | 100.0% | +49.1% | 2.0 | watch (running hot) |

## 10. Out-of-sample check (calibration)

Fit on the oldest 423 picks (2026-10-21 to 2026-12-02), tested on the newest 182 (2026-12-02 to 2027-01-01) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6970, with x0.85: 0.6958 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
