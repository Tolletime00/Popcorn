# Recipes

A cookbook of your own for an iPhone or an iPad. Recipes are grouped by section (Breakfast, Dinner, whatever you call them, in the order you put them) and listed by name under each one. There are two tabs. **Recipes** is the cookbook: the list is its home screen, a recipe opens on top of it, and the back arrow or the back-swipe returns to the list. A search box finds a recipe by its name or by an ingredient, and tapping a section's name folds it shut. **Planner** puts recipes on the days of a week and lists the ingredients those meals need.

Each recipe has a picture if you want one, then three parts:

- **Ingredients**, a table with the ingredient on the left and an amount on the right. The amount is optional and can be anything: "2 cups", "1 tsp", "a pinch".
- **Steps**, numbered in order.
- **Notes**.

## Writing a recipe

Tap the round + button, type a name, and pick a section or type a new one. In Ingredients and Steps a new empty row is always waiting at the end. Return moves on to the next box, × removes a row, and the six dots on the left drag a row to a new place. Pasting a list of several lines makes one row from each line: "2 cups flour" lands as flour with 2 cups beside it, and pasted steps lose their own numbers because the list numbers them.

A recipe needs only a name to be saved. What you are writing is kept as you type, so if the app closes half-way it opens again where you left off. Leaving with changes not saved asks first. "Delete recipe" takes two taps and can be undone for a few seconds.

## Pictures

Tap the picture box while writing a recipe. There are two ways to add one:

- **Take or choose a photo:** the camera or the photo library. A picture saved to Photos from a recipe website can be chosen here.
- **Search for a picture:** looks the dish up by name in Wikimedia Commons, a free picture library that needs no account. Tap a picture to use it; the photographer is credited under it on the recipe's page.

A web page like this one is not allowed to fetch the picture off another website's recipe page, which is why those go through Photos.

## Planner

The week runs Monday to Sunday. Tap + on a day and tap the recipes for it; a day takes as many meals as you like, and the same recipe can be on several days. Tap a meal to open its recipe, and × to take it off the day. "Clear" empties the week, with an Undo.

The **shopping list** is every ingredient those meals need, each listed once by name. Amounts are added up where they are in the same measure: 1 cup and 2 cups are 3 cups, and "2 tablespoons" counts with "1 tbsp". Where they are not (1 cup and 2 tbsp) they are shown side by side, and nothing is converted. Amounts that are not plain numbers ("a pinch", "to taste", "2-3") are listed as written, and "+ more" means a recipe uses the ingredient without saying how much. "Egg" and "Eggs" are one line; "Butter" and "Butter, softened" are two. A recipe that is on two days counts twice. Tap an ingredient to tick it off; the tick lapses if the amount needed changes.

On an iPhone the week and the shopping list are switched at the top of the tab. On an iPad they sit side by side, and the two tabs stand down the left edge.

## Sections

The three dots, then Sections: add, rename, drag into a new order, or delete. Deleting a section keeps its recipes; they move to Other, where recipes with no section are listed.

It is a web app that lives on the Home Screen: no App Store, no Mac, nothing to pay for.

## How it is put together

| File | What it is |
| --- | --- |
| `index.html` | The whole app: screens, styles and logic in one file |
| `sw.js` | Lets the app open with no signal |
| `manifest.webmanifest` | The app's name and icon for the Home Screen |
| `apple-touch-icon.png`, `icon-512.png` | The spoon-and-fork icon, white on black |

- **Hosting:** GitHub Pages serves this folder from the `popcorn` repository, next to the Movies app.
- **Your recipes:** stored on the device, inside the Home Screen app: the words in its local storage, the pictures in its database. Each picture is kept at no more than 1280 pixels across, with a small square copy for the list. An iPhone and an iPad each keep their own cookbook; the backup file moves it between them.
- **What leaves the device:** nothing, with one exception. If you search for a picture, the words you search for go to Wikimedia Commons, and the pictures it finds are loaded from there.
- **Backup:** the three dots, then "Back up", saves `Recipes backup.json`: one file with the sections, the recipes and their pictures, and the week's plan. Save it to OneDrive or Files. "Restore from a backup" adds whatever the device doesn't have. A recipe that is on both is replaced only when the backup's copy was changed later, and nothing on the device is ever deleted. The week's plan comes across when the device has none, or the file's was changed later, which is how a week planned on the iPad gets to the iPhone for the shop.
- **With no signal:** the app opens and everything works except the picture search.

Deleting the Recipes icon from the Home Screen deletes the recipes stored in it. Back up first.

## Putting it on a phone or an iPad

The app is this folder's GitHub Pages address: `https://YOUR-USERNAME.github.io/Popcorn/recipes/`.

1. Open the address in Safari.
2. Tap Share, then Add to Home Screen. Keep "Open as Web App" on and tap Add.
3. Open Recipes from the Home Screen. On a second device, restore `Recipes backup.json` from the three dots.

## Changing the app

Ask Claude for the change with the GitHub connection on; it commits the new `index.html` here. The app picks it up the next time it opens with a connection. Close the app fully and open it again if it looks unchanged.

## Credits

The typeface is Jost, copyright 2020 The Jost Project Authors, used under the SIL Open Font License 1.1.

Pictures found through the search come from [Wikimedia Commons](https://commons.wikimedia.org) and belong to their photographers, each under the licence shown with its credit.
