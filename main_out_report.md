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

10 slates, 5189 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 777-774 | 50.1% | -56.1 | -3.8% |
| 15-30% up | 531-512 | 50.9% | -25.3 | -2.5% |
| 30%+ up | 412-495 | 45.4% | -72.1 | -8.3% |
| down | 805-883 | 47.7% | -115.5 | -7.2% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 583-698 | 45.5% | -62.4 | -5.1% |
| More | 360-309 | 53.8% | -35.0 | -5.3% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 533-580 | 47.9% | -41.5 | -3.9% |
| big mover | 410-427 | 49.0% | -55.9 | -7.0% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 206-231 | 47.1% | -44.1 | -10.6% |
| missed 1-3 | 330-278 | 54.3% | +45.0 | +7.7% |
| missed 4+ | 407-498 | 45.0% | -98.3 | -11.3% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 53-29 | 64.6% | +6.6 | +8.1% |
| AST | 46-31 | 59.7% | +1.3 | +1.7% |
| BLK | 22-18 | 55.0% | -1.6 | -4.3% |
| PA | 24-26 | 48.0% | -5.8 | -12.3% |
| PR | 32-26 | 55.2% | -0.0 | -0.1% |
| PRA | 30-31 | 49.2% | -2.2 | -3.8% |
| PTS | 34-26 | 56.7% | +3.3 | +5.6% |
| RA | 27-34 | 44.3% | -12.8 | -21.0% |
| REB | 31-30 | 50.8% | -7.5 | -12.5% |
| STL | 61-58 | 51.3% | -16.4 | -13.9% |

