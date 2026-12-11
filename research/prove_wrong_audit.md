# "Prove the model wrong" audit — 12/11/26

Prompted by Rusty Bill's post: don't ask the agent to prove the model works, ask it to prove it's wrong
(leakage, overfitting, unrealistic assumptions, does it beat the market). Scripts: `research/prove_wrong/`
(build -> clean -> a1 accuracy, a2 live card record, a4 walk-forward fixes).

Data: every saved board (`slate/*/board_all.csv`) joined to ESPN box scores. 35 slates 11/04-12/10,
19,025 props after dropping broken odds. Walk-forward tests use 11/14-12/10, each day fit only on earlier days.

## What held up badly
- **Market beats the raw model.** Brier (lower = better): market 0.2480, model 0.2513. Best mix ~25% model / 75% market;
  the live card's 50/50 leans on the model too much. Model still adds a little information.
- **Under bias.** Model average P(over) 46.8% vs 48.1% actual; December 45.6% vs 48.1%.
- **Overconfident Unders.** When the projection is a bit below the line (0-15%), the model says 38-44% over; 44-46% hit.
  Strongest Unders (15+ pts below market): model 30% over, actual 47%.
- **Live card since 11/15** (standard): Unders 73-79 (-25.5u), Overs 26-18 (~even). AST Unders 13-23 (-14u). AST projections run low (3.67 vs 3.81).
- **Minutes:** 34+ min projections run ~2 min high; under-20 run ~1 min low.

## Bugs
- ~12% of board rows carry broken feed odds (e.g. -2, 0, -1) -> fake market chances like 3% / 98%. The card's |price|>=100
  filter catches almost all of them (1 card pick affected), but research using `market` was polluted. shadow.py / clv.py filter them
  (also hold outside 0-12%). The live board itself is unchanged on this branch.
- **Closing-line tracking was dead:** only 26 of 342 card picks had open/close lines and all showed 0 move. `line_moves.py check`
  writes into card.csv and every rebuild wipes it; it also ignores price moves (~45% of props a day vs ~16% line moves). Replaced by `clv.py`.

## Overfitting watch
Several live rules were tuned on small samples (calibration k from 47 calls; out-of-sample replay of 20 picks; 3PM volume rules in-sample).
Nothing tested here clears noise yet: one standard error of ROI on ~250 bets is ~6-7 pts.

## Fix under test (shadow only)
`shadow.py`: p_over = market + k*(model - market), k Under 0.25 / Over 0.35 (fit 11/04-12/10). Same player filters as the live card,
needs model + shrunk number to agree, 2+ pts over no-vig market, price -150 or better, top 10 by EV.
Walk-forward backfill 11/14-12/10 (shadow_report.md): live 100-99, -27.5u (-13.8%); shadow 108-110, -14.9u (-6.9%). Loses less, still loses; within noise.
CLV backfill (clv_report.md): live Unders moved against us more often than toward (16% vs 10%); live Overs moved toward us (36% vs 0%, only 11 picks).

**Decision rule:** switch the live card only if, over 2+ more weeks, the shadow leads on units AND on CLV. Re-fit k with `python3 shadow.py refit`.
