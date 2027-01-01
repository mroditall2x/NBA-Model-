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

15 slates, 7816 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 1144-1196 | 48.9% | -137.7 | -6.2% |
| 15-30% up | 806-761 | 51.4% | -33.0 | -2.2% |
| 30%+ up | 616-730 | 45.8% | -109.7 | -8.6% |
| down | 1224-1339 | 47.8% | -166.5 | -6.9% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 836-1011 | 45.3% | -116.6 | -6.7% |
| More | 586-480 | 55.0% | -26.1 | -2.5% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 780-837 | 48.2% | -61.7 | -4.0% |
| big mover | 642-654 | 49.5% | -81.1 | -6.6% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 332-342 | 49.3% | -37.9 | -5.9% |
| missed 1-3 | 414-354 | 53.9% | +42.8 | +5.8% |
| missed 4+ | 676-795 | 46.0% | -147.6 | -10.5% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 82-41 | 66.7% | +13.6 | +11.2% |
| AST | 73-40 | 64.6% | +13.3 | +11.9% |
| BLK | 34-28 | 54.8% | -1.2 | -2.1% |
| PA | 44-41 | 51.8% | -4.7 | -5.8% |
| PR | 55-38 | 59.1% | +8.3 | +9.2% |
| PRA | 51-47 | 52.0% | -0.4 | -0.4% |
| PTS | 56-39 | 58.9% | +8.5 | +9.1% |
| RA | 47-57 | 45.2% | -16.6 | -16.3% |
| REB | 50-55 | 47.6% | -17.5 | -16.8% |
| STL | 94-94 | 50.0% | -29.5 | -15.9% |

