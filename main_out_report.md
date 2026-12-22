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

6 slates, 2870 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 431-410 | 51.2% | -15.5 | -1.9% |
| 15-30% up | 302-274 | 52.4% | +8.1 | +1.5% |
| 30%+ up | 230-272 | 45.8% | -51.7 | -10.7% |
| down | 461-490 | 48.5% | -38.6 | -4.3% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 313-388 | 44.7% | -56.0 | -8.4% |
| More | 219-158 | 58.1% | +12.5 | +3.4% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 313-334 | 48.4% | -31.1 | -5.0% |
| big mover | 219-212 | 50.8% | -12.5 | -3.0% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 135-149 | 47.5% | -24.6 | -9.0% |
| missed 1-3 | 181-150 | 54.7% | +12.1 | +3.7% |
| missed 4+ | 216-247 | 46.7% | -31.1 | -7.0% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 31-12 | 72.1% | +9.2 | +21.4% |
| AST | 23-18 | 56.1% | -1.3 | -3.2% |
| BLK | 12-6 | 66.7% | +3.3 | +18.4% |
| PA | 17-13 | 56.7% | +1.2 | +4.0% |
| PR | 22-11 | 66.7% | +7.2 | +22.4% |
| PRA | 23-15 | 60.5% | +7.5 | +20.9% |
| PTS | 19-15 | 55.9% | +1.6 | +4.7% |
| RA | 19-19 | 50.0% | -3.2 | -8.4% |
| REB | 19-17 | 52.8% | -3.5 | -10.1% |
| STL | 34-32 | 51.5% | -9.5 | -14.3% |

