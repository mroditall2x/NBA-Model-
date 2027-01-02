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

16 slates, 8335 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 1223-1277 | 48.9% | -146.4 | -6.1% |
| 15-30% up | 870-795 | 52.3% | -10.6 | -0.7% |
| 30%+ up | 662-771 | 46.2% | -105.7 | -7.7% |
| down | 1300-1437 | 47.5% | -182.1 | -7.0% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 889-1063 | 45.5% | -113.0 | -6.1% |
| More | 643-503 | 56.1% | -3.3 | -0.3% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 826-887 | 48.2% | -65.2 | -4.0% |
| big mover | 706-679 | 51.0% | -51.1 | -3.9% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 357-374 | 48.8% | -44.5 | -6.4% |
| missed 1-3 | 430-366 | 54.0% | +43.4 | +5.7% |
| missed 4+ | 745-826 | 47.4% | -115.2 | -7.6% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 85-44 | 65.9% | +12.9 | +10.2% |
| AST | 78-42 | 65.0% | +15.4 | +12.9% |
| BLK | 37-30 | 55.2% | -1.4 | -2.3% |
| PA | 50-44 | 53.2% | -2.0 | -2.3% |
| PR | 62-39 | 61.4% | +13.5 | +13.6% |
| PRA | 58-48 | 54.7% | +4.2 | +4.2% |
| PTS | 63-42 | 60.0% | +10.9 | +10.6% |
| RA | 53-58 | 47.7% | -12.5 | -11.4% |
| REB | 53-58 | 47.7% | -17.8 | -16.2% |
| STL | 104-98 | 51.5% | -26.6 | -13.3% |

