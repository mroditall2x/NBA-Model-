# Review calls: did AGREE / SKIP help?

_Built by `review_grade.py` from `review_log.csv` (logging started 2026-11-30). 42 graded calls, 19 pending. AGREE units use the recommended size; SKIP and LEAN rows are a hypothetical flat 1u on the same price basis (book price on Kalshi/Novig/moneyline, -120 on PrizePicks/Underdog)._

## The question

| call | record | hit % | units |
|---|---|---|---|
| AGREE | 7-3 | 70.0% | +2.67 |
| SKIP | 12-6 | 66.7% | +4.00 |
| LEAN | 0-0 | - | - |

If SKIP keeps hitting as often as AGREE, the skip rules are not adding anything. A rule earns its place when the picks it skips hit clearly less than the ones we keep.

### SKIPs by reason (props)

| reason_code | record | hit % | units |
|---|---|---|---|
| below_bar | 5-1 | 83.3% | +3.17 |
| line_move | 2-1 | 66.7% | +0.67 |
| minutes | 3-0 | 100.0% | +2.50 |
| model_report | 0-2 | 0.0% | -2.00 |
| team_play | 1-1 | 50.0% | -0.17 |
| weak_over | 1-1 | 50.0% | -0.17 |

### AGREE props by kind and side

| side_kind | record | hit % | units |
|---|---|---|---|
| card Less | 4-0 | 100.0% | +2.92 |
| card More | 0-1 | 0.0% | -0.50 |
| offcard Less | 2-0 | 100.0% | +0.83 |
| offcard More | 1-2 | 33.3% | -0.58 |

### Other calls (moneyline, totals, 30+, long shots; 30+ and long shots = hit rate only)

| kc | record | hit % | units |
|---|---|---|---|
| boom LEAN | 2-3 | 40.0% | +0.00 |
| longshot LEAN | 1-3 | 25.0% | +0.00 |
| ml AGREE | 1-0 | 100.0% | +0.31 |
| total LEAN | 2-2 | 50.0% | -0.26 |

### By day (props, AGREE + SKIP + LEAN together)

| day | record | hit % | units |
|---|---|---|---|
| 2026-11-30 | 10-5 | 66.7% | +2.58 |
| 2026-12-01 | 9-4 | 69.2% | +4.08 |

