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

10 slates, 4875 props

### By change in his per-minute rate without the starter

| lift_band | record | over % | units | ROI |
|---|---|---|---|---|
| 0-15% up | 733-725 | 50.3% | -46.9 | -3.4% |
| 15-30% up | 506-481 | 51.3% | -18.0 | -1.9% |
| 30%+ up | 397-465 | 46.1% | -63.5 | -7.7% |
| down | 758-810 | 48.3% | -87.8 | -5.9% |

### Rate up 15%+: by what the model said

| model_side | record | over % | units | ROI |
|---|---|---|---|---|
| Less | 557-661 | 45.7% | -58.6 | -5.1% |
| More | 346-285 | 54.8% | -22.9 | -3.7% |

### Rate up 15%+: big movers vs background

| shown | record | over % | units | ROI |
|---|---|---|---|---|
| background | 514-554 | 48.1% | -36.4 | -3.5% |
| big mover | 389-392 | 49.8% | -45.1 | -6.1% |

### Rate up 15%+: new absence vs old

| absence | record | over % | units | ROI |
|---|---|---|---|---|
| first game out | 205-231 | 47.0% | -45.5 | -11.0% |
| missed 1-3 | 312-271 | 53.5% | +32.0 | +5.7% |
| missed 4+ | 386-444 | 46.5% | -68.0 | -8.6% |

### Rate up 15%+ and model on the Over: by stat

| stat | record | over % | units | ROI |
|---|---|---|---|---|
| 3PM | 52-27 | 65.8% | +6.8 | +8.6% |
| AST | 42-30 | 58.3% | -0.5 | -0.6% |
| BLK | 20-15 | 57.1% | +0.2 | +0.6% |
| PA | 24-22 | 52.2% | -2.8 | -6.3% |
| PR | 32-24 | 57.1% | +2.0 | +3.6% |
| PRA | 30-28 | 51.7% | -0.2 | -0.3% |
| PTS | 33-23 | 58.9% | +5.4 | +9.7% |
| RA | 26-31 | 45.6% | -9.8 | -17.2% |
| REB | 29-30 | 49.2% | -8.8 | -15.2% |
| STL | 58-55 | 51.3% | -15.3 | -13.6% |

