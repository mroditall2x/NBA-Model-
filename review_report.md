# Review calls: did AGREE / SKIP help?

_Built by `review_grade.py` from `review_log.csv` (logging started 2026-11-30). 113 graded calls, 15 pending. AGREE units use the recommended size; SKIP and LEAN rows are a hypothetical flat 1u on the same price basis (book price on Kalshi/Novig/moneyline, -120 on PrizePicks/Underdog)._

## The question

| call | record | hit % | units |
|---|---|---|---|
| AGREE | 14-11 | 56.0% | +1.67 |
| SKIP | 20-24 | 45.5% | -7.73 |
| LEAN | 1-1 | 50.0% | +0.01 |

If SKIP keeps hitting as often as AGREE, the skip rules are not adding anything. A rule earns its place when the picks it skips hit clearly less than the ones we keep.

### SKIPs by reason (props)

| reason_code | record | hit % | units |
|---|---|---|---|
| below_bar | 10-12 | 45.5% | -3.94 |
| injury | 0-1 | 0.0% | -1.00 |
| line_move | 3-2 | 60.0% | +0.50 |
| market | 0-2 | 0.0% | -2.00 |
| minutes | 4-1 | 80.0% | +2.33 |
| model_report | 0-2 | 0.0% | -2.00 |
| team_play | 2-3 | 40.0% | -1.45 |
| weak_over | 1-1 | 50.0% | -0.17 |

### AGREE props by kind and side

| side_kind | record | hit % | units |
|---|---|---|---|
| card Less | 8-6 | 57.1% | +0.92 |
| card More | 3-2 | 60.0% | +1.00 |
| offcard Less | 2-0 | 100.0% | +0.83 |
| offcard More | 1-2 | 33.3% | -0.58 |
| situation More | 0-1 | 0.0% | -0.50 |

### Other calls (moneyline, totals, 30+, long shots; 30+ and long shots = hit rate only)

| kc | record | hit % | units |
|---|---|---|---|
| boom LEAN | 6-9 | 40.0% | +0.00 |
| longshot LEAN | 3-11 | 21.4% | +0.00 |
| ml AGREE | 2-2 | 50.0% | -0.27 |
| total LEAN | 5-4 | 55.6% | +0.24 |

### By day (props, AGREE + SKIP + LEAN together)

| day | record | hit % | units |
|---|---|---|---|
| 2026-11-30 | 10-5 | 66.7% | +2.58 |
| 2026-12-01 | 9-4 | 69.2% | +4.08 |
| 2026-12-02 | 6-4 | 60.0% | +0.17 |
| 2026-12-03 | 3-8 | 27.3% | -5.50 |
| 2026-12-04 | 2-4 | 33.3% | -1.93 |
| 2026-12-05 | 3-2 | 60.0% | +0.50 |
| 2026-12-06 | 2-9 | 18.2% | -5.95 |

