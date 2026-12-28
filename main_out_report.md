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

11 slates, 5738 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 849-866 | 49.5% | -83.7 | -5.1% |
| 15-30% up | 584-564 | 50.9% | -32.9 | -3.0% |
| 30%+ up | 458-545 | 45.7% | -83.4 | -8.7% |
| down | 888-984 | 47.4% | -140.2 | -7.9% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 627-757 | 45.3% | -81.9 | -6.3% |
| More | 415-352 | 54.1% | -34.4 | -4.6% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 582-626 | 48.2% | -46.3 | -4.0% |
| big mover | 460-483 | 48.8% | -70.0 | -7.8% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 228-249 | 47.8% | -42.1 | -9.3% |
| missed 1-3 | 349-297 | 54.0% | +42.9 | +6.9% |
| missed 4+ | 465-563 | 45.2% | -117.1 | -11.9% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 57-31 | 64.8% | +7.6 | +8.7% |
| AST | 52-32 | 61.9% | +4.6 | +5.5% |
| BLK | 25-19 | 56.8% | +0.3 | +0.9% |
| PA | 28-30 | 48.3% | -8.0 | -14.6% |
| PR | 36-30 | 54.5% | -0.6 | -1.0% |
| PRA | 35-35 | 50.0% | -1.7 | -2.5% |
| PTS | 39-32 | 54.9% | +1.5 | +2.1% |
| RA | 35-40 | 46.7% | -10.7 | -14.4% |
| REB | 35-35 | 50.0% | -9.4 | -13.6% |
| STL | 73-68 | 51.8% | -18.1 | -13.0% |

