# Gym

A personal workout tracker for an iPad or an iPhone. On an iPad the four sections sit in a sidebar and stay put while you train; on an iPhone they are the tabs along the bottom. Same app, same address, same backup files. Set up your routines (the exercises you do, one to five sets of each, and a rep target or range like 8 to 12), then work through one and record the weight and reps of every set. Each set has its own lb / kg / bodyweight switch, so kilogram plates, pound dumbbells and pull-ups can share a workout. An exercise can track time instead of reps (the exercise's three dots, "Track time instead of reps"): a run or a row records minutes and seconds for each set. Two or three exercises in a row can be done as a superset (the same menu, "Superset with …", then "Add … to the superset" for a third); a workout then lists them as alternating rounds of A and B, or A, B and C. Last time's numbers are filled in for you, so logging a set is one tap unless something changed. Logging a set starts the rest timer in the top corner, which counts up until the next set is logged. A routine can also say how long to rest: under its name are two times, "Rest between sets" and "Rest between exercises", each in minutes and seconds and each optional. Where one is set, the timer counts down from it instead, with a line that runs out as it goes, and turns over to a green Go that shows how long ago the rest ended. Between sets applies while an exercise has sets left; between exercises applies once it is finished and another is still to come; in a superset the rest comes at the end of each round. Any exercise can have rest times of its own: each one has a Rest line that shows what applies to it (the routine's times in grey, its own in ink), and tapping it opens a time between its sets and a time after its last set. An exercise's own time comes first, longer or shorter; where it has none, the routine's is used, and a superset rests for the longest time set on any of its exercises. It is something to look at: there is no sound. The Workout screen lists the routines with the one that has waited longest first, until you drag them (by the two lines at the end of a row, or by holding one) into an order of your own; that order then holds, with new routines at the end.

It is a web app that lives on the Home Screen: no App Store, no Mac, nothing to pay for.

## How it is put together

| File | What it is |
| --- | --- |
| `index.html` | The whole app: screens, styles and logic in one file |
| `sw.js` | Lets the app open with no signal |
| `manifest.webmanifest` | The app's name and icon for the Home Screen |
| `apple-touch-icon.png`, `icon-512.png` | The dumbbell icon |

- **Hosting:** GitHub Pages serves this folder from the `popcorn` repository, next to the Movies app.
- **Routines, workouts and PR numbers:** stored on the device, inside the Home Screen app. Nothing is sent anywhere. An iPhone and an iPad each keep their own copy; the backup is how they move between them.
- **Backup:** History, the three dots, "Back up" saves `Workouts.csv` (one row per set: date, time, routine, exercise, set, weight, reps, unit — "bodyweight" when there was none — and the duration of a timed set as m:ss) and `Routines.csv` (routine, order, exercise, sets, reps or a range like 8-12, "with next" in the Superset column for each exercise done with the one below it (the first of a pair, the first two of three), a Type of "weight" or "time", the routine's two rest times in seconds, repeated on each of its rows, and each exercise's own two rest times). Once the PR section has a number in it, a third file comes with them: `PR.csv` (one row per lift: training max, goal, the unit, which is kg, and when it was last changed). Save them to OneDrive.

## PR

The fourth section is a table, in kilograms, for working out rep targets from a training max (TM). Pick a lift (Bench, Squat, Row, Incline or Deadlift), type its training max and, if you like, a goal. Each row of the table is one training max and the weight to lift for 2 to 8 reps:

| ×2 | ×3 | ×4 | ×5 | ×6 | ×7 | ×8 |
| --- | --- | --- | --- | --- | --- | --- |
| 95% | 92.5% | 90% | 87.5% | 85% | 82.5% | 80% |

- The row of your training max is filled in green and sits a few rows down the screen, so the training maxes just below and above it show too. The goal's row is ringed in green: scroll to it. The table runs from ten rows below the lower of the two to ten rows above the higher.
- Rows are 2.5 kg apart, and every weight is rounded to the nearest 2.5 kg, the smallest step kilogram plates allow, a half going up: 87.5% of 110 is 96.25 and shows as 97.5. A training max or goal that falls between rows (101, say) gets a row of its own. Whole and half kilos are set so that figures stand under figures.
- Each lift keeps its own two numbers. The table is in kilograms whatever the "usual weight unit" for workouts is. (For its first day it was in pounds, with a switch to kilograms: numbers typed then are kept exactly as typed and now read as kilograms, and a `PR.csv` saved then, naming lb, restores the same way.)
- Tapping a number box picks out the whole number, so typing replaces it. Tapping PR again in the tab bar brings the table back to the training max.
- On an iPhone the tabs are hidden while a workout is running, so the PR table can be read between workouts; on an iPad it is always in the sidebar.

## Moving it to an iPad (or a new iPhone)

Nothing has to be rebuilt. The app is this folder's GitHub Pages address: `https://YOUR-USERNAME.github.io/popcorn/gym/`.

1. On the iPhone: History, the three dots, Back up, and save `Workouts.csv` and `Routines.csv` (and `PR.csv`, if there is one) to OneDrive.
2. On the iPad: open the address in Safari, tap Share, then Add to Home Screen. Keep "Open as Web App" on and tap Add.
3. Open Gym from the Home Screen. The Workout screen offers "Restore from a backup": tap it and pick the spreadsheets from OneDrive (one at a time is fine too). Later on, the same thing is under History's three dots.

Restoring adds what is new and leaves what is already there, so it is safe to do more than once. A `Routines.csv` saved before rest times existed leaves the rest times on the device as they are, and one saved before an exercise could have its own leaves those as they are. A lift's PR numbers come over when the device has none for that lift, or when the file's were changed more recently than the device's; otherwise the device's stay. Deleting the Gym icon from the Home Screen deletes the routines, workouts and PR numbers stored in it. Back up first.

## Changing the app

Ask Claude for the change with the GitHub connection on; it commits the new `index.html` here. The app picks it up the next time it opens with a connection. Close the app fully and open it again if it looks unchanged.

## Credits

The typeface is Jost, copyright 2020 The Jost Project Authors, used under the SIL Open Font License 1.1.
