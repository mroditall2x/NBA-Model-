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

11 slates, 6008 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 885-893 | 49.8% | -80.5 | -4.7% |
| 15-30% up | 619-600 | 50.8% | -40.9 | -3.5% |
| 30%+ up | 496-575 | 46.3% | -74.3 | -7.3% |
| down | 917-1023 | 47.3% | -145.7 | -8.0% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 650-787 | 45.2% | -87.3 | -6.5% |
| More | 465-388 | 54.5% | -27.9 | -3.3% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 620-657 | 48.6% | -41.1 | -3.4% |
| big mover | 495-518 | 48.9% | -74.1 | -7.7% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 267-266 | 50.1% | -23.7 | -4.7% |
| missed 1-3 | 370-314 | 54.1% | +45.2 | +6.9% |
| missed 4+ | 478-595 | 44.5% | -136.7 | -13.4% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 61-32 | 65.6% | +9.4 | +10.2% |
| AST | 57-35 | 62.0% | +5.8 | +6.3% |
| BLK | 26-19 | 57.8% | +1.6 | +3.8% |
| PA | 34-33 | 50.7% | -5.1 | -8.1% |
| PR | 44-32 | 57.9% | +4.8 | +6.5% |
| PRA | 42-40 | 51.2% | -1.2 | -1.5% |
| PTS | 44-34 | 56.4% | +4.0 | +5.2% |
| RA | 39-46 | 45.9% | -13.1 | -15.6% |
| REB | 39-40 | 49.4% | -11.0 | -14.1% |
| STL | 79-77 | 50.6% | -23.2 | -15.0% |

