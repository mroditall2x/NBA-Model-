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

14 slates, 7568 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 1109-1154 | 49.0% | -129.2 | -6.0% |
| 15-30% up | 778-725 | 51.8% | -23.5 | -1.6% |
| 30%+ up | 604-712 | 45.9% | -101.7 | -8.1% |
| down | 1196-1290 | 48.1% | -145.8 | -6.2% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 813-973 | 45.5% | -101.7 | -6.0% |
| More | 569-464 | 55.1% | -23.5 | -2.3% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 756-802 | 48.5% | -47.2 | -3.2% |
| big mover | 626-635 | 49.6% | -78.0 | -6.5% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 325-325 | 50.0% | -27.9 | -4.5% |
| missed 1-3 | 404-347 | 53.8% | +40.4 | +5.6% |
| missed 4+ | 653-765 | 46.1% | -137.8 | -10.2% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 80-40 | 66.7% | +13.2 | +11.2% |
| AST | 69-40 | 63.3% | +10.4 | +9.6% |
| BLK | 32-28 | 53.3% | -2.6 | -4.8% |
| PA | 43-40 | 51.8% | -4.5 | -5.7% |
| PR | 54-36 | 60.0% | +9.5 | +10.8% |
| PRA | 49-44 | 52.7% | +0.9 | +1.0% |
| PTS | 55-38 | 59.1% | +8.7 | +9.5% |
| RA | 45-55 | 45.0% | -16.3 | -16.6% |
| REB | 48-51 | 48.5% | -15.3 | -15.6% |
| STL | 94-92 | 50.5% | -27.5 | -15.0% |

