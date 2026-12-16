# With / without a star (12/16/26)
Deon: when a star is out, use the games his teammates played without him. Built as `without_star.py` -> `slate/MMDD/without_star.csv`.

Data: saved boards 11/01-12/15 (39 nights, 125 of 482 team-games with a star out), ESPN box results, hoopR box scores for the
splits (only games before each date, this season + last). Star = 20+ pts or 6+ ast, 28+ min. Splits need 5+ games with, 3+ without.

- As a projection: adding the history to the sim mean made average error worse on all 8 stats (AST 1.57 -> 1.63, PTS 5.22 -> 5.26). Not used.
- As a filter (his per-minute rate on that stat is up 15%+ without the star), flat 1u at book prices:
  - model Overs 288-202, +39.5u (+36.3u before 11/21, +3.1u since)
  - model Unders 300-287, -40.4u (+1.0u before 11/21, -41.4u since)
- Props on one player are correlated, so these samples are smaller than they look.
- Shipped: block those Unders (even + regular picks) and show the split in card.csv `star_note`. No automatic Overs.
- Whole-card replay, 37 slates: 170-152 +9.5u without the block, 169-150 +10.2u with it (even 94-79 +21.3u -> 92-81 +17.2u;
  regular 76-73 -11.8u -> 77-69 -7.0u). Basically neutral on the card: re-check after 3-4 weeks.
- Lead option's line already catches up: every AST Over for the top remaining option went 57-64.
