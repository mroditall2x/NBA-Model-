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

4 slates, 1591 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 239-234 | 50.5% | -10.6 | -2.3% |
| 15-30% up | 186-139 | 57.2% | +34.9 | +11.0% |
| 30%+ up | 132-152 | 46.5% | -25.9 | -9.4% |
| down | 236-273 | 46.4% | -34.7 | -7.1% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 180-205 | 46.8% | -13.4 | -3.6% |
| More | 138-86 | 61.6% | +22.3 | +10.1% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 209-183 | 53.3% | +14.7 | +3.9% |
| big mover | 109-108 | 50.2% | -5.8 | -2.8% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 96-80 | 54.5% | +7.5 | +4.4% |
| missed 1-3 | 84-71 | 54.2% | +3.2 | +2.1% |
| missed 4+ | 138-140 | 49.6% | -1.8 | -0.7% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 17-4 | 81.0% | +6.7 | +31.9% |
| AST | 15-10 | 60.0% | +0.6 | +2.5% |
| BLK | 7-4 | 63.6% | +0.8 | +6.9% |
| PA | 11-7 | 61.1% | +2.8 | +15.7% |
| PR | 14-6 | 70.0% | +5.2 | +27.5% |
| PRA | 18-8 | 69.2% | +10.0 | +41.8% |
| PTS | 13-7 | 65.0% | +4.2 | +20.9% |
| RA | 12-12 | 50.0% | -1.9 | -7.9% |
| REB | 11-8 | 57.9% | +0.2 | +1.0% |
| STL | 20-20 | 50.0% | -6.3 | -15.9% |

