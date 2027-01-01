# Model error report

_Updated 2027-01-01 01:30 CT. 595 graded picks with a model probability (2026-10-21 to 2026-12-31). Report only: nothing here changes the model._

**Overall:** model said 61.4%, picks hit 57.6% (343-252). z = -1.9 -> watch (running cold).

_How to read: `gap` = actual minus what the model said. `z` says whether the gap is bigger than luck would explain for that many picks. Only LIKELY REAL rows are worth acting on, and only after the out-of-sample check._

## 1. Calibration (is a 65% pick really 65%?)

| model p | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| <55% | 130 | 52.0% | 55.4% | +3.4% | 0.8 | noise |
| 55-60% | 237 | 57.7% | 56.1% | -1.6% | -0.5 | noise |
| 60-65% | 105 | 62.4% | 45.7% | -16.7% | -3.5 | LIKELY REAL (model too high) |
| 65-70% | 40 | 67.0% | 50.0% | -17.0% | -2.3 | LIKELY REAL (model too high) |
| 70-80% | 16 | 73.1% | 62.5% | -10.6% | -1.0 | noise |
| 80%+ | 67 | 84.9% | 89.6% | +4.6% | 1.1 | watch (running hot) |

## 2. By stat

| stat | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| PA | 19 | 62.7% | 42.1% | -20.6% | -1.9 | watch (running cold) |
| AST | 137 | 61.8% | 54.7% | -7.0% | -1.7 | watch (running cold) |
| 3PM | 117 | 60.9% | 56.4% | -4.5% | -1.0 | watch (running cold) |
| REB | 105 | 60.5% | 57.1% | -3.3% | -0.7 | noise |
| PRA | 24 | 63.7% | 58.3% | -5.3% | -0.6 | noise |
| SB | 13 | 75.0% | 69.2% | -5.8% | -0.5 | noise |
| RA | 105 | 58.6% | 59.0% | +0.5% | 0.1 | noise |
| PR | 35 | 65.2% | 65.7% | +0.5% | 0.1 | noise |
| PTS | 30 | 58.7% | 63.3% | +4.6% | 0.5 | noise |

## 3. Over vs Under

| side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Less | 388 | 59.2% | 50.0% | -9.2% | -3.7 | LIKELY REAL (model too high) |
| More | 202 | 65.1% | 71.3% | +6.2% | 1.9 | watch (running hot) |

## 4. Stat + side

| stat_side | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| AST Less | 100 | 60.3% | 46.0% | -14.3% | -2.9 | LIKELY REAL (model too high) |
| 3PM Less | 59 | 61.7% | 49.2% | -12.5% | -2.0 | watch (running cold) |
| PA Less | 12 | 55.7% | 33.3% | -22.4% | -1.6 | watch (running cold) |
| PRA Less | 13 | 55.2% | 38.5% | -16.8% | -1.2 | watch (running cold) |
| PTS Less | 15 | 55.5% | 40.0% | -15.5% | -1.2 | watch (running cold) |
| REB More | 23 | 66.5% | 60.9% | -5.6% | -0.6 | noise |
| REB Less | 81 | 58.5% | 55.6% | -2.9% | -0.5 | noise |
| RA Less | 78 | 57.6% | 56.4% | -1.2% | -0.2 | noise |
| PR Less | 17 | 54.5% | 52.9% | -1.6% | -0.1 | noise |
| PR More | 17 | 74.5% | 76.5% | +1.9% | 0.2 | noise |
| RA More | 25 | 59.2% | 64.0% | +4.8% | 0.5 | noise |
| 3PM More | 58 | 60.1% | 63.8% | +3.7% | 0.6 | noise |
| PRA More | 11 | 73.7% | 81.8% | +8.1% | 0.7 | noise |
| SB More | 8 | 79.0% | 100.0% | +21.0% | 1.5 | watch (running hot) |
| AST More | 36 | 65.2% | 77.8% | +12.6% | 1.7 | watch (running hot) |
| PTS More | 15 | 62.0% | 86.7% | +24.7% | 2.1 | LIKELY REAL (model too low) |

## 5. By tier

| tier | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| standard | 336 | 59.0% | 49.7% | -9.3% | -3.5 | LIKELY REAL (model too high) |
| extra-line | 15 | 65.6% | 46.7% | -19.0% | -1.6 | watch (running cold) |
| value | 28 | 53.5% | 42.9% | -10.6% | -1.1 | watch (running cold) |
| 62-65 | 14 | 63.4% | 50.0% | -13.4% | -1.0 | watch (running cold) |
| 65-70 | 14 | 67.4% | 57.1% | -10.2% | -0.8 | noise |
| goblin | 43 | 85.1% | 83.7% | -1.4% | -0.3 | noise |
| even | 40 | 50.2% | 52.5% | +2.3% | 0.3 | noise |
| 70+ | 11 | 73.7% | 81.8% | +8.1% | 0.6 | noise |
| card-standard | 8 | 62.4% | 75.0% | +12.6% | 0.7 | noise |
| extra-goblin | 11 | 82.0% | 100.0% | +18.0% | 1.6 | watch (running hot) |
| four | 33 | 62.9% | 75.8% | +12.8% | 1.6 | watch (running hot) |
| star | 31 | 51.4% | 80.6% | +29.3% | 3.3 | LIKELY REAL (model too low) |

## 6. By line size

| line_size | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| 3-6.5 | 177 | 61.0% | 55.4% | -5.6% | -1.6 | watch (running cold) |
| 7-15.5 | 153 | 58.6% | 52.9% | -5.7% | -1.5 | watch (running cold) |
| 0.5-2.5 | 210 | 63.6% | 61.0% | -2.7% | -0.8 | noise |
| 16+ | 55 | 62.0% | 65.5% | +3.5% | 0.6 | noise |

## 7. Projection bias (projected mean vs what happened)

_Positive miss = players beat the projection (model too low). Only players the model picked, so this leans toward whatever side the card favours._

| stat | n | avg_projection | avg_actual | miss | beat_projection | z | read |
|---|---|---|---|---|---|---|---|
| 3PM | 107 | 1.67 | 2.19 | +0.52 | 53% | 3.2 | LIKELY REAL (projects too low) |
| AST | 113 | 3.79 | 4.91 | +1.12 | 59% | 4.2 | LIKELY REAL (projects too low) |
| PA | 19 | 15.77 | 17.42 | +1.65 | 53% | 0.8 | noise |
| PR | 33 | 17.83 | 18.73 | +0.90 | 55% | 0.7 | noise |
| PRA | 24 | 22.53 | 25.08 | +2.55 | 62% | 1.8 | watch (projects too low) |
| PTS | 35 | 11.84 | 13.06 | +1.22 | 63% | 1.4 | watch (projects too low) |
| RA | 110 | 8.18 | 9.01 | +0.83 | 58% | 2.7 | LIKELY REAL (projects too low) |
| REB | 92 | 5.39 | 5.74 | +0.35 | 51% | 1.2 | watch (projects too low) |
| STL | 8 | 0.65 | 0.88 | +0.23 | 62% | 0.8 | noise |

## 8. Price check (card picks with a real book price)

- 402 priced picks: hit 51.2% vs average break-even 57.3% (average price -117).
- Model's own EV was **negative at the posted price on 260 of 402** (those went 142-118, -19.70u). The card ranks by chance, not price, so heavy-juice Unders (e.g. 3PM Unders at -180 to -240) make the card even when the price eats the edge.
- Picks the model rated +EV at the price went 64-78, -21.56u.

## 9. Players picked 4+ times

_Small samples: treat as a heads-up, not a rule._

| player | n | model_says | actual | gap | z | read |
|---|---|---|---|---|---|---|
| Immanuel Quickley | 4 | 59.6% | 0.0% | -59.6% | -2.4 | LIKELY REAL (model too high) |
| Jake LaRavia | 6 | 62.9% | 16.7% | -46.2% | -2.4 | LIKELY REAL (model too high) |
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
| Kenrich Williams | 5 | 59.7% | 40.0% | -19.7% | -0.9 | noise |
| Onyeka Okongwu | 5 | 60.0% | 40.0% | -20.0% | -0.9 | noise |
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
| P.J. Washington | 7 | 62.9% | 57.1% | -5.8% | -0.3 | noise |
| Kevin Durant | 4 | 57.7% | 50.0% | -7.7% | -0.3 | noise |
| Sidy Cissoko | 4 | 55.8% | 50.0% | -5.8% | -0.2 | noise |
| Nikola Jokic | 6 | 53.3% | 50.0% | -3.3% | -0.2 | noise |
| Zach LaVine | 5 | 59.9% | 60.0% | +0.1% | 0.0 | noise |
| Isaiah Jackson | 8 | 62.1% | 62.5% | +0.4% | 0.0 | noise |
| Ryan Kalkbrenner | 5 | 58.9% | 60.0% | +1.1% | 0.1 | noise |
| Kyle Kuzma | 9 | 63.8% | 66.7% | +2.9% | 0.2 | noise |
| Brandon Miller | 4 | 69.6% | 75.0% | +5.4% | 0.2 | noise |
| Dyson Daniels | 5 | 72.4% | 80.0% | +7.6% | 0.4 | noise |
| Obi Toppin | 6 | 58.3% | 66.7% | +8.4% | 0.4 | noise |
| Alex Sarr | 4 | 63.7% | 75.0% | +11.3% | 0.5 | noise |
| Christian Braun | 4 | 63.8% | 75.0% | +11.2% | 0.5 | noise |
| Jalen Brunson | 5 | 69.2% | 80.0% | +10.8% | 0.6 | noise |
| Andrew Nembhard | 10 | 59.3% | 70.0% | +10.7% | 0.7 | noise |
| Keyonte George | 4 | 58.4% | 75.0% | +16.6% | 0.7 | noise |
| Kelly Oubre Jr. | 4 | 55.6% | 75.0% | +19.4% | 0.8 | noise |
| Quentin Grimes | 4 | 56.3% | 75.0% | +18.7% | 0.8 | noise |
| Day'Ron Sharpe | 4 | 56.4% | 75.0% | +18.6% | 0.8 | noise |
| Brandin Podziemski | 5 | 59.9% | 80.0% | +20.1% | 0.9 | noise |
| Cooper Flagg | 7 | 54.6% | 71.4% | +16.8% | 0.9 | noise |
| Jeremiah Fears | 5 | 57.7% | 80.0% | +22.3% | 1.0 | watch (running hot) |
| Jamal Murray | 4 | 78.4% | 100.0% | +21.6% | 1.1 | watch (running hot) |
| Stephon Castle | 4 | 70.9% | 100.0% | +29.1% | 1.3 | watch (running hot) |
| Jayson Tatum | 5 | 73.6% | 100.0% | +26.4% | 1.4 | watch (running hot) |
| Julius Randle | 5 | 56.6% | 100.0% | +43.4% | 2.0 | watch (running hot) |
| Dillon Brooks | 8 | 68.3% | 100.0% | +31.7% | 2.0 | watch (running hot) |

## 10. Out-of-sample check (calibration)

Fit on the oldest 416 picks (2026-10-21 to 2026-12-01), tested on the newest 179 (2026-12-01 to 2026-12-31) that the fit never saw.

- Best extra shrink on the old picks: x0.85 (1.0 = keep the current probabilities).
- Log loss on the new picks: current 0.6929, with x0.85: 0.6923 (lower is better).
- **Does not pass: keep the current calibration.**

## Rules

- This report never changes the model. A change needs (1) a LIKELY REAL pattern, (2) a fix that holds up out-of-sample on picks it was not fit on, and (3) Deon's approval.
- Re-check after ~50 more graded picks; patterns under ~30 picks are usually noise.
