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

13 slates, 7036 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 1038-1074 | 49.1% | -118.1 | -5.9% |
| 15-30% up | 717-687 | 51.1% | -40.1 | -3.0% |
| 30%+ up | 560-651 | 46.2% | -83.4 | -7.2% |
| down | 1108-1201 | 48.0% | -137.6 | -6.3% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 769-909 | 45.8% | -86.3 | -5.4% |
| More | 508-429 | 54.2% | -37.3 | -4.1% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 704-737 | 48.9% | -35.1 | -2.5% |
| big mover | 573-601 | 48.8% | -88.5 | -7.9% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 279-295 | 48.6% | -42.2 | -7.8% |
| missed 1-3 | 383-326 | 54.0% | +45.1 | +6.6% |
| missed 4+ | 615-717 | 46.2% | -126.5 | -9.9% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 71-37 | 65.7% | +11.3 | +10.6% |
| AST | 63-37 | 63.0% | +8.0 | +8.0% |
| BLK | 30-23 | 56.6% | +0.7 | +1.5% |
| PA | 35-35 | 50.0% | -6.3 | -9.6% |
| PR | 46-35 | 56.8% | +3.5 | +4.4% |
| PRA | 42-42 | 50.0% | -3.2 | -4.0% |
| PTS | 45-36 | 55.6% | +2.9 | +3.6% |
| RA | 42-50 | 45.7% | -14.6 | -16.0% |
| REB | 44-48 | 47.8% | -15.4 | -16.9% |
| STL | 90-86 | 51.1% | -24.2 | -13.9% |

