# Daily card review: extra rules (Deon, 12/16/26)

## FAIR-PRICE regular picks (tier = value, from the 12/17 card)
Deon: for the same chance he wants the better payout. Unders stay, but only when the price is fair and makes sense. These are the regular picks now (up to 5, after the even and star picks). For tier value ONLY, this section replaces review rules 3a, 3b, 3c and the 0.5u REB cap in 3d:
- Why it is on the card: price -145 to +125 (1.69x to 2.25x; Deon raised the limit to -145 on 12/16, which replaces "never -135 or worse" in the stored rules). Picks at -119 or better are ranked first, pricier ones only fill empty spots. Also and the model's chance (`model`) is 6+ points above that price's break-even (`need`); `edge_be` is the gap. Same bar for Overs and Unders. `p` is the model blended with the market, so it runs about .50-.57: do not skip a pick for p under .555 or market under .50.
- Default AGREE at 1u. Still SKIP for: real news (out/questionable/doubtful, unclear minutes, surprise starter vs an Under, bench or limit vs an Over), an under_check SKIP in reb_ast_check.csv, and more than 2 picks on one player.
- `edge_be` of .15 or more usually means the model has his minutes or role wrong (12/16: Steven Adams Under at 81% with 10.7 projected minutes while Sengun was questionable). Check his role first; SKIP if it is not clear.
- Price: show multiplier then American odds. Lowest price to accept = 1 / (model - 0.06), never below 1.69x. Blank price = flat PrizePicks / Underdog line (1.84x). If his app pays less than that floor: pass.
- Show for each: price, what that price needs, and the model's chance, e.g. "1.91x (-110), needs 52%, model 59%".
- Log them with kind card, tier value. Live record = the "value" row under "By tier" in performance.md. In the replay this group was about break-even (67-67, -5.9u) and the even-money picks made the profit, so never call them locks.

## STARTER-OUT OVERS (tier = star, widened from the 12/17 card)
Deon: when a star or starter is out, his usage goes to a teammate, so play that teammate's Over. Tier star now covers EVERY main starter who is out (24+ min, starts half his games), not only 20+ point stars. Follow the stored STAR-OUT OVERS section with these changes:
- The teammate's rate on that stat is up 15%+ without the starter; for non-stars he also needs 10+ games without him. The absent player is named in star_note.
- Price limit is 1.69x (-145) instead of 1.75x (-134). Still up to 2 a night, default AGREE at 1u.
- Confirm the absent starter is still OUT. If he plays, SKIP. For the split use main_out.csv when the player is not in without_star.csv.
- Replay: 27-19 (+3.3u) on past slates, rule chosen after looking. Never call them locks.

## Main starter out
Adds to the message; it does not replace any rule.
- MAIN STARTER OUT: read `slate/MMDD/main_out_big.csv` (big movers when a main starter is out or questionable). Show only the few that matter tonight, new absences (`missed` 0-3) first: who is out, who jumps, usage with -> without, and the stat that moves. Confirm the starter's status first; label questionable ones "if he sits". Say so when g_wo is under 10. Leave the section out if the file is missing or empty.
- This table is information only, no units: the plays it leads to are already on the card as tier star. A usage jump alone has not beaten the line (see `main_out_report.md`).
- `main_out.csv` holds every starter, including active ones, for a late scratch or if Deon asks. Do not display the full table.
- Once `main_out_report.md` has a Live section, the tracker line can include its "rate up 15%+, model More" record.
