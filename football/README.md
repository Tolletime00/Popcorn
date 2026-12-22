# Football

NFL bets, power rankings and matchups, on an iPhone.

- **Bets:** each bet is a week, a team, a spread and odds, sized to win $100. It settles itself from the final score (win, loss or push) and the season's P/L and record sit at the top right. A **parlay or teaser** is one bet on two teams ("Parlay or teaser" in the bet sheet): each team has its own spread, the bet has one set of odds and is sized to win $100 the same way, and it wins only if both teams do — it is lost as soon as either loses, and a win with a push is a push. It counts once in the P/L and the record, and shows as one row with both teams, each in the colour of its own result. Under the two teams, four chips fill in the week's lines and the usual odds: Parlay (the lines as they stand, +264) and Tease 6, 6.5 or 7 (each line moved that many points your way, −120, −130, −140). While a chip is on, a team picked gets its own line and a new week refills both; every number can still be set by hand.
- **Power Rankings:** every team in a tier from +7 to −10 (points better or worse than average), dragged into place, with its record and seven numbers, each a rank of the 32 by EPA per play over its last 8 games: the team's overall rank (its offense and defense averaged, the defense's turned round because lower is better there), then offense and defense, in total, pass and rush — 1 for the best, 32 for the worst, each number coloured green for 1 through grey to red for 32, and teams level on a rating sharing the rank. Tap a team for the figures behind the ranks, the weeks they count, and its game log, coloured by margin, with each opponent's rating beside its name and a line where the last 8 games begin.
- **Matchups:** the coming week's games in order, two tight rows per game under one set of column headings so the numbers line up from game to game. Each team's row: a check mark, the team (the home side marked @, or vs at a neutral site), its power rating, then its offense's rank of the 32 against the rank of the defense it faces — overall, pass and rush, by the same EPA per play over the last 8 games. Between the teams and the ranks, once per game across both rows: the spread, and in italics the line your own ratings imply (home rating − away rating + 1.5 for home field), both for the away team. Each rank pair sits on a tinted block coloured by the gap between the two: green when the offense has the better rank, red when the defense does, none for an even match, and quickly stronger the nearer it gets to 1 v 32 or 32 v 1. Above the rows: the kickoff and the city for a game abroad; below them a rest line when it matters (off a bye, played Thursday or Monday, played overseas, a short week for both). Tap a team for its game log. The check mark is your pick for the game (one per game; tapping the other team moves it, tapping it again clears it). Picks are kept with the bets and rankings and go into the backup.

On Power Rankings and Matchups, a line through a team's name means it can no longer reach the playoffs.

It is a web app that lives on the Home Screen: no App Store, no Mac, nothing to pay for.

## Where the numbers come from

`update.py` runs on GitHub's computers (the `Football data` workflow in `.github/workflows`; it is set for every half hour, and GitHub fits it in when it has room, which in practice is every few hours) and rewrites `data/data.json`:

- **Schedule, spreads, scores, rest days and venues:** [nflverse](https://github.com/nflverse/nflverse-data) `games.csv` (its `away_rest`/`home_rest` are the days since each team last played; overseas stadiums are recognised by name), with ESPN's public scoreboard laid over it for live scores, final status and the latest spreads.
- **EPA per play:** the nflverse play-by-play for the season, the same data rbsdm.com is built on. Regular season, pass and rush plays with an EPA value: offense by the team with the ball, defense by the team without it, over all plays, dropbacks and rushes. Offense higher is better, defense lower.
  - **Only each team's last 8 games count** (`LAST_GAMES` at the top of `update.py`). A bye doesn't use up one of the eight. A game joins once its plays are in the nflverse data, usually within hours of the final whistle; the team screen shows the weeks counted. Until a team has played more than 8, it is every game so far.
- **Out of the playoff race:** ESPN's standings mark each team that is eliminated from playoff contention. `update.py` reads them on every run and lists those teams in `data.json` (`eliminated`); the app puts the line through their names. It is ESPN's call, not a calculation of ours, so it follows the league's tiebreakers. If the standings can't be read, or answer for another season, the list from the last run stands.
- **Also in `data.json`, not shown by the app:** EPA per play over the whole season (the numbers rbsdm.com shows by default), and a DVOA-style rating over the same last 8 games (`dvoa_calc.py`: our own calculation built the way FTN describes DVOA, not FTN's numbers; run on the whole of the 2024 and 2025 seasons it landed within about three points of their published offense and defense numbers for the typical team). A copy of the app left open from before a switch keeps its numbers, and going from one set to another needs nothing rebuilt.
- **Logos:** ESPN, fetched once into `logos/`.

The app refreshes that file when it opens and when you tap Refresh. Bets, rankings and picks never leave the phone; the three dots back them up to one file for OneDrive and restore from it.

## How it is put together

| File | What it is |
| --- | --- |
| `index.html` | The whole app: screens, styles and logic in one file |
| `sw.js` | Lets the app open with no signal |
| `manifest.webmanifest` | The app's name and icon for the Home Screen |
| `apple-touch-icon.png`, `icon-512.png` | The football icon |
| `update.py` | Rebuilds `data/data.json` and fetches the logos |
| `dvoa_calc.py` | The DVOA-style calculation `update.py` runs (written to the data file, not shown) |
| `data/data.json` | Games, scores, spreads and EPA for the season |
| `logos/` | One PNG per team |

## Getting it back on a new phone

Nothing has to be rebuilt. The app is this folder's GitHub Pages address: `https://YOUR-USERNAME.github.io/Popcorn/football/`.

1. Open the address in Safari on the new iPhone.
2. Tap Share, then Add to Home Screen. Keep "Open as Web App" on and tap Add.
3. Open Football from the Home Screen.
4. Tap the three dots, choose "Restore from a backup" and pick `Football backup.json` from OneDrive.

## Changing the app

Ask Claude for the change with the GitHub connection on; it commits the new `index.html` here. The app picks it up the next time it opens with a connection.

## Credits

Data from nflverse and ESPN. The typeface is Jost, copyright 2020 The Jost Project Authors, used under the SIL Open Font License 1.1.
