# Game categories and rating scope

Mode and category are independent. A game can use free-for-all or alliance
scoring within any category.

| Category | Input attribute | Ratings, statistics, and graphs |
| --- | --- | --- |
| Prophecy of Kings | `category=prophecy-of-kings` | Included |
| Thunder's Edge | `category=thunders-edge` | Included |
| Twilight's Fall | `category=twilights-fall` | Excluded |

All categories remain visible in the Games table. Player and faction ratings,
game counts, points, win rates, and every graph (including duration and its
regression) are calculated from eligible games only. Eligible games are
reindexed chronologically before calculating ratings and graph data; excluded
games cannot change a later rating or leave a gap in the plotted game numbers.

## Input format

Append a category attribute to the existing game header:

```text
2026-06-05 free-for-all 10 8h10m category=twilights-fall
1st Marcio 10 A Sickening Lurch
2nd Luis 8 El Nen Janovet
3rd Matheus 6 Il Na Viroset
```

Duration is optional; the category attribute is always last. The supported
mode values are `free-for-all` and `alliance`. The legacy `teams` value remains
accepted and is displayed as Alliance. Legacy headers without a category
default to Prophecy of Kings, but new entries should always specify one.

## Classification of the current games

Categories follow the saved TI Assistant expansion metadata, with the user's
confirmation that Thunder's Edge starts on December 13, 2025:

- **Prophecy of Kings: 9 games**, from December 23, 2023 through October 19, 2025.
- **Thunder's Edge: 6 games**: December 13 and December 20, 2025; February 16,
  March 20, May 23, and December 12, 2026.
- **Twilight's Fall: 1 game**, June 5, 2026.

Twilight's Fall takes precedence when its flag and Thunder's Edge are both
enabled. The raw exports are preserved without modification in the local
in-person game archive. The missing August game remains excluded from this
record because its full result was not recovered.

## Verification

Both GitHub workflows apply the generator patches, build the generator, then
run the category parser tests and `tests/verify-statistics.py`. The latter
generates the leaderboard twice: once with all 16 games and once without the
Twilight's Fall game. It verifies identical player/faction summaries, rating
and duration data, and all ten graph images, while retaining 16 entries in the
complete Games table.
