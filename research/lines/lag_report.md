# Who moves first? (line_lag.py)

Saved snapshots 1031-1219. Props graded on espn_box.csv at the DFS line (1.84x needs 54.3%). One row per player/stat/app per day. Rules picked before looking: line gap 0.5+, or same line with books at 56%+.

## Props: Last pull before tip (what you could still bet)

| app | signal | side | record | hit % |
|---|---|---|---|---|
| PP | line gap | Over | 1045-1004 | 51.0% |
| PP | line gap | Under | 990-815 | 54.8% |
| PP | same line, price | Over | 1-0 | 100.0% |
| PP | line gap 1+ | both | 442-357 | 55.3% |
| UD | line gap | Over | 296-254 | 53.8% |
| UD | line gap | Under | 231-192 | 54.6% |
| UD | same line, price | Over | 0-2 | 0.0% |
| UD | same line, price | Under | 1-0 | 100.0% |
| UD | line gap 1+ | both | 306-241 | 55.9% |

## Props: First pull of the day

| app | signal | side | record | hit % |
|---|---|---|---|---|
| PP | line gap | Over | 1027-993 | 50.8% |
| PP | line gap | Under | 948-806 | 54.0% |
| PP | same line, price | Over | 1-0 | 100.0% |
| PP | line gap 1+ | both | 380-322 | 54.1% |
| UD | line gap | Over | 261-244 | 51.7% |
| UD | line gap | Under | 226-185 | 55.0% |
| UD | same line, price | Over | 0-2 | 0.0% |
| UD | same line, price | Under | 2-0 | 100.0% |
| UD | line gap 1+ | both | 269-219 | 55.1% |

## Props: did the DFS line catch up to the books by the last pull? (first-pull signals)

| app | signal | n | DFS moved toward books | moved away | record at the first-pull line |
|---|---|---|---|---|---|
| PP | line gap | 4549 | 8% | 2% | 1975-1799 (52.3%) |
| PP | same line, price | 1 | 0% | 0% | 1-0 (100.0%) |
| UD | line gap | 1026 | 9% | 3% | 487-429 (53.2%) |
| UD | same line, price | 4 | 0% | 0% | 2-2 (50.0%) |

## Games: Pinnacle vs the other sportsbooks (first pull with Pinnacle)

| market | gap | n | soft books moved toward Pinnacle | away | record at the soft line |
|---|---|---|---|---|---|
| spreads | 0.5+ | 26 | 42% | 15% | 14-12 (53.8%) |
| spreads | 1+ | 2 | 50% | 0% | 1-1 (50.0%) |
| totals | 0.5+ | 46 | 37% | 33% | 23-23 (50.0%) |
| totals | 1+ | 3 | 67% | 0% | 2-1 (66.7%) |

## Follow-up cuts (12/19, picked after looking: not proven)

- DFS line 1 point off the sportsbook median (last pull): PP 55.5% (789), UD 55.9% (540). 0.5 off: ~52% (no edge).
- Gap 1+ by half: 1st half Over 53.4% / Under 57.8%, 2nd half Over 58.0% / Under 53.4%. Positive in both halves.
- Gap 1+ by stat: PTS 61.9% (236), PR 58.7% (300), PRA 55.7% (388), PA 49.5% (390).
- Gap 1+ and the model on the same side: 57.4% (591); model on the other side: 54.5% (706).
- DFS lines almost never catch up: only 8-9% moved toward the books by the last pull. The gap is still there at tip,
  so the edge is checking it when betting, not racing the market.
- Games: Pinnacle and the soft books rarely differ by 0.5+ (26 spreads, 46 totals in 52 pulls with Pinnacle).
  Soft spreads moved toward Pinnacle 42% vs away 15%, but the sample is too small to use.
