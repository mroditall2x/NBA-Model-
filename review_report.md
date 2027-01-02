# Review calls: did AGREE / SKIP help?

_Built by `review_grade.py` from `review_log.csv` (logging started 2026-11-30). 409 graded calls, 14 pending. AGREE units use the recommended size; SKIP and LEAN rows are a hypothetical flat 1u on the same price basis (book price on Kalshi/Novig/moneyline, -120 on PrizePicks/Underdog)._

## The question

| call | record | hit % | units |
|---|---|---|---|
| AGREE | 72-58 | 55.4% | +9.44 |
| SKIP | 46-44 | 51.1% | -6.25 |
| LEAN | 7-6 | 53.8% | +0.01 |

If SKIP keeps hitting as often as AGREE, the skip rules are not adding anything. A rule earns its place when the picks it skips hit clearly less than the ones we keep.

### SKIPs by reason (props)

| reason_code | record | hit % | units |
|---|---|---|---|
| below_bar | 21-16 | 56.8% | +0.39 |
| injury | 2-1 | 66.7% | +0.98 |
| line_move | 4-2 | 66.7% | +1.33 |
| market | 0-2 | 0.0% | -2.00 |
| minutes | 5-2 | 71.4% | +2.17 |
| model_report | 0-2 | 0.0% | -2.00 |
| other | 7-6 | 53.8% | -0.00 |
| starter_out | 2-6 | 25.0% | -4.17 |
| team_play | 4-5 | 44.4% | -1.79 |
| weak_over | 1-2 | 33.3% | -1.17 |

### AGREE props by kind and side

| side_kind | record | hit % | units |
|---|---|---|---|
| card Less | 28-32 | 46.7% | -4.64 |
| card More | 40-23 | 63.5% | +13.91 |
| offcard Less | 2-0 | 100.0% | +0.83 |
| offcard More | 1-2 | 33.3% | -0.58 |
| situation More | 1-1 | 50.0% | -0.08 |

### Other calls (moneyline, totals, 30+, long shots; 30+ and long shots = hit rate only)

| kc | record | hit % | units |
|---|---|---|---|
| boom LEAN | 31-41 | 43.1% | +0.00 |
| longshot LEAN | 10-51 | 16.4% | +0.00 |
| ml AGREE | 4-3 | 57.1% | -0.27 |
| ml SKIP | 1-1 | 50.0% | -0.86 |
| total LEAN | 18-16 | 52.9% | +0.37 |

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
| 2026-12-07 | 7-4 | 63.6% | +2.00 |
| 2026-12-08 | 3-0 | 100.0% | +2.10 |
| 2026-12-10 | 5-5 | 50.0% | -0.18 |
| 2026-12-13 | 7-3 | 70.0% | +2.83 |
| 2026-12-16 | 7-6 | 53.8% | -0.17 |
| 2026-12-17 | 6-3 | 66.7% | +2.49 |
| 2026-12-18 | 5-3 | 62.5% | +2.02 |
| 2026-12-19 | 5-6 | 45.5% | -1.67 |
| 2026-12-20 | 4-5 | 44.4% | -1.50 |
| 2026-12-21 | 5-3 | 62.5% | +2.11 |
| 2026-12-22 | 3-0 | 100.0% | +2.50 |
| 2026-12-23 | 3-3 | 50.0% | -0.50 |
| 2026-12-25 | 1-2 | 33.3% | -1.17 |
| 2026-12-26 | 3-3 | 50.0% | -0.27 |
| 2026-12-27 | 8-6 | 57.1% | +2.29 |
| 2026-12-28 | 2-6 | 25.0% | -4.11 |
| 2026-12-29 | 6-1 | 85.7% | +5.15 |
| 2026-12-30 | 3-3 | 50.0% | -0.50 |
| 2026-12-31 | 5-6 | 45.5% | -1.84 |
| 2027-01-01 | 2-4 | 33.3% | -2.33 |

