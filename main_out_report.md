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

2 slates, 484 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 76-59 | 56.3% | +11.6 | +8.8% |
| 15-30% up | 49-42 | 53.8% | +3.5 | +3.9% |
| 30%+ up | 50-47 | 51.5% | -1.3 | -1.4% |
| down | 73-88 | 45.3% | -20.0 | -12.9% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 55-60 | 47.8% | -4.2 | -3.7% |
| More | 44-29 | 60.3% | +6.4 | +8.8% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 66-61 | 52.0% | +1.2 | +1.0% |
| big mover | 33-28 | 54.1% | +1.0 | +1.6% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 15-18 | 45.5% | -3.4 | -10.6% |
| missed 1-3 | 38-33 | 53.5% | +2.8 | +4.0% |
| missed 4+ | 46-38 | 54.8% | +2.8 | +3.4% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 3-2 | 60.0% | -0.2 | -4.5% |
| AST | 8-3 | 72.7% | +3.0 | +27.4% |
| BLK | 1-0 | 100.0% | +0.8 | +78.7% |
| PA | 4-1 | 80.0% | +2.7 | +54.9% |
| PR | 5-2 | 71.4% | +2.3 | +32.7% |
| PRA | 8-2 | 80.0% | +4.9 | +48.8% |
| PTS | 6-3 | 66.7% | +2.1 | +22.8% |
| RA | 3-5 | 37.5% | -2.6 | -32.4% |
| REB | 2-4 | 33.3% | -2.5 | -42.4% |
| STL | 4-7 | 36.4% | -4.0 | -36.5% |

