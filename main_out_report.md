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

3 slates, 1221 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 183-174 | 51.3% | -2.0 | -0.6% |
| 15-30% up | 133-102 | 56.6% | +28.2 | +12.2% |
| 30%+ up | 106-109 | 49.3% | -13.4 | -6.5% |
| down | 191-223 | 46.1% | -33.0 | -8.3% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 125-140 | 47.2% | -4.9 | -1.9% |
| More | 114-71 | 61.6% | +19.7 | +10.7% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 156-132 | 54.2% | +16.1 | +5.7% |
| big mover | 83-79 | 51.2% | -1.3 | -0.8% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 78-64 | 54.9% | +5.1 | +3.7% |
| missed 1-3 | 54-39 | 58.1% | +10.7 | +11.7% |
| missed 4+ | 107-108 | 49.8% | -1.0 | -0.5% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 12-4 | 75.0% | +3.4 | +21.0% |
| AST | 14-8 | 63.6% | +1.9 | +8.4% |
| BLK | 6-4 | 60.0% | +0.3 | +2.8% |
| PA | 10-7 | 58.8% | +2.0 | +11.6% |
| PR | 12-5 | 70.6% | +5.4 | +31.7% |
| PRA | 18-7 | 72.0% | +10.0 | +41.8% |
| PTS | 12-7 | 63.2% | +3.4 | +17.8% |
| RA | 10-6 | 62.5% | +2.3 | +14.5% |
| REB | 6-8 | 42.9% | -3.6 | -25.9% |
| STL | 14-15 | 48.3% | -5.3 | -18.3% |

