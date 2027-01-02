# Daily card review: extra rules (Deon, 12/16/26)

## FAIR-PRICE regular picks (tier = value, from the 12/17 card)
Deon: for the same chance he wants the better payout. Unders stay, but only when the price is fair and makes sense. These are the regular picks now (up to 5, after the even and star picks). For tier value ONLY, this section replaces review rules 3a, 3b, 3c and the 0.5u REB cap in 3d:
- Why it is on the card: price -119 to +125 (1.84x to 2.25x; Deon set the limit at -119 on 12/16). Fewer than 5 regular picks on a night is fine: never fill with pricier ones. The model's chance (`model`) is 6+ points above that price's break-even (`need`); `edge_be` is the gap. Same bar for Overs and Unders. `p` is the model blended with the market, so it runs about .50-.57: do not skip a pick for p under .555 or market under .50.
- Default AGREE at 1u. Still SKIP for: real news (out/questionable/doubtful, unclear minutes, surprise starter vs an Under, bench or limit vs an Over), an under_check SKIP in reb_ast_check.csv, and more than 2 picks on one player.
- `edge_be` of .15 or more usually means the model has his minutes or role wrong (12/16: Steven Adams Under at 81% with 10.7 projected minutes while Sengun was questionable). Check his role first; SKIP if it is not clear.
- Price: show multiplier then American odds. Lowest price to accept = 1 / (model - 0.06), never below 1.84x. Blank price = flat PrizePicks / Underdog line (1.84x). If his app pays less than that floor: pass.
- Show for each: price, what that price needs, and the model's chance, e.g. "1.91x (-110), needs 52%, model 59%".
- Log them with kind card, tier value. Live record = the "value" row under "By tier" in performance.md. In the replay this group was about break-even (67-67, -5.9u) and the even-money picks made the profit, so never call them locks.

## OVERS FIRST (Deon, 12/18: "I want Overs"; card builder change in run_day.py, from the 12/18 card)
Deon does not want a card of mostly Unders. The card now fills with Overs first, in the even and value tiers:
- Overs need the model 6+ points above the price's break-even (`edge_be` >= .06).
- Unders need `edge_be` from .10 up to .16 (16+ usually means the model has his minutes wrong), and the whole card holds at most 3 Unders (even + value). Star-out picks are Overs anyway.
- So a card with fewer than 10 picks is normal. Never add Unders back to fill it.
- Replay of 40 saved boards (11/04-12/17, no injury filter): 185-170, +9.2u, about 9 a night, positive in both halves, vs -13.6u for the old rule on the same test. The rule was chosen after looking: never call it proven.
- In the review, the "value" section's "same bar for Overs and Unders" line no longer applies; the hard-skip rules still do.

## TRADED PLAYERS: play them, but light (Deon, 12/18)
Deon: a traded player can still produce, so do not drop him, just size down. card.csv now has a `flags` column (from card_slate.py):
- `traded: N gp with team` (fewer than 5 games with his new team, including 0): AGREE at **0.5u**, tagged "⚠️ light: traded, N games with <team>". Still SKIP on hard news about him (out, questionable, doubtful, a reported minutes limit). Log with units 0.5 and reason starting "light: traded".
- `rotation settling (new: X, Y)` (a teammate of a traded rotation player): AGREE at 1u, tagged "⚠️ thin: rotation still settling (new: X)", so Deon can size down himself.
- The model still keeps a traded player off the card when its minutes and the market's disagree by more than 4 (`gap`), so the ones that reach the card have minutes the market agrees with.

## STARTER-OUT OVERS (tier = star, widened from the 12/17 card)
Deon: when a star or starter is out, his usage goes to a teammate, so play that teammate's Over. Tier star now covers EVERY main starter who is out (24+ min, starts half his games), not only 20+ point stars. Follow the stored STAR-OUT OVERS section with these changes:
- The teammate's rate on that stat is up 15%+ without the starter; for non-stars he also needs 10+ games without him. The absent player is named in star_note.
- Price limit stays 1.75x (-134). Still up to 2 a night, default AGREE at 1u.
- Confirm the absent starter is still OUT. If he plays, SKIP. For the split use main_out.csv when the player is not in without_star.csv.
- Replay: 28-16 (+7.6u) on past slates, rule chosen after looking. Never call them locks.

## PLAY THE CARD: hard skips only (Deon, 12/18). Overrides every other SKIP reason in this file and in the stored review rules.
Deon: the card is refined now, so a card pick that misses a soft requirement is still a good pick. Skipped picks were 13-7 (+3.4u) from 12/10 to 12/17.
- Every card pick (all tiers) is AGREE at its normal size by default (1u unless a rule above sets a different size).
- SKIP ONLY for these hard reasons:
  1. News about HIM: out, questionable, doubtful, confirmed bench when the model has him starting, or a reported minutes limit.
  2. The starter-out Under block below (reason_code `starter_out`).
  3. An under_check SKIP in reb_ast_check.csv.
  4. More than 2 picks on one player (keep the best 2).
  5. A conditional pick whose condition did not happen (e.g. "only if X sits" and X plays).
- NOT skip reasons anymore: below the bar or thin edge, p or market numbers, price at the edge of the range, projected minutes or questionable teammates, line moved a little, model report caveats, team-play worries, weak-Over feelings. Play these and tag them "⚠️ thin: <reason>" so Deon can size down himself.
- Log thin plays as AGREE with the reason in `reason` starting "thin:". The review tracker then compares thin AGREEs vs clean AGREEs. Re-check after 2-3 weeks.

## Starter out: protect the teammate's Under, stop skipping Overs on minutes (Deon, 12/18)
Applies to EVERY tier (even, value, star, standard). Overrides the "unclear minutes" and "bench or limit vs an Over" SKIP reasons above where they conflict.
- UNDER BLOCK: for any Under, check `slate/MMDD/without_star.csv`, then `main_out.csv`, for each teammate starter who is OUT tonight (or questionable: then "if he sits"). SKIP the Under (reason_code `starter_out`) if, without that starter, his minutes go up 4+ (`min_wo` - `min_with`) OR his per-game average on that stat goes up 5%+ (combo stats: add the parts, e.g. PRA = PTS+REB+AST `_wo` vs `_with`). Applies even when g_wo is small; say the g_wo count. 12/17: Dort PRA Under 16.5 with Jalen Johnson out (min 23 -> 31) went 20, a loss.
- OVERS ON MINUTES: do NOT skip an Over because of low projected minutes or because teammates are questionable. Teammates sitting helps an Over. SKIP an Over for minutes only on hard news about HIM: he is out/questionable/doubtful, confirmed coming off the bench when the model has him starting, or a reported minutes limit. Overs skipped for minutes were 2-0 through 12/17 (Barlow REB O2.5 went 4).
- Track it: reason_code `starter_out` rows in review_log.csv show whether the block helps.

## Main starter out
Adds to the message; it does not replace any rule.
- MAIN STARTER OUT: read `slate/MMDD/main_out_big.csv` (big movers when a main starter is out or questionable). Show only the few that matter tonight, new absences (`missed` 0-3) first: who is out, who jumps, usage with -> without, and the stat that moves. Confirm the starter's status first; label questionable ones "if he sits". Say so when g_wo is under 10. Leave the section out if the file is missing or empty.
- This table is information only, no units: the plays it leads to are already on the card as tier star. A usage jump alone has not beaten the line (see `main_out_report.md`).
- `main_out.csv` holds every starter, including active ones, for a late scratch or if Deon asks. Do not display the full table.
- Once `main_out_report.md` has a Live section, the tracker line can include its "rate up 15%+, model More" record.

## Soft matchup + plus money + model agrees (TRACKING ONLY, Deon 12/16)
- Read `slate/MMDD/soft_plus.csv`: Overs at +100 to +125 against a top-10 softest defense for that stat and position, with the model over 50%. Includes steals and blocks (odds pulled from 12/17; tracking only, never on the card). Show up to 3 rows with best = True under "🎯 TRACKING: soft matchup + plus money": player, stat, line, price as multiplier then American odds, matchup_rank, model chance, lineup status. Say "tracking, no units". Leave the section out if there are none.
- Never AGREE, SKIP or add units because of it. If a match is also a card pick, the card rules decide and you can mention the matchup.
- It is graded by soft_plus.py: do not log these rows in review_log.csv. Once `soft_plus_report.md` has a Live section, add its "one per player" record to the tracker line.
- Suggest units only after 30+ graded live picks with a positive ROI, and only if Deon says yes.

## Sticky EV+ props (TRACKING ONLY, Deon 12/19)
- `slate/MMDD/ev_props.csv` now keeps every prop tagged EV+ in any run that day: `first_price` / `first_seen` = when first tagged, `price` = now, `move` = toward (price shortened: market agrees) / flat / against / off, `status` = EV+ now / kept.
- In the review you may show up to 3 under "📈 TRACKING: EV+ props" (toward first): player, stat, side, line, first price -> now as multipliers, move. Say "tracking, no units". Call any `against` row "🔴 moved against: skip" (replay: 13-29).
- Never AGREE, SKIP or add units because of it, and do not log these rows in review_log.csv: ev_sticky.py grades them at first_price into `ev_sticky_report.md`. Suggest units only after 30+ graded live picks with a positive ROI, and only if Deon says yes.

## New-absence rate shadow (TRACKING ONLY, Deon 12/23)
- `usage_shadow.py` grades every board prop on a teammate of a main starter OUT 0-3 games in a row: shadow projection = model mean x his per-minute lift without the starter (shrunk by games without him). Results in `usage_shadow_report.md`.
- Never AGREE, SKIP or add units because of it, and do not log it in review_log.csv. Add its "FLIPS (the test)" shadow record to the tracker line.
- Suggest turning it on only after 30+ graded flips with a hit rate clearly above 52.4% and a positive ROI, and only if Deon says yes. One night's flips are one or two teams' games: never call it proven.

## Double-double / triple-double watch (TRACKING ONLY, Deon 12/23: the group asked for it)
- Read `slate/MMDD/dd.csv` (from `dd.py`, game sims): p_dd / fair_dd = chance of a double-double and its fair odds, p_td / fair_td = triple-double (cut 10% for sim tails), how = the likeliest pair (PTS/REB etc.).
- 12/23 Deon: "fair value so we aren't always paying a premium". dd.csv also has book_dd / book_td (best book 'Yes' price, from dd_odds.json), ev_dd / ev_td and value (DD / TD when the book price beats the model's fair price by 5%+). Lead the section with the value rows (up to 3, best EV first): player, DD or TD, book price and book as multiplier then American odds, fair price, model chance, EV. If none, say "no fair-value double-doubles tonight".
- Then, under "🏀🏀 DOUBLE-DOUBLE WATCH": the top 3 by p_dd (player, likeliest pair, chance, fair price as multiplier then American odds, lineup status) and any player with p_td >= 5% as a triple-double watch. Tell him "take it only if the app pays more than fair; tracking, no units". Leave the section out if the file is missing or empty.
- Never AGREE, SKIP or add units because of it, and do not log it in review_log.csv: dd.py grades it into `dd_report.md`. Add its "Top 3 a night" record and the value-picks record to the tracker line once they exist.
- Suggest units only after 30+ nights where the calibration table in dd_report.md holds up, and only if Deon says yes.

## Morning lock test (TRACKING ONLY, Deon 12/28: working people take the morning picks, so a posted pick must not vanish)
- `slate/MMDD/morning_lock.csv` from `morning_lock.py`: group `lock` = steady Overs from the morning card (line and price frozen, graded no matter what), `late` = added inside 2 hours of tip, `watch` = rest of the morning card (comparison only). `note` and `lineup` say what changed; show UNVERIFIED as is.
- In the review you may show the locks under "🔒 TRACKING: morning locks" with their note. Say "tracking, no units". Never drop a lock from the list because the live card dropped it.
- Never AGREE, SKIP or add units because of it, and do not log it in review_log.csv: it is graded into `morning_lock_report.md`. Only the Live section counts; the rule was picked after looking at the replay days.
- Suggest turning it on only after 100+ graded live locks with a positive ROI, and only if Deon says yes.

## Upset watch (TRACKING ONLY, Deon 12/29: "if you had said take the Wolves moneyline I would have, for a bigger payout")
- `slate/MMDD/upset_watch.csv` from `upset_watch.py`: market underdogs where the model's spread is 6+ points friendlier to the dog (`gap`). group `watch` = dog of +9.5 or less (the record); `big_dog` = +10 or more (comparison only: 2 of 21 won outright in the replay, so never feature them).
- In the review, show the watch rows under "🐶 TRACKING: upset watch": dog, spread, moneyline as multiplier then American odds (`ml_book`, and `ml_kalshi` / `ml_novig` when present), the market's chance (`mkt_win`) and the model's (`model_win`), plus any late news on either team (a big gap often means the model is missing an injury: check injury_report.json and say so). Say "tracking, no units". Leave the section out if there are none.
- Moneyline vs spread: the report grades both at 1u. Tell him the moneyline pays more but hits less, and give the live record for each once it exists. The rule 3h ban on spreads still stands for real plays.
- Never AGREE, SKIP or add units because of it, and do not log it in review_log.csv: `upset_watch.py grade` grades it into `upset_watch_report.md`. Only the Live section counts (from 12/29); the replay (10/28-12/28, re-graded 12/30 on pre-tip lines: watch 13-11 outright, +13.2u on the ML; before the fix in-game lines made it 14-20) was picked after looking.
- Suggest units only after 30+ graded live watch games with a positive ROI, and only if Deon says yes.

## POSTED PICKS STAY (Deon, 12/30: "once a pick is posted it stays"; posted_card.py, from the 12/30 card)
- Every AGREE card pick the 8:30 AM or 4:55 PM review logged today stays on card.csv at the line and price he was given, even when the hourly rebuild would drop it. New picks from the rebuild are added on top (one per player, posted picks first, 12 max).
- A posted pick comes off ONLY for news about HIM (out / questionable / doubtful, a minutes limit, confirmed bench when the model had him starting) or the starter_out Under block. Teammate or opponent news and model shifts never remove it (Deon chose this: on 12/29 Nembhard / Nesmith / Naz Reid fell to 34-45% after teammates were cleared and all three went Over).
- `slate/MMDD/posted_status.csv` says what happened to each posted pick: kept / dropped + reason, model_now at his line. A kept pick the model no longer clears is tagged in flags "⚠️ below break-even now: model X% ...": tell him in the review and lineup checks ("still on the card, model now X%, your call to size down"), never skip it for that.
- Lineup checks: use posted_status.csv for the DROPPED reason first, git history second.
- Small evidence (21 traceable drops 12/18-12/29, rule picked after looking): never call it proven. Re-check after 2-3 weeks: kept posted picks vs the rest of the card in card_graded.csv.

## Spread watch + Deon's full-game plays (TRACKING ONLY, Deon 12/30)
- `spread_watch_report.md` (spread_watch.py, rebuilt after every grading run by ats_grade.py): the model's spread side and total side for EVERY game at the pre-tip line, flat 1u, split by edge size (3+ pts) and by the model's own note (no note / follow market / skip >6). Only the Live section (from 12/30) counts: 12/18-12/29 (51-37 +9.7u; "follow market" 14-4, "skip >6" 12-6, no note 25-27) was found after looking, and before 12/18 the same side was 136-174 (-47.5u).
- In the review, under "📐 TRACKING: spread watch": each game's model spread side and edge (pre-tip line from lines.json, model_spread_home from games.csv), the 3+ point edges first, plus the model's note as information (a ">6 off market" gap often means the model is missing an injury: check injury_report.json and say so). Say "tracking, no units". Add the Live spread-side record to the tracker line once it exists. Rule 3h still bans spreads as real plays.
- Deon's own full-game bets: when he says he took one ("took DAL +2.5 at -110"), append a row to `fullgame_picks.csv` (date = slate date, game AWAY@HOME, market SPREAD / TOTAL / ML, side = team abbr or Over / Under, line (blank for ML), price in American odds, units (1 if not said), note, logged_at CT), run python3 spread_watch.py, and commit only those two files with message "fullgame pick YYYY-MM-DD". Never log a play he did not say he took.
- Suggest units for the model's spread side only after 30+ graded live games with a positive ROI, and only if Deon says yes.

## Backup out -> same-role Overs (TRACKING ONLY, Deon 1/2/27: "rather than skipping we can just look at a good over instead")
- `slate/MMDD/backup_out.csv` from `backup_out.py`: a 12-24 min rotation player is OUT (main starters are covered by the star tier); every Over on a teammate with the same role (big / wing / guard) with its Over price, model chance, break-even (`need`) and `edge_be`. `best` = Over at +100 to +150 with the model above break-even. 1/2 case: Kalkbrenner out, Diabate REB Under 8.5 lost (13+ reb) while Over 9.5 was +129.
- In the review, under "🔁 TRACKING: backup out Overs": up to 3 best rows, big-out rows first: who is out, the teammate, stat, line, price as multiplier then American odds, model chance vs need. Say "tracking, no units". Leave the section out if there are none.
- Backfill (51 saved slates, picked after looking, never proof): all best rows 95-127 (-20.9u): guards and wings lose. Only big out -> big teammate held up: best 27-17 (+12.0u), REB 11-2; every plus-money big Over 190 props, 50.5%, +12.2u. Small sample, so it stays tracking.
- The minutes rule was NOT changed: box scores show the starting big gains only about +1 min when a backup big sits, and the current rule already gives that (research/minutes/backup_out_replay.py, backup_out_reb.py). Shifting the backup's minutes to his role made minutes error worse.
- Never AGREE, SKIP or add units because of it, and do not log it in review_log.csv: `backup_out.py grade` grades it into `backup_out_report.md`. A card Under on a same-role teammate still follows the card rules; mention the backup being out.
- Suggest units (start with big -> big) only after 30+ graded live best picks with a positive ROI, and only if Deon says yes.
