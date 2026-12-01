# Review calls: did AGREE / SKIP help?

_Built by `review_grade.py` from `review_log.csv` (logging started 2026-11-30). 24 graded calls, 15 pending. AGREE units use the recommended size; SKIP and LEAN rows are a hypothetical flat 1u on the same price basis (book price on Kalshi/Novig/moneyline, -120 on PrizePicks/Underdog)._

## The question

| call | record | hit % | units |
|---|---|---|---|
| AGREE | 3-1 | 75.0% | +0.75 |
| SKIP | 7-4 | 63.6% | +1.83 |
| LEAN | 0-0 | - | - |

If SKIP keeps hitting as often as AGREE, the skip rules are not adding anything. A rule earns its place when the picks it skips hit clearly less than the ones we keep.

### SKIPs by reason (props)

| reason_code | record | hit % | units |
|---|---|---|---|
| below_bar | 2-1 | 66.7% | +0.67 |
| line_move | 1-0 | 100.0% | +0.83 |
| minutes | 2-0 | 100.0% | +1.67 |
| model_report | 0-1 | 0.0% | -1.00 |
| team_play | 1-1 | 50.0% | -0.17 |
| weak_over | 1-1 | 50.0% | -0.17 |

### AGREE props by kind and side

| side_kind | record | hit % | units |
|---|---|---|---|
| card More | 0-1 | 0.0% | -0.50 |
| offcard Less | 2-0 | 100.0% | +0.83 |
| offcard More | 1-0 | 100.0% | +0.42 |

### Other calls (moneyline, totals, 30+, long shots; 30+ and long shots = hit rate only)

| kc | record | hit % | units |
|---|---|---|---|
| boom LEAN | 2-1 | 66.7% | +0.00 |
| longshot LEAN | 0-2 | 0.0% | +0.00 |
| ml AGREE | 1-0 | 100.0% | +0.31 |
| total LEAN | 1-2 | 33.3% | -1.09 |

### By day (props, AGREE + SKIP + LEAN together)

| day | record | hit % | units |
|---|---|---|---|
| 2026-11-30 | 10-5 | 66.7% | +2.58 |

