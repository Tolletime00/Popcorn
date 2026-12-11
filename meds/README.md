# Meds

A dose timer for an iPhone or an iPad. Type in each medication and how often it can be taken (every so many minutes, hours or days, with an optional note for the dose). Each one gets a card with a **Take dose** button: tap it when you take a dose and a countdown starts to when the next one is due, with the clock time it will be ready, a bar that fills as the wait passes, and how long ago the last dose was. The countdowns move on by themselves, and when one reaches zero its card turns over to **Ready now**.

Before a dose is due the button reads **Take early** and takes two separate taps, so a stray tap doesn't restart the clock. Every dose you log can be undone for a few seconds from the message at the top.

Tap a card for that medication's page: where it stands, how many doses in the last 24 hours, and every dose by day, newest first, with the gap since the one before. Tap a dose to change its time or remove it; "Add a dose that wasn't logged" puts in one you forgot to tap; Edit changes the name, the timing or the note, or removes the medication.

It keeps time and nothing more. The timings are whatever was typed in, and it gives no medical advice.

It is a web app that lives on the Home Screen: no App Store, no Mac, nothing to pay for.

## How it is put together

| File | What it is |
| --- | --- |
| `index.html` | The whole app: screens, styles and logic in one file |
| `sw.js` | Lets the app open with no signal |
| `manifest.webmanifest` | The app's name and icon for the Home Screen |
| `apple-touch-icon.png`, `icon-512.png` | The capsule icon |

- **Hosting:** GitHub Pages serves this folder from the `popcorn` repository, next to the Movies app.
- **Your list and doses:** stored on the device, inside the Home Screen app. Nothing is sent anywhere. An iPhone and an iPad each keep their own list and their own timers: a dose logged on one does not show on the other.
- **Timekeeping:** every countdown is worked out from the stored moment of the last dose, so it is right however long the app was closed, and after the phone restarts.
- **No alerts:** a web app on the Home Screen cannot ring or notify while it is closed. Open it to see where each countdown stands.
- **No backup:** there is no backup file yet. Deleting the Meds icon from the Home Screen deletes the list and the dose history.

## Putting it on a phone or an iPad

The app is this folder's GitHub Pages address: `https://YOUR-USERNAME.github.io/Popcorn/meds/`.

1. Open the address in Safari.
2. Tap Share, then Add to Home Screen. Keep "Open as Web App" on and tap Add.
3. Open Meds from the Home Screen and add your medications.

## Changing the app

Ask Claude for the change with the GitHub connection on; it commits the new `index.html` here. The app picks it up the next time it opens with a connection. Close the app fully and open it again if it looks unchanged.

## Credits

The typeface is Jost, copyright 2020 The Jost Project Authors, used under the SIL Open Font License 1.1.
