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

12 slates, 6248 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 921-937 | 49.6% | -90.3 | -5.1% |
| 15-30% up | 647-629 | 50.7% | -46.7 | -3.8% |
| 30%+ up | 510-594 | 46.2% | -78.2 | -7.4% |
| down | 956-1054 | 47.6% | -136.3 | -7.2% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 679-816 | 45.4% | -87.9 | -6.2% |
| More | 478-407 | 54.0% | -37.0 | -4.3% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 647-687 | 48.5% | -46.1 | -3.6% |
| big mover | 510-536 | 48.8% | -78.7 | -7.9% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 274-283 | 49.2% | -34.7 | -6.6% |
| missed 1-3 | 370-314 | 54.1% | +45.2 | +6.9% |
| missed 4+ | 513-626 | 45.0% | -135.3 | -12.4% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 64-34 | 65.3% | +9.6 | +9.9% |
| AST | 60-36 | 62.5% | +6.7 | +7.0% |
| BLK | 27-22 | 55.1% | +0.0 | +0.0% |
| PA | 34-35 | 49.3% | -7.1 | -10.9% |
| PR | 45-34 | 57.0% | +3.6 | +4.6% |
| PRA | 42-41 | 50.6% | -2.2 | -2.8% |
| PTS | 44-35 | 55.7% | +3.0 | +3.9% |
| RA | 40-48 | 45.5% | -14.4 | -16.6% |
| REB | 40-44 | 47.6% | -14.3 | -17.3% |
| STL | 82-78 | 51.2% | -21.8 | -13.8% |

