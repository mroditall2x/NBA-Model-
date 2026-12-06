# Review calls: did AGREE / SKIP help?

_Built by `review_grade.py` from `review_log.csv` (logging started 2026-11-30). 95 graded calls, 18 pending. AGREE units use the recommended size; SKIP and LEAN rows are a hypothetical flat 1u on the same price basis (book price on Kalshi/Novig/moneyline, -120 on PrizePicks/Underdog)._

## The question

| call | record | hit % | units |
|---|---|---|---|
| AGREE | 14-8 | 63.6% | +3.17 |
| SKIP | 18-18 | 50.0% | -3.28 |
| LEAN | 1-1 | 50.0% | +0.01 |

If SKIP keeps hitting as often as AGREE, the skip rules are not adding anything. A rule earns its place when the picks it skips hit clearly less than the ones we keep.

### SKIPs by reason (props)

| reason_code | record | hit % | units |
|---|---|---|---|
| below_bar | 9-8 | 52.9% | -0.78 |
| injury | 0-1 | 0.0% | -1.00 |
| line_move | 3-2 | 60.0% | +0.50 |
| market | 0-2 | 0.0% | -2.00 |
| minutes | 4-0 | 100.0% | +3.33 |
| model_report | 0-2 | 0.0% | -2.00 |
| team_play | 1-2 | 33.3% | -1.17 |
| weak_over | 1-1 | 50.0% | -0.17 |

### AGREE props by kind and side

| side_kind | record | hit % | units |
|---|---|---|---|
| card Less | 8-4 | 66.7% | +1.92 |
| card More | 3-2 | 60.0% | +1.00 |
| offcard Less | 2-0 | 100.0% | +0.83 |
| offcard More | 1-2 | 33.3% | -0.58 |

### Other calls (moneyline, totals, 30+, long shots; 30+ and long shots = hit rate only)

| kc | record | hit % | units |
|---|---|---|---|
| boom LEAN | 5-7 | 41.7% | +0.00 |
| longshot LEAN | 2-10 | 16.7% | +0.00 |
| ml AGREE | 2-2 | 50.0% | -0.27 |
| total LEAN | 3-4 | 42.9% | -1.43 |

### By day (props, AGREE + SKIP + LEAN together)

| day | record | hit % | units |
|---|---|---|---|
| 2026-11-30 | 10-5 | 66.7% | +2.58 |
| 2026-12-01 | 9-4 | 69.2% | +4.08 |
| 2026-12-02 | 6-4 | 60.0% | +0.17 |
| 2026-12-03 | 3-8 | 27.3% | -5.50 |
| 2026-12-04 | 2-4 | 33.3% | -1.93 |
| 2026-12-05 | 3-2 | 60.0% | +0.50 |

