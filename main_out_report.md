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

5 slates, 2184 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 347-304 | 53.3% | +14.9 | +2.4% |
| 15-30% up | 255-195 | 56.7% | +40.7 | +9.3% |
| 30%+ up | 188-202 | 48.2% | -25.9 | -6.9% |
| down | 337-356 | 48.6% | -22.3 | -3.4% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 269-281 | 48.9% | -7.0 | -1.3% |
| More | 174-116 | 60.0% | +21.7 | +7.6% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 264-248 | 51.6% | +3.1 | +0.6% |
| big mover | 179-149 | 54.6% | +11.7 | +3.7% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 102-95 | 51.8% | -2.7 | -1.4% |
| missed 1-3 | 156-123 | 55.9% | +16.3 | +6.0% |
| missed 4+ | 185-179 | 50.8% | +1.1 | +0.3% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 24-9 | 72.7% | +6.6 | +20.0% |
| AST | 18-15 | 54.5% | -2.0 | -6.0% |
| BLK | 9-5 | 64.3% | +2.1 | +15.1% |
| PA | 13-10 | 56.5% | +1.6 | +7.1% |
| PR | 18-7 | 72.0% | +7.6 | +31.9% |
| PRA | 21-9 | 70.0% | +11.7 | +41.6% |
| PTS | 16-9 | 64.0% | +4.8 | +19.3% |
| RA | 14-15 | 48.3% | -3.1 | -10.7% |
| REB | 16-11 | 59.3% | +1.0 | +3.6% |
| STL | 25-26 | 49.0% | -8.6 | -16.9% |

