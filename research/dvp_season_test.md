# Matchup ranking: drop last season? (12/16/26, Deon asked)
Test: for every game date, build each ranking from earlier games only, then compare with what that defense allowed that night to the position versus what those same players normally do. `dvp_season_test.py` (needs hoopR data; about 25.5 games per team).

Soft third minus tough third, average of points / rebounds / assists / threes / steals / blocks (bigger = the ranking means more):

| version | from game 6 | since 15+ games | since 20+ games |
|---|---|---|---|
| blend, live (10-game prior) | 8.6 | 8.2 | 9.1 |
| this season only | 5.9 | 6.3 | 6.8 |
| last season only | 6.1 | 4.7 | 7.0 |
| blend, 20-game prior | 8.4 | 8.4 | 9.2 |

Correlation says the same (.106 blend vs .084 this season only since 20+ games). This season only did better in the recent windows on rebounds by correlation (.147 vs .133 since 15+ games), and on steals by the soft-tough gap since 20+ games.
Result: keep the blend. This season already counts for about 72% at 25-26 games and grows every game. Re-test around mid-January.
