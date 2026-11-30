# Fee-adjusted EV: replay on past EV+ Picks (11/04–11/29)

**Status: shadow test only. NOT merged into run_day.py / the live card.**

Source: @jasperbellx prediction-markets post (30 Nov 2026). Kalshi taker fee per contract = 0.07 × p × (1−p), so it's biggest at coin-flip prices.
Code: `fee_ev.py` (the step), `research/fee_ev_replay.py` (this test), rows in `research/fee_ev_replay.csv`.

Method: every pick in `slate/*/ev_props.csv` graded against that night's `espn_box.csv`. 1 unit per pick, paid at the logged book odds.
Plays tagged Kalshi/Novig get the Kalshi taker fee taken out of the winnings (worst case: some were probably playable at a book with no fee).
"Kept" = still clears the same EV+ bar (8% plus money / 5% minus money) after the fee.

| Group | Record | Units | ROI |
|---|---|---|---|
| All EV+ picks, no fees | 100-93 | +18.25 | +9.5% |
| Kalshi/Novig plays, no fee | 80-74 | +18.92 | +12.3% |
| Kalshi/Novig plays, taker fee paid | 80-74 | +12.65 | +8.2% |
| ↳ kept by fee step | 65-59 | +12.13 | +9.8% |
| ↳ dropped by fee step | 15-15 | +0.53 | +1.8% |
| DFS-only plays (PP/UD) | 20-19 | −0.67 | −1.7% |

Fees cost 6.27u, about a third of the market profit.
By price: 45–55¢ (where the fee is highest) went 58-42 (+16.2u). Under 45¢ went 22-32 (−3.6u).

Takeaways
- Paying the fee matters more than the filter does. Taker fees cost 6.27u, and posting limit (maker) orders would keep most of that.
- The filter pointed the right way: the 30 dropped picks were basically break-even. But 30 picks is too small to prove anything.
- Don't avoid coin-flip lines because of the fee. They were the best zone even after paying it.
- Novig fee rate is unverified (set to 0 in `fee_ev.py`).
