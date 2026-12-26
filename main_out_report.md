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

9 slates, 4562 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 686-683 | 50.1% | -46.3 | -3.5% |
| 15-30% up | 482-449 | 51.8% | -9.9 | -1.1% |
| 30%+ up | 383-426 | 47.3% | -38.8 | -5.0% |
| down | 689-764 | 47.4% | -95.2 | -6.9% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 528-613 | 46.3% | -40.9 | -3.8% |
| More | 337-262 | 56.3% | -7.7 | -1.3% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 496-521 | 48.8% | -21.8 | -2.2% |
| big mover | 369-354 | 51.0% | -26.9 | -3.9% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 205-231 | 47.0% | -45.5 | -11.0% |
| missed 1-3 | 312-271 | 53.5% | +32.0 | +5.7% |
| missed 4+ | 348-373 | 48.3% | -35.2 | -5.1% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 51-23 | 68.9% | +10.2 | +13.8% |
| AST | 42-30 | 58.3% | -0.5 | -0.6% |
| BLK | 19-14 | 57.6% | +0.5 | +1.6% |
| PA | 24-19 | 55.8% | +0.2 | +0.6% |
| PR | 31-22 | 58.5% | +3.2 | +6.2% |
| PRA | 30-26 | 53.6% | +1.8 | +3.5% |
| PTS | 32-21 | 60.4% | +6.6 | +12.4% |
| RA | 25-31 | 44.6% | -10.5 | -18.8% |
| REB | 28-28 | 50.0% | -7.9 | -14.3% |
| STL | 55-48 | 53.4% | -11.4 | -11.2% |

