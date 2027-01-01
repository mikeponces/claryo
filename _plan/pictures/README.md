# The site's pictures of the app

Every picture under `assets/scene/` is drawn by the app itself, by a picture test, for one invented household in pesos. Each has a **night twin** at the same path under `assets/scene/night/`, drawn by the same test in the app's dark theme. `assets/js/theme.js` shows the twin when the visitor turns the site dark, and `_tests/night.test.mjs` fails when a picture has no twin.

So a picture is always retaken twice: once by day, once at night.

## Where things are

| | |
|---|---|
| The picture tests | `~/.cache/claryo-pictures/app/test/report_pictures/website_*.dart`, in a copy of the app, so a run in the app repo is never held up. `website_kit.dart` holds the household, the fonts and the two switches below |
| `peso_fonts.py` | Copies of the app's Figtree with a peso sign, which the tests need |
| `landing_pictures.py` | The landing page's pictures: the phone's five screens, the five pages, the household's two stills and films, and with `--ipad=` the six iPad pictures |
| `website_ipad_test.dart` | A spare of the copy's `test/report_pictures/website_ipad_test.dart`, kept here because the copy is a cache. Change both together |
| `walk_pages.py` | The Learn pages and their pictures. The lessons' words live in it |
| `cut_households.py` | The family cut out of Home, for the link preview (`assets/scene/family.webp`, day only) |
| `landing-desktop.jpg`, `landing-phone.jpg` | The landing page as built on 2026-12-29, for the record |

## Taking them again

Check first that no other `flutter test` is going. Run one test at a time.

1. The fonts, once: `uv run --no-project --with fonttools python _plan/pictures/peso_fonts.py ~/.cache/claryo-pictures/app/assets/google_fonts <fonts>`
2. In `~/.cache/claryo-pictures/app`, for each of `website_screens_test`, `website_learn_test`, `website_mocks_test`, `website_protection_test` and `website_budget_test`, into a folder of its own:

   ```bash
   flutter test --dart-define=REPORT_PICTURES=<folder> --dart-define=WEBSITE_FONTS=<fonts> --dart-define=WEBSITE_TODAY=2026-12-29T21:00:00 test/report_pictures/<test>.dart
   ```

   Then again into a second set of folders with `--dart-define=WEBSITE_DARK=true` added.
3. Day: `python3 -I _plan/pictures/landing_pictures.py <screens> <learn> <mocks>` and `python3 -I _plan/pictures/walk_pages.py <learn> <mocks> <protect> <budget>`.
4. Night: the same two commands with `--night` and the night folders. They write pictures only, under `assets/scene/night/`.
5. `node --test _tests/night.test.mjs`

**The iPad pictures** (the landing page's *Also on iPad*; 2027-01-01). Six screens on an iPad Air 11-inch, 1180 by 820 points. Three tabs stand upright: Cash Flow, Protection and Growth. A page behind each lies on its side: Expenses, Life Coverage with year 3 lit, and the Investment Portfolio with the dividend shares open.

1. In the copy, by day into one folder, then with `--dart-define=WEBSITE_DARK=true` into a second:

   ```bash
   flutter test --dart-define=REPORT_PICTURES=<folder> --dart-define=WEBSITE_FONTS=<fonts> --dart-define=WEBSITE_TODAY=2026-12-29T21:00:00 test/report_pictures/website_ipad_test.dart
   ```

2. `python3 -I _plan/pictures/landing_pictures.py --ipad=<day folder>`, then the same with `--night` and the night folder. They write `assets/scene/ipad-*.webp` and their night twins at their own points: 820 by 1180 upright, 1180 by 820 on its side. `index.html` states those sizes.
3. `node --test _tests/night.test.mjs`

`--dart-define=IPAD_YEAR=<n>` lights another year on Life's wall (0 lights none). A year past the fifth scrolls the settings out of the picture.

**One picture only:** add `--plain-name "<the test's name>"` to the Flutter command, and `--only=<name>` (`landing_pictures.py`) or `--only=<slug>` (`walk_pages.py`) to the script, so a folder needs only its own pictures.

**Words or tiles only:** `walk_pages.py` with no folders writes the lessons' words and cuts the tiles again from the pictures already here, and once more with `--night` for the night tiles. No Flutter run is needed. No tile's top or foot may cut a row, a label or a head (`COVERS`), and a lesson picture that ends mid-list is named in `FADES`.

## One household, one set of sums

Every picture is the same household, so a figure shown twice must agree. The Investment Portfolio's core (₱2,450,000) and Speculation (₱300,000) add up to the ₱2,750,000 that Projected Wealth starts from; the app counts neither the flat nor the valuables there. The holdings are `_portfolio` in the copy's `website_mocks_test.dart` (2026-12-31; before that the page showed a different household's ₱4,500,000).

The iPad pictures are this household too.

- **Expenses:** each paycheck of a calendar month spends a little over or under its ₱40,000 (`_swing`). The twelve add up to nothing, each kind keeps its share, and the index fund takes the other side. So the usual month is still ₱80,000, the shares are the same, and *Month by month* has a shape.
- **Investment Portfolio:** the Learn page's holdings as real accounts (`_holdings`): a core of ₱2,450,000, Valuables ₱250,000 and Speculation ₱300,000. The dividend shares are open in the right pane, with three ₱20,000 additions that come to their ₱500,000 and the household's own payouts (₱5,500 a month, as Growth says).

## Bringing the copy up to date

The copy is the app's `lib`, `test`, `assets`, `pubspec.*`, `analysis_options.yaml` and `dart_test.yaml`, with this folder's `website_*` tests in `test/report_pictures/`. To bring it up to the app as it stands: save the copy's `test/report_pictures/website_*` aside, remove the copy's `lib` and `assets`, `cp -c -Rp` the app's `lib`, `assets` and `test` in, copy the four loose files, and put the saved `website_*` back (the app repo holds older ones under the same names). When `pubspec.lock` is unchanged the copy's `.dart_tool` still holds; otherwise run `flutter pub get` there. Never copy a file that holds a token.

Last done on 2027-01-01, from the app's working tree on `e87b5aad` with run 15's uncommitted work. The copy as it was before (the app of 2026-12-29) is kept beside it at `~/.cache/claryo-pictures/app-before-run15`. After the update all seven `website_*` files still pass `flutter analyze`; only `website_ipad_test` has been run on the new copy.

## The two switches

- **`WEBSITE_DARK=true`** draws the app's dark theme: its night skies, the moon, lit windows.
- **`WEBSITE_TODAY`** is the day the pictures are drawn on. The household's paydays are dated back from it, so without it today's date is drawn into the pictures and a night picture taken on another day no longer matches its day picture. The day pictures now on the site were drawn on 2026-12-29.

Both were added to the copy's `website_kit.dart` on 2026-12-30. The app repo's own `test/report_pictures/` holds an older set of these tests without them.
