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

7 slates, 3181 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 486-468 | 50.9% | -23.1 | -2.5% |
| 15-30% up | 346-305 | 53.1% | +15.6 | +2.5% |
| 30%+ up | 265-300 | 46.9% | -44.6 | -8.2% |
| down | 487-524 | 48.2% | -49.7 | -5.1% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 364-430 | 45.8% | -44.6 | -5.9% |
| More | 247-175 | 58.5% | +15.6 | +3.7% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 351-372 | 48.5% | -33.0 | -4.7% |
| big mover | 260-233 | 52.7% | +4.0 | +0.8% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 140-155 | 47.5% | -26.6 | -9.4% |
| missed 1-3 | 237-190 | 55.5% | +27.5 | +6.6% |
| missed 4+ | 234-260 | 47.4% | -30.0 | -6.3% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 35-16 | 68.6% | +7.6 | +15.0% |
| AST | 32-21 | 60.4% | +1.3 | +2.5% |
| BLK | 16-6 | 72.7% | +6.4 | +29.0% |
| PA | 18-14 | 56.2% | +0.9 | +3.0% |
| PR | 24-12 | 66.7% | +7.9 | +22.6% |
| PRA | 25-17 | 59.5% | +7.2 | +18.0% |
| PTS | 22-15 | 59.5% | +4.2 | +11.3% |
| RA | 20-20 | 50.0% | -3.3 | -8.3% |
| REB | 20-18 | 52.6% | -3.8 | -10.2% |
| STL | 35-36 | 49.3% | -12.9 | -18.2% |

