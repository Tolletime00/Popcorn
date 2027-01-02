# Movies

This repository also holds the other apps, each in its own folder with its own notes (`<folder>/README.md`), and each one's address is the Movies address with the folder name on the end (`gym/`, `books/` and so on).

- **Gym** (`gym`), **Books** (`books`), **To-Do** (`todo`), **Football** (`football`), **Budget** (`budget`), **Meds** (`meds`, a dose timer: tap when you take a medication and a countdown shows when the next dose is due) and **Recipes** (`recipes`, a cookbook: recipes grouped by section and listed by name, each with a picture, a table of ingredients and amounts, numbered steps and notes; its Planner tab puts recipes on the days of a week and adds up the ingredients to buy). Gym and Budget take an iPad layout (a sidebar, dialogs) on a wide screen and keep the iPhone layout on a phone; the backup files move the data between the two. Meds sets its cards two across on an iPad, and Recipes lists two across there with a recipe's ingredients beside its steps. Football's scores, spreads and EPA are rebuilt every half hour by the `Football data` workflow in `.github/workflows`.
- Games for the kids, made for an iPad: **Bounce** (`bounce`, two-player paddles), **Air Hockey** (`hockey`), **Memory** (`memory`, pairs), **Bubbles** (`bubbles`, pop them), **Copy Cat** (`copycat`, repeat the colours), **Coloring** (`coloring`), **Numbers** (`numbers`), **Letters** (`letters`), **Shapes** (`shapes`, a shape sorter) **Pipes** (`pipes`, a Flow-style dot-connecting puzzle with fifty levels) and **Bricks** (`bricks`, a brick breaker with forty levels that start easy and end hard).

A personal movie-rating app for iPhone. Rate the movie you just watched on a six-level scale (1–5 Meh/Bad, boring to unwatchable; 6 Decent, solid airplane movie; 7 Good, worth streaming; 8 Great, worth renting; 9 Incredible, worth buying; 10 Personal Favorites), keep a searchable log (grouped by rating, newest year first, with any rating level hideable), see every rating in the order you made it with the last one on top (the Recent tab: each movie with its rating and the day it was rated; changing a rating from there or from the Log keeps its day and its place, rating the movie again from the Rate tab moves it to the top; after a restore, movies rated on the same day sit in the backup's order, because the backup keeps the day and not the time), keep a watchlist of movies to see (newest year first, each with its running time after the year and then its US film rating in a small tag, as in "2025 · 2h 18m" and "R", its genres and a synopsis; star a movie to pin it in a Starred section at the top), and ask Claude for recommendations based on what you have and haven't seen.

It is a web app that lives on the Home Screen. There is no App Store, no Mac and nothing to pay for.

## How it is put together

| File | What it is |
| --- | --- |
| `index.html` | The whole app: screens, styles and logic in one file |
| `sw.js` | Lets the app open with no signal |
| `manifest.webmanifest` | The app's name and icon for the Home Screen |
| `apple-touch-icon.png`, `icon-512.png` | The popcorn icon |

- **Hosting:** GitHub Pages serves these files from this repository for free.
- **Movie data and posters:** [TMDB](https://www.themoviedb.org). Each phone uses its owner's free TMDB API key, pasted into the app once. The key is stored on the phone, never in this repository. Running times and film ratings on the Watchlist come from TMDB too: each movie's are looked up once, together, and kept on the phone (they are not part of the backup; a restored watchlist looks them up again). A movie TMDB has no running time for yet shows only its year and is asked about again a day later; a movie not out before this year is re-checked once a week, since its running time and rating can still change. The rating is the US one (G, PG, PG-13, R, or the rarer NC-17), taken from the movie's US cinema release, or failing that from whichever other US release has one. A movie with no US rating on file, or one TMDB marks "NR", shows "n/a": it is asked about again a day later if it is not out before this year, and a month later if it is older. Ratings show on the Watchlist only, not on the other tabs or on a movie's own page.
- **Ratings and watchlist:** stored on the phone, inside the Home Screen app. They are not in this repository and never leave the phone except in the backup you save.
- **Backup:** Log, the three dots, "Back up" saves `Movie Ratings.csv` (Title, Year, Rating 5-10 where 5 is the "1–5" level, Date Rated, TMDB ID) and, if you have one, `Watchlist.csv` (Title, Year, Date Added, TMDB ID, Starred). Save them to OneDrive.
- **Recommendations:** the Recommend tab hands your request and your ratings to the Claude app.

## Getting it back on a new phone

Nothing has to be rebuilt. The app is this repository's GitHub Pages address.

1. Open the address in Safari on the new iPhone. It looks like `https://YOUR-USERNAME.github.io/popcorn/`.
2. Tap Share, then Add to Home Screen. Keep "Open as Web App" on and tap Add.
3. Open Movies from the Home Screen.
4. Paste your TMDB key. It is on themoviedb.org under Settings, then API (the one called API Key).
5. Go to Log, tap the three dots, choose "Restore from a backup" and pick `Movie Ratings.csv` and `Watchlist.csv` from OneDrive. If an old saved copy of the app ever folds the ratings back onto its 1 to 5 scale, the app notices (no rating here is ever under 5), sets each one back to its likeliest level marked "best guess", and restoring a backup puts them back exactly. Restoring only adds: a rating already on the phone stays as it is unless the backup rated that movie on a later day, a movie rated since the backup stays off the watchlist, and nothing on the phone is removed.

Two things to know:

- Deleting the Movies icon from the Home Screen deletes the ratings stored in it. Back up first.
- Ratings added in Safari and ratings added in the Home Screen app are kept separately. Always use the Home Screen app.

## Changing the app

Ask Claude for the change and give it `index.html` from this repository. Upload the new `index.html` here (Add file, Upload files, Commit changes). The app picks it up the next time it opens with a connection, usually within ten minutes. Close the app fully and open it again if it looks unchanged.

Earlier versions of the app used a 1 to 5 scale (Bad, Meh, Good, Great, Perfect), and before that 1 to 10. This version converts those ratings on its own the first time it opens, and again when an old backup file is restored: on the 1 to 5 scale, 5 becomes 10, 4 becomes 8, 3 becomes 6, and 1 and 2 become "1–5"; a 1 to 10 rating keeps its number, with anything under 5 landing in "1–5".

## Credits

This product uses the TMDB API but is not endorsed or certified by TMDB. TMDB's API is free for non-commercial use.

The typeface is Jost, copyright 2020 The Jost Project Authors, used under the SIL Open Font License 1.1.
