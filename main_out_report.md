# Main starter out: do the teammates' Overs hit?

_Built by `main_out.py`. Every board prop on a teammate of a main starter who was out, graded as an OVER at the board line, flat 1u at the book price. Information only, not picks. Props on one player are correlated, so the real sample is smaller than it looks._

## Backfill (past slates, boards as saved)

40 slates, 9043 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 1402-1465 | 48.9% | -234.9 | -8.5% |
| 15-30% up | 955-930 | 50.7% | -66.8 | -3.7% |
| 30%+ up | 632-677 | 48.3% | -102.8 | -8.1% |
| down | 1403-1578 | 47.1% | -317.4 | -11.0% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 884-986 | 47.3% | -139.5 | -7.7% |
| More | 703-621 | 53.1% | -30.1 | -2.4% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 782-789 | 49.8% | -89.4 | -5.9% |
| big mover | 805-818 | 49.6% | -80.2 | -5.2% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 337-369 | 47.7% | -65.3 | -10.0% |
| missed 1-3 | 367-344 | 51.6% | -3.2 | -0.5% |
| missed 4+ | 883-894 | 49.7% | -101.1 | -5.8% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 81-73 | 52.6% | -15.6 | -10.5% |
| AST | 103-79 | 56.6% | +0.5 | +0.3% |
| PA | 72-79 | 47.7% | -20.1 | -14.2% |
| PR | 82-78 | 51.2% | -4.3 | -2.8% |
| PRA | 70-77 | 47.6% | -11.0 | -8.2% |
| PTS | 115-80 | 59.0% | +20.2 | +10.8% |
| RA | 78-73 | 51.7% | -5.6 | -4.0% |
| REB | 102-82 | 55.4% | +5.7 | +3.2% |

## Live (from 12/16/26)

8 slates, 4328 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 643-642 | 50.0% | -49.6 | -4.0% |
| 15-30% up | 457-430 | 51.5% | -11.4 | -1.3% |
| 30%+ up | 364-407 | 47.2% | -47.1 | -6.4% |
| down | 665-720 | 48.0% | -73.3 | -5.6% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 495-585 | 45.8% | -52.9 | -5.2% |
| More | 326-252 | 56.4% | -5.6 | -1.0% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 475-499 | 48.8% | -27.0 | -2.9% |
| big mover | 346-338 | 50.6% | -31.6 | -4.8% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 192-216 | 47.1% | -42.2 | -10.9% |
| missed 1-3 | 295-257 | 53.4% | +22.3 | +4.2% |
| missed 4+ | 334-364 | 47.9% | -38.6 | -5.8% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 48-23 | 67.6% | +8.3 | +11.7% |
| AST | 39-28 | 58.2% | -0.3 | -0.4% |
| BLK | 19-14 | 57.6% | +0.5 | +1.6% |
| PA | 24-18 | 57.1% | +1.2 | +3.1% |
| PR | 30-21 | 58.8% | +3.3 | +6.8% |
| PRA | 30-25 | 54.5% | +2.8 | +5.5% |
| PTS | 31-20 | 60.8% | +6.8 | +13.3% |
| RA | 25-30 | 45.5% | -9.5 | -17.3% |
| REB | 26-27 | 49.1% | -8.6 | -16.6% |
| STL | 54-46 | 54.0% | -10.1 | -10.2% |

