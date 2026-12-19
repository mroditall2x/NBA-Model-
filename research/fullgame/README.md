# Full-game shadow model: replay (12/19)

Deon (12/19): make full games as sharp as props by using injury news, trades and new roles.

`fullgame_shadow.py` builds a spread from (1) opponent-adjusted team strength (ridge, 45-day half-life, last season at half
weight), plus (2) a roster term: every player's (tonight's projected minutes - his average minutes in the games behind
that strength) / 48 x his shrunk on/off impact. Out players, bigger roles and traded players all go through that term.
Minutes are the same ones the props use (rotation file + min_override.json). Total: ridge on points for/against.

Replay: 46 saved slates, 10/28-12/18, ~316 games, graded against the line in ats_log.csv (`research/fullgame_eval.py`).

| Version | ATS | corr(edge, cover) | 1st half | 2nd half | edge 2+ | edge 4+ |
|---|---|---|---|---|---|---|
| Current model (games.csv) | 44.6% | -0.10 | 43.8% | 45.7% | 89-112 | 53-64 |
| Team strength only | 51.9% | -0.02 | 52.8% | 50.7% | 107-106 | 56-59 |
| Strength + roster (K=3000) | 49.4% | -0.02 | 45.3% | 54.7% | 112-121 | 74-70 |
| Roster term alone | 48.6% | -0.01 | 46.1% | 51.9% | 94-90 | 46-52 |
| Shadow total (O/U) | 48.1% | -0.02 | | | 3+: 90-91 | |

Shrink sensitivity (strength + roster): K=1500 46.9%, K=8000 51.7%. No setting beats 52.4%.
Line movement: the roster version's side matched the move from our first pull to the close 49.8% of the time (old model 46.4%).
Games where the roster term was 3+ points: 139, new side covered 46%.

Conclusion: the spread and total markets already price injuries, trades and role changes. Our roster information does
not add an edge there. The props edge comes from the prop market being slower on minutes, and props borrow the
market's spread/total, which is why the same minutes help props but not sides. The current model's spread edge is
negative (corr -0.10): a plain team-strength number does better and should replace it if full-game leans are shown at all.
Rule picked after looking at 316 games: none of these numbers are proven.
