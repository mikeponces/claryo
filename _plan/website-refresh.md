# Website refresh — plan notes

**Status: brainstorm. Nothing here is approved to build yet.**
Started 2026-12-29. This folder starts with `_`, so GitHub Pages does not publish it. The repo is public, so the file can still be read on GitHub.

## The gate before any build (founder, 2026-12-29)

**No code is written until its mockup is approved**, the same way the app's runs work.

1. Claude makes a mockup of one section or one page.
2. The founder approves it or sends it back.
3. The approved mockup is written into this plan, with where its picture is kept.
4. Only then is that section or page built. The approved mockup is the spec. A departure from it is a question, not a choice.

**The built site uses the latest drawings in the mobile app** (founder, 2026-12-29). The mockups hold older ones, cut from past runs' picture folders, and he accepted that for the discussion only. An approved mockup settles the layout, the order and how it behaves. It does not settle the drawing inside it. Before a section is built, every picture in it is taken again from the app as it stands that day.

## Approved mockups

### 1. The landing page's opening — approved 2026-12-29

**The spec is `_plan/mockups/01-opening/b.html`.** Its story, the two ways that lost and the founder's words are under *Mockups in review*, mockup 1.

- One iPhone holding the app's own picture, the words on its left, the logo's blocks on its right.
- The blocks in the logo's order, top to bottom: Growth, Protection, Cash Flow, Budget. Home apart under them, as the app's round home button. The open one is dark.
- It starts on Home and turns by itself: Budget, Cash Flow, Protection, Growth, 3.6 seconds a tab. A tap on a block jumps there. Under reduce motion it stays on Home.
- The page stands on the open tab's sky and changes with it.
- The header carries the logo, Learn and Support. Tools is gone.
- At phone width: the words, then the iPhone with the blocks stacked beside it in the same order.
- The opening stays light. Detail, questions and benefits go in the sections below.

Still open inside it, drawn with Claude's picks: the family's names, white words on the blocks against the site's contrast rule, and red steps on Home. The pictures are stand-ins until one household's figures are settled (decision D). The words are today's hero copy until the copy pass.

### 2. Under the opening: the household and the order — approved 2026-12-29

**The spec is `_plan/mockups/02-order/c.html`.** Its story, the two ways that lost and the founder's words are under *Mockups in review*, mockup 2. He approved the revised picture with *"mockup 2 c is a lot better, thank you"*.

- The words and the household side by side as one centred pair, close together.
- The household stands free on the page's ground: no box, no sky of its own, a soft shadow under their feet, their names under them.
- Under the pair, Home's own card, *First things first*, as wide as the pair, so the family's feet stand on it.
- The six steps run in one line across, left to right, each with its mark, its figure and its tab's block. Each step is a link to its part of the page.
- At phone width: the words, the household, then the steps as a list down the card.
- Nothing moves in this section.

Still open inside it: the words are today's *Built for breadwinners* heading and paragraph until the copy pass. The household needs drawing with no background, from the app's latest drawings.

### 3. The drilldown pages — approved 2026-12-29

**The spec is `_plan/mockups/03-pages/a.html`.** The founder picked A with no changes (*"It's A for me"*), over Claude's pick of C. How the section came about and the two ways that lost are under *Mockups in review*, mockup 3.

- Five pages side by side in the app's order: a paycheck's plan, the emergency fund, life coverage, projected wealth, the portfolio's core and satellites.
- Each stands under its pillar's block and the question it answers.
- Each screen is the page's first screen and fades out at the foot, because the page goes on.
- Each is a door to its pillar's Learn page.
- Nothing moves. At phone width the row is swiped sideways inside the section; the page itself never scrolls sideways.

**The Emergency Fund page stands for Cash Flow** (founder, 2026-12-29), in place of consumer debt: *"the consumer debt looks cooler, but the EF page is what's easier to grasp i think for the user, and more applicable. I think we should go with the EF one."* He chose it from three set side by side in `_plan/mockups/03-pages-cash/` (Consumer Debt, Emergency Fund, Earmarks; Claude's pick was Earmarks). `03-pages/a.html` now carries it, under the placeholder question *How many months could we last?*

Still open inside it: every word is Claude's placeholder until the copy pass.

### 4. What changes, then the download — approved 2026-12-29

**The spec is `_plan/mockups/04-change-c/p3.html`.** It took three rounds: way B of three, then B2's table with B3's download, then P3's pictures (*"I think P3 is the way to go"*). The rounds, the ways that lost and the founder's words are under *Mockups in review*, mockup 4.

- A heading and one line, centred. Under them one white card with two columns and four rows, one row per pillar in the app's order: Budget, Cash Flow, Protection, Growth.
- Left, the worry as the breadwinner thinks it. Right, what Claryo shows for it, under the pillar's name on its colour.
- Between them, in a circle ringed in the pillar's colour, the figure the answer talks about, in its unit: planned, months, years, days. The figures are the sample household's.
- Under the card, the download: the household stands in a band on Home's sky, rising over its top edge, with their names under them. Beside them the heading, the price line (₱999, paid once) and the two store badges.
- The household is the one he named: dad, mom, a small child, a bigger child, one grandparent, one dog.
- Nothing moves. At phone width each row is the figure, then the worry over the answer; the household stands above the download's words.

The words are Abby's second set, her pick, which the founder called strong and has seen in every round. They are not signed off line by line; that is the copy pass.

Still open inside it: the four figures must be the same household's figures as everywhere else on the page (see *Fixes held for the end*). The badges against the hidden-badges rule is open decision E.

### 5. Questions, and the price — approved 2026-12-29

**The spec is `_plan/mockups/05-questions-a/a1.html`.** The founder picked way A (*"A for FAQ but open for better execution if possible"*), then build A1 of the two better builds (*"A1 for the FAQ"*). The ways and builds that lost are under *Mockups in review*, mockup 5.

- One list of questions that open on a tap, on the page's own ground. The heading sits to the left of the list; at phone width it sits above it.
- The price is the first question and stands open. Its answer leads with the figure, ₱999, paid once, then one sentence, then four facts as ticks: no subscription, no in-app purchases, every feature open, updates included.
- Under the heading is a way to write to us for what the list leaves out, with the email address as a button. At phone width it moves under the list.
- The other six questions and answers are today's site, word for word, until the copy pass.

Still open inside it: the price answer's last sentence depends on open decision F. The retired words in today's answers are listed under *Mockups in review*, mockup 5, for the copy pass. 

## The build — at the root (2026-12-29)

**The page is `index.html` now** (founder, 2026-12-29: *"move it to root and apply these fixes"*). It was first built at `next/index.html`, a call Claude made without asking; the founder deployed it there, looked, and moved it. `next/` is gone, the old page is in git history, and the iPad strip left with it. What follows under *First built at a preview address* is the record of that first build; where it disagrees with this part, this part is the page.

**His five fixes, as built**

1. **Home's card in the phone matches the card under the opening.** Home is now drawn in the page, as an SVG on a 390-point screen, where it was an older picture. Same title, same six step names, same figures. The other four tabs are still pictures.
2. **The family of four stands in section 2**, the same four as in the phone. The grandmother and the dog stand only at the download. The four's name tags are drawn by the page: the older picture had tagged the boy Mia and the girl Leo, so the page tags the boy Leo and the girl Mia, as the download does.
3. **Built for breadwinners is about the paycheck system** (his words: *"we talk about the paycheck system here, not just the planning of a paycheck. it's about knowing where the next peso should go and planning ahead of time as well"*). Abby's paragraph, her pick of three: *"You carry financial responsibility for a household, on one income or two. With a paycheck system, you settle two things ahead of time: what each paycheck does before it arrives, and where the next peso goes. The six steps below are the order."*
4. **Section 4 talks about the system** (his words: *"four worries our system puts to rest. I think we should talk more about system, and plan is secondary. 'every job you gave it, before it arrived' - what kind of slop is that?"*). The line under the heading is his: *Four worries our system puts to rest.* The right-hand column is labelled *With our system*. Abby rewrote all four right-hand lines as whole sentences with Claryo as the subject, her pick of two sets: *Claryo shows how much of each paycheck you gave a job. / Claryo counts the months your emergency fund would last. / Claryo counts the years your life coverage supports them. / Claryo counts the days a month your assets pay the bills.* The lesson for the copy pass: no fragments, no lines a reader has to solve.
5. **Every question starts closed.**

**Abby's other versions** (not used). Paragraph: *"…That income is limited, so you run it through a system. You plan each paycheck before it arrives, and six steps, in order, show where the next peso goes."* and one that names the order in words. Section 4, with the reader as the subject: heading *Know where your household stands*, label *With the system*, lines *You give every peso a job before payday. / You see how many months your emergency fund would last. / You see how many years your life coverage supports them. / You see how many days a month your assets pay the bills.* Her caution stands: the heading says *covered* over a sample that shows 12 of 15 years.

**The sweep of the landing page's code and assets** (his ask: *"a full sweep cleanup of our landing page codebase"*)

- The old page went whole: 3,016 lines became 736, 287 KB became 59 KB. With it went its second copy of the currency script, its sprite of some forty glyphs, the motion script and the iPad strip.
- Every rule in the new page's stylesheet matches something in the page, except the store badges' three rules, which are kept on purpose beside the commented-out badges. No id is unused.
- Every file under `assets/` is referred to by a page, apart from the fonts' licence. `assets/scene/home.webp` went with fix 1; `family.webp` came in.
- The first load is now 416 KB before fonts.
- One comment the move made untrue was corrected (`_includes/glyphs.html` said its glyphs were copies of the landing page's sprite).
- The two whole-page pictures of the preview were removed from `_plan/pictures/`.
- Checked after the sweep: the Pages build serves `index.html` byte for byte; `links.test.mjs` passes on all 20 pages; `calc_math.test.mjs` passes (101), both run again after the word change; 1280 and 390 wide render with no sideways scroll and no console errors.
- Not touched in that pass: the shared header and footer, the guides, the 404 page and the tool pages. Tools left them later the same day (below).

**"Cover" left the website** (founder, 2026-12-29: *"I hate the 'cover' your household. it's supposed to be 'protect'. cover is such an awkward word … 'covered' is fine"*). The rule: never the bare word. The verb is *protect*, the noun is *coverage*, and *covered* stays.

- Landing page: *Cover your household* became *Protect your household* in the phone's card and in section 2; *It covers three pillars* became *It has three pillars*.
- Other pages, one line each: the life insurance guide (*the adult they protect*), the emergency fund guide (*would pay for*), the emergency fund calculator's description (*holds*), the critical illness calculator (*the part nothing pays for*), the life coverage calculator (*A short span to protect*, *A long span to protect*).
- Left alone: the address `/tools/life-cover/` (public, linked from outside), and code comments and names.
- The app still says *Cover your household*. Its sweep is on the Lens refactor sweep session's agenda, to run after run 10 closes, with the rule going into Abby's file. Until then the site is ahead of the app on this word.

**The order of the six steps** (founder, 2026-12-29: *"the order of the timeline is incorrect - it must be budget below, to follow the logo"*). This is what his earlier *"order of the timeline is wrong"* meant. Wherever the steps stand in a column, Budget is at the foot and they climb to Growth, as the logo's blocks do: in the phone's Home card, and in section 2's card at phone width. Across a desktop the card still reads left to right from Budget. The source order of the list stays the order to build in. The app's own Home stands the same way today.

**The six recommendations, answered** (founder, 2026-12-29: okay to five, and *"i think php is fine"*)

1. **Tools is out of the rest of the site.** The shared header reads Learn and Support, the footer has three columns, the guides have no door to a calculator, and the 404 page lists Home and Learn. Each of the seven tool addresses is now a small plain page that forwards to its guide (emergency fund, life coverage, critical illness, debt payoff) or to Learn (investment rate, projected wealth, the tools index); they are `noindex` and out of the sitemap. `_layouts/tool.html` is gone. `calc-math.js` and its tests stay, and three guides still load it. The calculators' styles in `_includes/steps-style.html` and the form half of `steps.js` are left in place for when the calculators return.
2. **Six of the nine pictures are retaken from the app** (2026-12-29, evening; founder: *"do it here and if you can, can you ask run 10 to pause for a bit"*). Run 10 held for about twenty minutes and was released. See *The pictures, retaken* below. The other three wait for run 10 to build their pages.
3. **The link preview picture is redrawn** (`_og/og-image.html` → `assets/og-image.png`): Home's sky, the same words, and the family of four where the four blocks stood.
4. **`_plan/mockups/` is trimmed from 39 MB to 6.3 MB.** Kept: each folder's `src/` and `img/`, `shared/`, `build.py`, and the decision sheets, now `sheet.jpg`. Removed and ignored by git: the built pages and the `pictures/` the sheets are laid out from; `build.py <folder>` makes them again (checked on `05-questions-a`). Where this plan names a spec such as `01-opening/b.html`, build its folder to get the file. The 39 MB stays in the repo's history.
5. **The page stays in pesos for every visitor** (*"i think php is fine"*). This settles open decision F and the currency question: ₱999 and *peso* for everyone, no currency script on the landing page. The guides keep theirs.
6. **Section 3's words are Abby's**, her pick of two sets: the line *Every place drawn on a tab opens its own page. Here are five of them.* and the questions *Where will this paycheck go? / Is our emergency fund big enough? / How long is my family covered? / What could my investments grow to? / What is my portfolio made of?* The heading stayed. Her other set: *Each question has its own page*, with *Where does this paycheck go? / How many months do we have saved? / Do I have enough life coverage? / What will my investments be worth? / What am I invested in?*

One more retired name went with the guides' layout: its line about the app said *cash reserves, protection and growth* and now says *cash flow, protection and growth*.

Checked after all of it: the Pages build serves `index.html` byte for byte and leaves `_plan/` out; `links.test.mjs` passes on all 20 pages; `calc_math.test.mjs` passes (101); at 1280 and 390 wide the steps stand in the new order with no sideways scroll and no console errors; `/tools/life-cover/` lands on the life insurance guide.

### The pictures, retaken (2026-12-29)

**How.** One new test in the app repo, `test/report_pictures/website_screens_test.dart` (that folder is ignored by git, so it shows in no diff; it is meant to stay). It opens the app's own router on one invented household and writes each screen as a bare 780×1688 phone. Nothing else in the app repo was touched. To take them again:

1. `python3 -I _plan/pictures/peso_fonts.py <app repo>/assets/google_fonts <fonts folder>` (needs fontTools). Figtree has no peso sign and a Flutter test has no system font to fall back on, so "₱" drew as a blank box. The script makes copies of the five font files with a peso sign built from the font's own P and two bars. A phone draws the sign from its own system font, so the pictures' peso sign is close to a phone's, not identical.
2. In the app repo: `flutter test --dart-define=REPORT_PICTURES=<folder> --dart-define=WEBSITE_FONTS=<fonts folder> test/report_pictures/website_screens_test.dart`.
3. Convert the PNGs to WebP at quality 86 into `assets/scene/`, then `python3 -I _plan/pictures/cut_households.py <folder>` for the two family pictures.

**The household**, in pesos: Marco (first drawn as Michael) and Maria, their daughter Mia and son Leo. Two paychecks of ₱60,000 a month, every one planned, and ₱16,800 a month from a rental flat, shares and bonds. ₱336,000 in the emergency fund, ₱164,000 owed on a car loan and a card, a ₱9.66M life policy against a goal of 15 years.

**What the app works out for them, and what the page now says in its own words** (Home's card in the phone, section 2's card, section 4's circles):

| Step | The app's figure |
|---|---|
| Give every peso a job | Planned |
| Clear consumer debt | 1.2 months of income |
| Hold a 3 to 6 month emergency fund | 4.2 months of expenses |
| Protect your household | 12 of 15 years |
| Invest 15% of your income | 15.8% |
| Let assets pay the bills | 6 of 30 days |

Two figures changed on the page to match: investing was 18.8% and is 15.8%, and the days were 18 of 30 and are 6 of 30. Six days suits a household that still owes on a card; eighteen did not.

**Retaken, from the app as it stands:** the Budget, Cash Flow, Protection and Growth tabs, a paycheck's page, and the life coverage page. **Also from the app now:** the family of four and the household of six are cut from the app's own Home (`family.webp`, `household.webp`), where they were stand-ins joined from older pictures. The six are the same four with a grandmother and the dog; both children are the size the app draws them, so there is no "small child".

**Not retaken:** the Emergency Fund, projected wealth and investment portfolio pictures. Their Scene designs exist only as run 10's mockups; the app's own pages are still the older design (run 10 items 21, 27 and 28, pending). They stay as the mockup pictures, in dollars, until those pages are built. So two of the five page pictures are in pesos and three in dollars.

**The app's Home already lists Budget at the foot and Growth at the top**, which is the order the founder asked the page for. The app's Home still says *Cover your household* and titles the household by the display name; the page's drawn Home says *Protect your household* and *Sanchez Family*.

**Title case** (founder, by relay from the Lens refactor sweep session, 2026-12-29: page titles with each word capitalized, applied to the app, and to the website now if possible). Every app page title on the website is inside a picture, so it changes when the app's title does and the test is run again. Told to the sweep session: *Emergency Fund*, *Investment Portfolio*, *Your Projected Wealth*, *Your Life Coverage* (with a name, *Michael's Life Coverage*). Open: whether the website's own guide titles go to title case now or follow the app's walks.

Checked after the retake: the Pages build serves `index.html` byte for byte; `links.test.mjs` passes on all 20 pages; `calc_math.test.mjs` passes (101); 1280 and 390 wide, no sideways scroll, no console errors, no broken picture. The first load is 400 KB before fonts.

### The household's three pictures, two of them moving (2026-12-29, late)

The founder's ask: *"can the built for breadwinners family be in the background of them walking. and the download family be in the couch? so that we showcase all family backgrounds? and can they move? if not it's fine"*. And: *"find another name for 'michael'"*, then *"Marco"*.

- **Marco, not Michael,** in every picture and every tag. The surname stays Sanchez; he asked only for the first name. The footer's copyright line is his own name and is untouched.
- **The page now shows all three of Home's pictures of the household.** The portrait is in the phone's Home (the four). *Walking together* is beside *Built for breadwinners* (the four; the app draws it for up to four). *At home*, on the couch, is at the download (the four, a grandmother and the dog; the app draws it for up to seven).
- **They move.** Each scene is a still (`walking.webp`, `at-home.webp`) and eight seconds of the app's own drawing at rest as a silent loop (`walking.mp4` 168 KB, `at-home.mp4` 103 KB). The loop is fetched only when its picture nears the screen and only with motion; once it plays it takes the still's place, and it stops off screen. Reduce motion, no scripts, or a phone that will not play it all keep the still. Eight seconds is five of the adults' paces and eight of the children's, so the walk loops with no jump; the couch has no fixed beat, so its last frames ease back into the first.
- **Each scene fades into the page at its edges,** so neither stands in a box. The household no longer rises over the download band's top edge, as approved mockup 4 had it: a scene with its own room does not overhang cleanly. The cut-out of the six is gone from the page (`household.webp` deleted); the cut-out of the four stays for the phone and the link preview.
- **How the films are made:** the same test writes 96 whole-phone frames of each (`film-walking/`, `film-at-home/` under the pictures folder); each scene is cropped out (walking: rows 250 to 724 of the 2x frame; at home: rows 330 to 730) and encoded with `ffmpeg -framerate 12 … -c:v libx264 -preset slow -tune animation -crf 27 -pix_fmt yuv420p -movflags +faststart`.
- **Run 10 held a second time** (about fifteen minutes) and was released. It suggested a copy of the app outside the repo for any further retakes, so that it need not stop a builder; that copy is not set up yet.

Checked: both loops load, play and give way to the still off screen (read from the page in the browser at 1280 and 390 wide); no sideways scroll, no console errors; the Pages build serves `index.html` byte for byte; `links.test.mjs` passes on all 20 pages; `calc_math.test.mjs` passes (101). The first load is still 400 KB before fonts; all pictures and both loops together are 1.0 MB. Not checked: an iPhone's Safari, where a silent autoplaying loop is the usual risk, and how the motion feels.

### First built at a preview address

The founder asked for the landing page to be built so he can deploy and observe, with Learn and the rest parked until the landing page is good. **It is built at `next/index.html`, served at `claryoapp.com/next/`,** and the live `index.html` is untouched. The preview is marked `noindex`, is linked from nowhere and is not in the sitemap.

Why a preview address and not the live page: the gate's own rule says every picture is taken again from the app before a section is built, and Claude cannot take them (no simulator driving, no Flutter commands beside a run). The page therefore carries the mockups' stand-in pictures. It is fit to observe, not to replace the live page.

**What is in it**

- One hand-written file, one inline `<style>`, three small scripts (the opening's loop, the questions' open and close as on the live page, the header's hairline). No framework, no third-party request.
- Pictures in `assets/scene/` (11 files, 828 KB with the page). The first load is 456 KB before fonts, under the 500 KB budget; everything under the opening loads lazily.
- The five approved sections in their numbered order, so the page ends on the questions, as today's page does. Moving the download last is one block.
- The header is the site's sticky bar with Learn and Support; over the opening's sky it stands clear until the page scrolls. The footer has three columns. Tools is in neither.

**Fixes held for the end, as built**

- Done: the card's title is *Foundation first*; the fund's step is *Hold a 3 to 6 month emergency fund*; the first step is *Give every peso a job* (the app's `everyUnitAJob`, in the page's authoring currency).
- Done in the page's own words: one set of figures. Home's card and section 4's circles both say 4.2 months, 12 of 15 years and 18 of 30 days. Section 4's approved circle said 31.7 years; it now says 12 of 15 years to agree with the card.
- Done where the household is drawn by the page: the six stand in section 2 and at the download.
- Not done, because they are inside pictures: the opening's Home picture still shows the family of four, the old card title and other figures; the five drilldown pictures carry their own figures, in dollars.
- Not changed: the order of the six steps. It is the app's own order. The founder's note that it is wrong is still unanswered.

**Words changed while building** (each is a retired name, per Abby's flags)

- The opening's line: *cash reserves, protection, growth* became *cash flow, protection, growth*, the three pillars' names.
- Questions: *Cash Flow (your cash reserves and debt)* became *(your emergency fund and debt)*; *withdraw the difference from your cash reserves … replenish your reserves again* became *from your emergency fund … replenish the fund*.
- Left as written and still flagged: *Each tab also has a short tutorial* (Home has none) and *Settings › Support* (not confirmed).

**Where the build departs from a mockup**

- The email sign-up is the live page's own door, in the opening and at the download. The mockups drew a plain dark pill in the opening and the store badges at the download. The badges are in the file, commented out, under the founder's rule of 2026-11-15.
- Home's steps and the five pages are not links. Their Learn pages are parked, and the site never ships a dead link.
- Each tab's line beside the phone is real text in the page (all five show without scripts), not text a script writes.
- The sky changes by fading one layer over another, since the site animates only `transform` and `opacity`.

**Checked** (2026-12-29, in the browser pane and with the site's tests)

- 1280, 820, 390 and 346 wide: every section renders as approved, with no sideways scroll at any of them. The pane would not go narrower than 346; at 320 the phone column shrinks by rule and was not seen.
- The opening turns by itself, a block shows its tab, the sky and the line follow; a question opens and closes. No console errors.
- The Pages build publishes `next/index.html` byte for byte. `links.test.mjs` passes on all 21 pages, the new one included. `calc_math.test.mjs` passes (101).
- Not checked: reduce motion and scripts off (reasoned from the CSS, not seen), Safari on an iPhone, and how the motion feels. Those are the founder's on the deployed page.

**Still owed, now that it is the live page**

1. Every picture retaken from the app as it stands, with the household of six and one set of figures, in pesos or with no currency in view.
2. The site's currency script, if any figure with a currency is left in the page's own text.
3. ~~The canonical, Open Graph and JSON-LD blocks come over, `noindex` goes, and the `../` in every path goes.~~ Done with the move.
4. Tools leaves the rest of the site (see *Removing Tools*), and the layout's header and footer change to match this page's.
5. The copy pass with Abby: section 3's heading, line and five questions are still Claude's placeholders.
6. The `tech-website` skill in the app repo is brought up to date, once no run is executing there.

## Fixes held for the end (founder, 2026-12-29)

Seen in the mockups, to be put right in one pass after every section is approved. None reopens an approval.

1. **The card's title is `Foundation first`,** not *First things first*. The app changed it on 2026-12-27 (`kStepsTitle` in `lib/core/home_words.dart`). Mockups 1 and 2 carry the old title, from an older picture.
2. **The order of the steps along the line is wrong** (his words: *"order of the timeline is wrong"*). Which order he means is not known yet. The mockup runs job, debt, emergency fund, coverage, invest, assets pay the bills, which is also the app's own order today (`HomeStepId` in `lib/domain/home_overview.dart`). Ask him before fixing.
3. **One step's name has changed in the app:** *Hold a 3 to 6 month emergency fund*, where the mockups say *Hold 3 to 6 months of cash*. Found while checking point 1.

4. **One household on the whole page.** The download shows the six the founder named. The opening and section 2 still show a family of four from older pictures. Settled point 7 already says one household for the whole site, so the six replace the four there too.
5. **One set of figures on the whole page.** The stand-in pictures disagree: section 4's circles say 4.2 months, 31.7 years and 18 of 30 days, while section 2's card says 6.0 months, 12 of 15 years and 6 of 30 days. Every figure must come from the one sample household (open decision D).
6. **Retired words in today's copy**, listed under *Mockups in review*, mockup 5.

These are cases of the rule in the gate: the built site uses the app's latest drawings and words.

## Mockups in review

Mockups live in `_plan/mockups/`. Each folder holds:

- `a.html`, `b.html`, … one way each, **self-contained**, so it opens whole from the file pane, a browser or a server. These are built files: don't edit them.
- `sheet.png`, the decision sheet: every way at 1280 by 800 and at 390 by 844.
- `src/`, what the ways are built from, and `pictures/`, each way's own picture.

Rebuild a folder with `python3 -I _plan/mockups/build.py 02-order`. A folder's `sheet.json` may set `desktop_h` and `phone_h` for taller windows, so a whole section shows. It needs Chrome and Pillow. (The first ways linked their stylesheet and pictures as separate files, and the file pane showed them bare. Founder's screenshot, 2026-12-29.)
Their pictures are the app's own renders, cut from the runs' picture folders in the app repo. They come from different sample data, so figures disagree between tabs. The built site needs one household (decision D).

| # | Screen | Folder | Shown | State |
|---|---|---|---|---|
| 1 | The landing page's opening | `mockups/01-opening/` | 2026-12-29 | **Approved**, way B with his two changes |
| 2 | Under the opening: the household and the order | `mockups/02-order/` | 2026-12-29 | **Approved**, way C with his two changes |
| 3 | The drilldown pages | `mockups/03-pages/`, then `mockups/03-pages-cash/` | 2026-12-29 | **Approved**, way A, with the Emergency Fund page for Cash Flow |
| 4 | What changes, then the download | `mockups/04-change/`, then `mockups/04-change-b/` | 2026-12-29 | **Approved**: B2's table, B3's download, P3's figures (`mockups/04-change-c/p3.html`) |
| 6 | Learn: the Protection page | `mockups/06-protection/` | 2026-12-29 | **Approved**, way B, and built at `learn/protection/` |
| 5 | Questions, and the price | `mockups/05-questions/`, then `mockups/05-questions-a/` | 2026-12-29 | **Approved**, way A in build A1 |

**Mockup 1, three ways.** A: the household first, the family on Home's sky over the app's "First things first" card, each step a link (Claude's pick). B: one phone turning through Home and the four tabs, the logo's blocks beside it, the page on each tab's sky. C: all five phones side by side on the plain ground.

**The founder picked B** (2026-12-29): *"not too much info all at once, and we can use the rest of the landing page below to add more details, answer questions, and showcase even more benefits users can derive."* A and C lost and stay in the folder as the record.

His two changes, both applied to `b.html`:

1. The picture sits in the body of a phone, like an iPhone.
2. The blocks beside the phone follow the logo's order, top to bottom: Growth, Protection, Cash Flow, Budget. Home is not one of the logo's blocks, so it stands apart under them as the app's home button.

How it turns: it starts on Home, then climbs the logo from the bottom (Budget, Cash Flow, Protection, Growth), 3.6 seconds a tab. That is the app's order: Cash Flow funds Protection, which enables Growth. Under reduce motion it stays on Home.

What this sets for the rest of the page: the opening stays light. Detail, questions and benefits go in the sections below it.

Not settled, drawn with Claude's picks for now: the family keeps the app's first names (Michael, Maria, Mia, Leo); the blocks carry white words as in the app, against the site's contrast rule; the opening shows the household mid-journey, with red steps.

**Mockup 2, three ways.** The founder agreed the section (2026-12-29: *"that's a good idea. make us some options"*): the household and the order, reusing mockup 1's way A. All three keep today's *Built for breadwinners* heading and paragraph and Home's six steps with their figures.

- A: the family under the words, and Home's own card beside them, six steps down a line, each with its tab's block.
- B: the family on top and the logo's four blocks under them like floors, numbered from the bottom, each block's steps beside it (Claude's pick). Its line "Your household stands on four blocks. Start at the bottom." is Claude's placeholder, not copy.
- C: the words and the family side by side, then the six steps in one line across. On a phone it is the same list as A.

**The founder picked C** (2026-12-29), over Claude's pick of B: *"C is my pick, but can you have the household blend into the background, not be in a box or something? also it can be a bit closer to the breadwinner text."* A and B lost and stay in the folder as the record.

His two changes, both applied to `c.html`:

1. The household stands free on the page's ground, with no box and no sky of its own. A soft shadow sits under their feet.
2. The family stands close beside the words. The pair is centred, and the card under them is as wide as the pair, so the family's feet stand on it.

The cut-out is a stand-in made from Home's picture (`src/cutout.py`); one white shoe came out faint. The built page needs the household drawn with no background.

**Mockup 3, three ways.** How the section came about (2026-12-29): the founder asked whether the landing page needs to showcase each pillar at all, or whether Learn does that. Claude's answer was to drop the four pillar sections, since the opening and the steps line already show the tabs. He then proposed showing drilldown pages instead: the budget plan page (*"showing the water gate and flows"*), the core and satellite page, the projection pages (insurance and projected wealth), and one Cash Flow page (*"earmark and/or consumer debt"*).

Five pages, in the app's order, each under the question it answers: a paycheck's plan, consumer debt, life coverage, projected wealth, the portfolio's core and satellites. Claude picked consumer debt over earmark. Each page is a door to its pillar's Learn page. Every word in the mockup is Claude's placeholder.

- A: all five in a row, each screen fading out at the foot. Nothing moves. On a phone the row is swiped.
- B: the five questions as a list beside one iPhone that turns through them by itself.
- C: the plan page large with its words, the other four beside it two by two. Nothing moves (Claude's pick).

**Mockup 4, three ways.** The founder's brief (2026-12-29): *"a more emotional hit - talk about benefits, changes in their lives, questions and problems they wont have to worry about any more? then we hit them with a download button?"* Four worries, one per pillar in the app's order, each with what replaces it, then the download with the price. Every word is Claude's placeholder, drawn from `docs/philosophy.md` (*"The fear is failing the household. The aspiration is knowing it's covered."*).

- A: each worry struck through, what replaces it under a green check, the download in a white card beside the list.
- B: one white card, two columns, *Without a plan* against *With Claryo*, the download centred under it.
- C: the page turns to night, the family at rest in the middle, the four in a row under their feet, the download on the same sky (Claude's pick).

**The founder picked B** (2026-12-29), over Claude's pick of C: *"B for benefits, but we need a bit more personality, cause FAQ is already plain. the copy here is strong too, but let abby do better."* A and C lost and stay in `04-change/` as the record.

**B, three takes for personality** (`mockups/04-change-b/`, waiting for his pick). The two columns and the four rows stay. Each take puts the personality in a different place, and they can be combined.

- B1, night and day: the two columns become two skies. The worry is the thought at night, the answer is the household by day under its pillar's block, and the family stands on the day side.
- B2, the four places: each row turns on its tab's own drawing (the land, the island, the house, the orchard), with the pillar's name over the answer.
- B3, the household at the door: the table stays quiet with the pillar blocks for marks, and the family stands in the download block on Home's sky.

**Abby's words** (2026-12-29) are in all three takes. She wrote three sets and picked the second. She checked each line against the app: Growth's tab reads *Your portfolio now pays for 18 of 30 days*, and the life coverage page states years funded against the years asked. She changed three of Claude's answers because they promised an outcome or hid who acts (*already set aside*, *pay for more days*, *has a job before it arrives*). The founder has not picked a set yet.

| | Quiet and plain | Warmer, the thought itself (Abby's pick, in the mockup) | Sharper |
|---|---|---|---|
| Heading | Know where your household stands | Know your household is covered | Trade the worry for a number |
| Line under it | Four worries, and what Claryo shows for each. | Four worries a plan puts to rest. | Four questions, each with a figure you can check. |
| Column labels | Without a plan / With Claryo, you see | At 2 a.m. / In Claryo | The worry / The number in Claryo |
| Budget | Where did the paycheck go? → The plan you made for each paycheck. | Payday was Friday. Where did it go? → Every job you gave it, before it arrived. | Where did it all go? → The amount with no job yet. You plan it to zero. |
| Cash Flow | What if the income stops? → Your emergency fund, in months of expenses. | If I lost my job, how long do we have? → The months of expenses your emergency fund holds. | What if my pay stops? → Months of expenses in your emergency fund. |
| Protection | Would they be all right without me? → Your life coverage, in the years it funds. | Would they be all right without me? → The years your life coverage funds, against your goal. | What happens to them without me? → Years your life coverage funds, of the years you set. |
| Growth | Will I always work for every bill? → Your portfolio, in days of the month it pays for. | Will I ever get to stop working? → The days of each month your portfolio pays for. | Do I work for every bill, forever? → Days of the month your portfolio pays for, out of 30. |
| Download heading | Plan your next paycheck | Start with your next paycheck | Have a plan by next payday |
| Price line | ₱999, paid once. No subscription. Every feature is open from the first launch. | ₱999, paid once. No subscription, no in-app purchases, every feature open. | ₱999, paid once. No subscription, no trial. Every feature open from first launch. |

**The founder picked B2 for the table and B3 for the download** (2026-12-29): *"I love B2 for the benefits, but can you use different images instead of the dashboards? what would be good alternatives which are just as strong as what you did? Also, I want you to use B3 for the download buttons, but can you change the family: dad, mom, small child, bigger child, 1 grandparent, 1 dog."* B1 lost and stays in `04-change-b/` as the record.

**The rows' pictures, three kinds** (`mockups/04-change-c/`). **The founder picked P3** (2026-12-29), over Claude's pick of P1; P1 and P2 stay in the folder as the record. The table is B2's and the download is B3's in all three, with the household he named standing in it.

- P1, the household: each worry gets the face it belongs to. Dad at payday, mom for the months they could last, the two children for who is protected, the grandmother for the day work stops.
- P2, one thing from each place: the paycheck's gate and its flows, the emergency fund's pool, the house, the tree. One drawn thing, not a dashboard.
- P3, the figure itself: the number the answer talks about, in its unit (100% planned, 4.2 months, 31.7 years, 18 of 30 days).

A fourth idea, not drawn because the app has no such pictures yet: each worry as one of Protection's threats, asleep.

**The household in the download** is a stand-in put together from two run pictures (`04-change-c/src/assets.py`): the grandmother, dad, mom, girl and boy from the first run's ending, and the dog from Home's seven-person portrait. The two children are close in size; the built page takes the app's own drawing of exactly his cast, with one child smaller. The names under them (Nana, Michael, Maria, Mia, Leo, Biscuit) are Claude's placeholders.

Her notes on her pick: *Know your household is covered* can read as a promise, and the quiet set's heading is the safe swap. *At 2 a.m.* can become *Lying awake*. The Budget worry echoes today's *Where did it go?* card; if that card stays, *Will this one last until payday?* replaces it. Every download heading also works above the email button.

**Mockup 5, three ways.** The six questions and their answers are today's site, word for word. The price answer is new.

- A: one list that opens on a tap, the price first and standing open.
- B: the price in a strip, then every answer standing open in two columns.
- C: the price in its own card under the heading, the other six questions beside it (Claude's pick).

**The founder picked A** (2026-12-29), over Claude's pick of C: *"A for FAQ but open for better execution if possible."* B and C lost and stay in `05-questions/` as the record.

**A, two builds** (`mockups/05-questions-a/`, waiting for his pick). In both, the price answer opens on the figure (₱999, paid once) with four facts as ticks, and there is a way to write to us for what the list leaves out.

- A1, the list, finished: the same list on the page's ground. The empty space under the heading holds the way to write to us.
- A2, the list in one panel: one white panel with hairline rows, the way the app holds its rows, the heading centred above it and the way to write to us under it.

**The price answer is Abby's** (2026-12-29): *"You pay ₱999 once, when you download it, and every feature is open from the first launch. There's no subscription, no in-app purchases, and no free version or trial. Updates are included. Outside the Philippines, the App Store or Google Play shows your country's price."* It replaces the seventh answer already on the site, which names no figure. The mockup lifts its four facts out into ticks so nothing is said twice. Its last sentence depends on open decision F. The ₱999 must stay out of the site's currency scaling.

**Lines in today's answers that are no longer right** (Abby, 2026-12-29; flagged, not rewritten; for the copy pass):

1. *Cash Flow (your cash reserves and debt)*: the app now says Emergency Fund everywhere.
2. *withdraw the difference from your cash reserves* and *replenish your reserves again*: the same retired name, and *replenish again* says it twice.
3. *Each tab also has a short tutorial*: true for four of the five tabs. Home has none.
4. *Settings › Support* for the feedback board: not confirmed. The board's page is titled Feedback.
5. Outside the questions, the same retired name: the opening's lead (*cash reserves, protection, growth*) and the list label *Cash Reserves*.

**The landing page's sections, as they now stand:** 1 the opening (approved), 2 the household and the order (approved), 3 the drilldown pages (approved), 4 what changes, then the download (approved), 5 questions and the price (approved). **Every section of the landing page now has an approved mockup.** Which of 4 and 5 comes last is not settled: Claude's pick is the questions first, so the page ends on the household and the button. The four full pillar sections are dropped. *Progress at your pace* leaves too: it says tabs can be switched off, which stopped being true on 2026-12-26. Whether today's tracker contrast (*Where did it go?* against *Where will it go?*) keeps a place is not decided.

## Goal

Bring the site up to the app as it looks since the Scene redesign (version 3.0.0). Show the drawn islands and the household. Teach each dashboard by letting the visitor change a setting and watch the island answer.

## Where the site stands today

- The landing page has no screenshots. Every phone on it is drawn by hand in HTML and SVG.
- Those drawings show the app from before the redesign: the old nav bar and the tab cards.
- Sections today: hero, Built for breadwinners, Budget, Cash, Protection, Growth, Progress at your pace, Also on iPad, Questions.
- Learn has five guides. Tools has six calculators. Each guide links to its calculator.

## Settled (founder, 2026-12-29)

1. **New pictures everywhere.** Show the new dashboard drawings. Give the household members and the islands as much room as possible.
2. **Copy gets a pass.** Some features the page leads with today may drop back, and others may come forward. To brainstorm.
3. **Use the dashboards as they are today.** Most are final. The rest get updated later.
4. **Remove Tools for now.** They confuse.
5. **Learn becomes the place to play.** One page per dashboard: Home and the four tabs. The visitor changes settings and sees the island move, side by side. Simple and engaging.
6. **The logo's blocks are the site's navigation,** as in the app. Tap a block, the sky changes and that tab's island arrives.
7. **One household for the whole site.** The same family on Home, in every section and on every Learn page. The page reads in the app's order: Cash Flow funds Protection, which enables Growth.
8. **The visitor can build their household,** and the cast changes on the islands. It stays in the browser.
   - **The landing page must work with no input at all.** It gives the gist of the app to someone who only scrolls. So the page opens on a ready-made household, and building one is optional.
9. **Each Learn page starts with something wrong and lets the visitor fix it.** Red on the island, then the lever clears it.
10. **Keep the calculators' maths, drop their pages.** `assets/js/calc-math.js` is the app's own maths, tested against the Dart. The Learn levers run on it.
11. **Day and night.** The sky follows the visitor's clock.
12. **Remove the iPad strip for now.** It comes back when the iPad work in the app is finished.
13. **Redo the link preview image** (`assets/og-image.png`) with the new look.
14. **Every drawing on the built site is the app's latest.** The mockups' pictures are older stand-ins. See *The gate before any build*.
15. **The price is ₱999, paid once.** No subscription, no in-app purchases, every feature open.

## Open decisions

### A. How the islands reach the browser

The drawing kit in the app is about 36,000 lines of Dart. Three ways to show it on the web:

| | Looks like the app | Moves with levers | Cost |
|---|---|---|---|
| Captures or short videos from the device | Exactly | No | Low. Easy to re-shoot when a dashboard changes |
| Redraw in SVG by hand | Simplified | Yes | High. Each island is a port and drifts when the app changes |
| Embed the app's own drawing (Flutter web) | Exactly | Yes | Medium to build. Several MB to load, and the site's first build step |

Claude's recommendation: captures on the landing page, and one live island per Learn page. For the live islands, Flutter web loaded only on Learn pages, because the drawings stay the app's own. That would change two standing site rules (no framework, first load under 500 KB), so it is the founder's call.

Not decided. Points 6 and 8 above also need a moving drawing on the landing page, so this choice sets how far they can go there.

### B. What happens to the five guides

The guides today are the app's concept walks: paycheck plan, emergency fund, paying debt down, life insurance, critical illness. Do the five dashboard pages replace them, or do the guides stay beside them?

### C. Who shoots the captures

Agents do not drive the simulator. Either the founder shoots them on the device, or the app gets a way to render a sample household to a picture.

Whichever it is, the pictures are taken from the app's latest drawings at build time (settled point 14), never reused from a run's picture folder.

### D. The sample household

Who they are, their names, and their figures. The site scales amounts per currency (÷10 for USD, ÷2.5 for AED), so every figure must stay round at both and totals must still add up.

**Who they are is settled for the download block** (founder, 2026-12-29): dad, mom, a small child, a bigger child, one grandparent and one dog. The app already draws all six kinds (`HouseholdFigure` and `HouseholdPet` in `lib/domain/household_person.dart`). Not confirmed: whether the same six replace the family of four in the opening and in section 2. Claude assumes they do, since the page should show one household, and holds that for the fixes pass. Their names and figures are still open.

### E. The download button before the stores are live

The founder wants the page to end on a download button. The standing site rule (founder, 2026-11-15) keeps the store badges hidden until both listings are in production, with the email sign-up in their place. The mockups draw the badges. Claude's pick: build the section with the badges and ship it with the email button until both listings are live.

### F. The price outside the Philippines

The site rewrites household figures into the visitor's currency by scaling them. A store price cannot be scaled: each country has its own. Either the site shows ₱999 everywhere, or the founder gives the price per currency the site knows (USD, EUR, GBP, CAD, AUD, SGD, AED).

## Learn pages — to settle one page at a time

Each page: the island on one side, a few levers on the other. The levers below are Claude's candidates, read from what each drawing stands for in the app. None is agreed.

| Page | What the island shows | Candidate levers |
|---|---|---|
| **Home** | The household and the six steps | Who is in the household |
| **Budget** | The month as land. A payday is a pool, filled as its entries are done | Add a payday. Tick entries done |
| **Cash Flow** | Income as a waterfall, streams as wide as each share, a reservoir for months saved, a hole for debt, a pond for money with no plan | Income. How much goes to Save, Repay, Invest and Spend |
| **Protection** | Three rings round the house: fence (medical), hedge (health), stone wall (life), with threats outside | Life coverage amount. Health and medical held or not |
| **Growth** | The orchard, under "Your portfolio now pays for N of 30 days" | Share of income invested. Size of the portfolio |

### How a Learn page gets its drawing (founder, 2026-12-29: *"Go ahead"*)

This settles open decision A for Learn. **Each stop of a lever is a picture the app itself drew, and the page fades between them.** No island is redrawn by hand and the app is not embedded. The drawings stay the app's own, the page stays light, and a redesign means running the tests again. The limit is combinations: a page gets one main lever or a few switches, not several free sliders.

**The pictures are taken in a copy of the app,** at `~/.cache/claryo-pictures/app` (its `lib`, `test`, `assets` and the four files that configure it; no file that holds a token). Run 10 suggested it after two holds, and the founder asked that it not be paused again. The copy gave pictures identical to the repo's for the same test, so run 10 is not interrupted. It is a snapshot: copy again (`rsync -a --delete lib test assets <copy>/`) when the app has moved, at a moment its tree compiles. Before a run, check that no other `flutter test` is going.

The tests live in the app repo's `test/report_pictures/` (ignored by git there): `website_kit.dart` (the household, the fonts with a peso sign, how a screen is opened and written), `website_screens_test.dart` (the landing page's pictures and the two films) and `website_protection_test.dart` (Protection in twelve states).

**The first wave, as Claude nominated it** (not approved page by page yet): Home (who is in the household, and the six steps), Budget (one paycheck from plan to done), the emergency fund (the visitor's own fund and expenses, the pool as the answer), Protection (three levers), Growth (the days the portfolio pays for). Tools comes back inside these pages, not as a section: the emergency fund and life coverage pages run the visitor's own numbers through the app's maths, which is already in `assets/js/calc-math.js`. **Held:** projected wealth and the investment portfolio (not built in the app yet), consumer debt (after the first five), Cash Flow's waterfall (four amounts at once; preset households at most), Budget's month as land (no natural lever). **One correction:** the emergency fund's own page, the pool with its 3 and 6 month marks, is still a run 10 mockup; what is built today is the fund's reservoir on the Cash Flow tab.

### Mockup 6: Learn, the Protection page — approved 2026-12-29, way B, and built

`_plan/mockups/06-protection/`. Three levers: medical coverage (held or not), critical illness coverage (held or not), and life coverage (none, short of the goal, meets the goal). Twelve pictures of the app's Protection tab for Marco's household, one per state. The drawing answers strongly: a ring appears for each coverage held (fence, hedge, stone wall), each threat is awake with its name or asleep, and the head counts the risks that get through, from 7 down to none. With everything held and the goal met, the head reads *Marco has secured 16.4 years for the family*.

- A, the bench: the drawing on the left, the three levers in one panel on the right, the count of risks over them.
- B, the walk: five steps in the order a household would add coverage (nothing, medical, critical illness, life but short, life at the goal), one sentence each, with Back and Next; the levers stay under it.
- C, the drawing first: the picture large in the middle, the count under it, the levers in one row, almost no words.

**The founder picked B** (2026-12-29: *"B, the walk"*), which was also Claude's pick. A and C stay in the folder as the record.

**Built at `learn/protection/index.html`**, on the shared layout, listed on the Learn index under a new heading, *Try it*, above the guides (a page with levers carries `play: true` in its front matter).

- The page's title is *Which Risks Get Through*, in title case as the founder asked of page titles. Abby's, over Claude's *What Gets Through*, because it stands alone in a search result.
- The five steps, the line under the title, the levers' labels (*None / Held*; *None / Short of the goal / Meets the goal*), the words over the levers (*Change the coverage yourself*), the note under them and the closing line are Abby's, checked by her against the Protection skill. Fence, hedge and stone wall are the skills' own names.
- **A correction to what Claude first read off the pictures.** Critical illness coverage without medical coverage does not add a risk: it leaves six awake where nothing held leaves seven. What it does is read *0.0 months off work*, because the hospital bill takes this household's whole lump sum, so Long recovery still gets through. The note under the levers says that, in Abby's words.
- Two lines are still Claude's: the heading and sentence shown when the visitor's own lever choice is not one of the five steps (*N risks get through* / *This is a household of your own making…*).
- With scripts off, the five steps stand one under another, each with its own picture, and the levers are not shown. With scripts, the first picture is in the first load (68 KB with the page), the walk's four others follow, then the other seven.
- Checked: at 1280 and 390 wide the walk steps forward and back, a lever outside the walk shows its own count, no sideways scroll, no console errors; the Pages build lists the page in the sitemap; `links.test.mjs` passes on all 21 pages; `calc_math.test.mjs` passes (101). Not checked: scripts off (reasoned from the markup), an iPhone's Safari.
- Open: at phone width the picture comes first and the step's words and its Back and Next are below it, a screen away, as the approved mockup has it. Putting the words and the buttons over the picture would keep both on one screen.

### The Learn pages, all built on the walk (2026-12-29, night)

The founder's ask: *"can you keep building all the tools we agreed on, the 5 you recommended and the others for the second wave, and the next priority ones. then just let me know when all are done?"* So the walk approved for Protection became the pattern for every page, with no mockup round for each.

**Fourteen pages, under `learn/<slug>/`, each listed on the Learn index under *Try it*:**

| Page | Title | Pictures | What the visitor changes | Drawn from |
|---|---|---|---|---|
| `foundation` | Foundation First | 7 | Home's six steps, from the foot up; each stop is headed by the step the card has open | the app |
| `paycheck` | One Paycheck, Plan to Done | 8 | one paycheck, from planned to all eight entries done, in the founder's order | the app |
| `five-jobs` | The Five Jobs of a Paycheck | 12 | the job (Save, Repay, Spend, Earmark, Invest), shown on the paycheck or on the page its money goes to | the app, and three of run 10's mockups |
| `income` | What Counts as Income | 7 | the month, a paycheck, a portfolio payment, a withdrawal, the summary, and Growth after a withdrawal | the app |
| `cash-flow` | Where a Month's Income Goes | 4 | four households with the same pay | the app |
| `emergency-fund` | How Long the Fund Lasts | 9 | the fund, in whole months up to eight | run 10's mockup |
| `earmarks` | Set Aside Before a Bill Comes | 6 | a tuition earmark filling to its target, then four earmarks | run 10's mockup |
| `debt` | Which Debt to Clear First | 5 | four debts, cleared in the app's order | run 10's mockup |
| `protection` | Which Risks Get Through | 12 | medical, critical illness and life coverage | the app |
| `life-coverage` | How Many Years Are Funded | 10 | Marco's life coverage, from none to the goal; the wall or the year by year table | the app |
| `critical-illness` | How Many Months Off Work | 16 | critical illness coverage, medical coverage; the drawing or the month by month table | run 10's mockup |
| `portfolio-income` | Days Your Portfolio Pays For | 7 | what the portfolio pays, from 0 to all 30 days | the app |
| `projected-wealth` | What Investing Could Grow To | 15 | the share of income invested and the years, or every year as a table | run 10's mockup |
| `investment-portfolio` | A Core and Its Satellites | 3 | which island is picked | run 10's mockup |

**How they are made.** One layout (`_layouts/walk.html`), one stylesheet (`_includes/walk-style.html`) and one script (`assets/js/walk.js`) serve all ten. Every page's words and states are in one file, `_plan/pictures/walk_pages.py`; running it writes the pages and converts their pictures. **Change a page's words there, never in the page.** Its three arguments are the folders the three picture tests wrote to.

**Four pages show designs the app has not built yet.** The Emergency Fund, Consumer Debt, Projected Wealth and Investment Portfolio pages in the app are still the older design. Their pictures here come from run 10's approved mockups of them, the mockup code itself, given this site's figures. When run 10 builds a page, its pictures should be taken again from the app.

**The copy of the app runs ahead of the app on four things** (all in `~/.cache/claryo-pictures/app`, none in the repo):

1. *Protect your household*, where the app still says *Cover your household* (the founder's rule; the app's sweep follows run 10).
2. The life coverage page's title in title case (*Marco's Life Coverage*), and the projected wealth mockup's (*Your Projected Wealth*).
3. The mockup kits print pesos, where they printed dollars. The portfolio mockup's own sample is shown at forty pesos to the dollar.
4. The fund mockup counts a usual month as ₱80,000, this household's.

Copying the app again overwrites all four; they are listed here so they can be put back.

**No page takes the visitor's own figures.** The emergency fund page had two fields for a visitor's fund and expenses; the founder removed them (below). Life coverage with the visitor's own figures is not built: the page's picture carries this household's amounts, which would sit beside someone else's numbers.

**The landing page now leads into them.** Its five drilldown pages are doors to their Learn pages, as approved mockup 3 has it, and each of the six steps' names is a link to the page on it. Its three mockup pictures (Emergency Fund, projected wealth, portfolio) are now in pesos and at this household's figures, so the row of five is in one currency.

**Abby reviewed every page's words against its picture** and her corrections are in. Three were mine being wrong: Foundation's last stop said all six steps were done, where the last step is never ticked (the app counts its days and sets no target); the paycheck page said the gate fills on payday, where it opens; and the life coverage page called the wall a path. A plan's lines are *entries* everywhere, never moves. Portfolio income went from seven steps to five (0, 3, 12, 18 and 30 days), since three of them only repeated the figure; its lever still has all seven counts. The two figures she could not read off a picture were checked against the sample data: the ₱16,800 on the Cash Flow page is portfolio income, and the days on the portfolio page are counted against ₱80,000 of expenses.

**Foundation First shows the steps card alone**, cut from each picture at the card's own top edge, since the household over it never changes and pushed the card off a desktop screen.

**The founder's two calls on seeing them (2026-12-29):** Foundation First's stops were headed by the step just finished while the card drew the next one large (*"what is blown up in the screen is not matching the title"*), so each stop is now headed by the step the card has open, and the lever reads *Step you're on*. *Who You Plan For*, the household page, was removed (*"i think can be removed"*); its fifteen pictures can be drawn again by `website_learn_test.dart`.

**Two more calls (2026-12-29):**

- *The paycheck's entries are ticked in his order*: *"you gotta pay your debt obligations first, cause you want to clear debt. then pay essential expenses. then build savings, earmark future expenses, invest, then spend some on discretionary."* The walk had saved and invested first. It now runs: planned, payday, the debt (1 of 8), housing, transportation and food (4), the emergency fund (5), the earmark (6), investing (7), personal spending (8). The picture is cut from the paycheck's tag down, so the entries ticked at each stop are in it.
- *The emergency fund's own-figure fields are removed*: *"try your own figures here seems awkward, i think we can remove if all it's doing is just dividing."* The page has a lever of whole months, 0 to 8, in their place. `ClaryoWalk.set` no longer takes a heading and the fields' CSS is gone.

**The Learn list and the way between lessons (founder, 2026-12-29):**

- *The list of lessons is picture tiles, not rows*: *"i hate the design of these list of pills. there's no personality and it's lazy. you're showcasing screens right? maybe show a preview of the screens and have them like in squares - like how are selection tiles look like in the app - or like articles in news sites?"* Each lesson is a tile: a 4:3 cut of its own drawing over its pillar tag, title and one line. Three across on a desktop, two on a tablet, and on a phone a row each with the drawing beside the name. The cut is `cover.webp` in the lesson's picture folder, written by `walk_pages.py` from `COVERS` (which picture, and from which row down). The five guides under them are still rows; he has not looked at the guides yet.
- *Previous and next lesson replace "More to try"*: *"i also hate this navigation at the bottom of the learn page. i want the learn page to just be 1 strip, what we have is enough already. but we need a way to navigate to the next lesson without having to go back to the learn page again."* Under the closing line there are two doors, previous and next, in the lessons' `order`, each with the lesson's tile picture; the first and last lead back to all lessons.
- The pillar tags on teal, periwinkle and amber now take the dark ink, as the site's contrast rule has it; they were white.

**After he read the old guides (founder, 2026-12-29):**

- *A critical illness lesson and an earmark lesson*: of the guides, *"they're still the old ones and some may not be applicable anymore. i think the only one not part of our learn is the critical illness - you want to create one for that?"*; and *"we also have no learn for earmark, i think that's a concept that's important to teach"*. Both are built from run 10's mockups of their pages (Health Coverage, item 26; Earmarks, item 22), in pesos, on the app's own maths. The critical illness lesson is at `learn/health-coverage/`, because the old guide still holds `learn/critical-illness/`.
- *A year by year step*: *"neither projected wealth nor life coverage shows the year by year breakdown. maybe you can add a last step in their pages to show the table breakdown, that's a nice feature"*. Each of the two has a step that shows its page scrolled to the table, and a lever stop that shows it for any setting. The critical illness lesson has its month by month table the same way.
- *The landing page's Home is the app's own picture*: *"why is the font so small here in the home page timeline panel?"* I had drawn that Home by hand, with smaller type than the app's. It is now `assets/scene/home.webp`, taken from the app like the four tabs, and the hand-drawn SVG and its styles are gone.
- ⚠️ **The emergency fund lesson replaced an old guide.** `learn/emergency-fund/` was the guide *Four purposes for your cash*; `walk_pages.py` wrote the lesson over it. The guide is in git's history. The footer's link of that name now opens the lesson. The other four guides are untouched; whether they stay is the founder's call.
- The mockup kits in the copy have three more patches: pesos in the health kit, *Your Health Coverage* in title case, and `siteDue` in the cash kit, so the tuition's due month stays June while its months to go count down.

**Abby's second pass (2026-12-29)** went over the two new lessons and every changed step against its picture, and her corrections are in. She renamed both new lessons (*Set Aside Before a Bill Comes*, *How Many Months Off Work*), took out a tuition payment the earmark picture does not show, and put the app's name for critical illness coverage, Health coverage, in that lesson's lead, since every picture is tagged with it.

**Two more Budget lessons (founder, 2026-12-29):** *"budget only has 1 learn, im thinking what else would be important to add. like the distinction of the 5 budget items? and or the difference of income types and withdrawal purpose?"*, then *"Build both"*.

- **The Five Jobs of a Paycheck.** Each job is shown on the paycheck (its entries done, water down its channel) and on the page its money goes to: Repay on Consumer Debt, Spend on Cash Flow, Save on the Emergency Fund, Earmark on Earmarks, Invest on Growth, and all five on the month's summary. The walk follows his order for a paycheck. The debt page here holds the household's own two debts, ₱164,000, as the tabs state them.
- **What Counts as Income.** The month's land, a paycheck, a portfolio payment and a withdrawal each on its own page, then the month's summary, which still reads ₱136,800 with a ₱40,000 withdrawal in the month. Its last two steps show the withdrawal's purpose in the app's own figures: taken from investments, Growth's invested rate reads 13.4% where it read 15.8%; taken from the emergency fund, it stays 15.8%. Not taught: a withdrawal from an earmark, which the app counts as an ordinary expense; its effect on the pictures runs through a known gap in the app (a one-off expense raising the usual month).
- Their pictures come from a fourth test in the copy, `website_budget_test.dart`, and `walk_pages.py` takes its folder as a fourth argument. A state's picture can now come from another test's folder and be cut from its own row.

- **Abby's third pass** is in for both. The five jobs' last step said 51% *was spent*; the summary reads 14 of 19 entries done, so the shares are now stated as the month's plan. Earmark is now told apart from Save (*spending paid ahead of time*). In the income lesson the withdrawal's source moved from its own page's step, which prints no source, to the step whose picture shows what the source does.

**The last step's Next button leads on (founder, 2026-12-29):** of the previous and next lesson doors, *"it's a bit annoying i have to scroll down more to get the those buttons, but i also understand the concern of cramping this section too much"*; then *"Make it Next lesson"*. On a lesson's last step the walk's own Next button reads *Next lesson* and opens the next lesson (*All lessons* on the last one). The two doors under the closing line stay. The layout puts the address on the bench (`data-next`, `data-next-word`) and `walk.js` reads it.

**"Gets past" is explained (founder, 2026-12-29):** he asked what the *Gets past* drawing on the Health Coverage page means. It is the part of the hospital bill that medical coverage, the fence, does not pay. The critical illness lesson's first step now says so.

**The satellite is *Valuables*, not *Collectibles* (founder, 2026-12-29):** *"do gold bars really belong in collectibles?"* He tried *Store of value*, then settled: *"valuables was better"*. It is the app's own word for that kind of holding. The name was the mockup sample's; it is renamed in the copy's sample (`run10_b4_portfolio_page.dart`, a fourth thing the copy runs ahead on), so the lesson's pictures, lever and step and the landing page's portfolio picture all read *Valuables*.

**The guides are gone (founder, 2026-12-29):** *"clean up these guides section, i think we dont need them anymore"*.

- The Learn page is the lessons alone: no *Try it* heading, no Guides list, no feed link. Its lead and description are new and mine.
- The critical illness lesson moved from `learn/health-coverage/` to `learn/critical-illness/`, the old guide's address. The other three old guides' addresses forward to the lessons on their subjects (`paycheck-plan` → `five-jobs`, `paying-debt-down` → `debt`, `life-insurance` → `life-coverage`), as the calculators' addresses do; those now forward to lessons too.
- Removed with them: `_layouts/guide.html`, `_includes/steps-style.html`, `_includes/glyphs.html`, `assets/js/steps.js`, `learn/feed.xml` and the feed's link in the layout's head. `calc-math.js`, `money.js` and their test stay, as decided when the calculators left.
- The footer's Learn column, in the landing page and the layout, lists five lessons and *All lessons*. The 404 page's line about Learn is rewritten.

**Smaller calls the same evening:**

- *A different tile picture for one Budget lesson*: the five jobs lesson's tile is now the month's summary, all five jobs in rows; the paycheck lesson keeps the paycheck. A tile's picture can be taller than 4:3 now, with the picture's own edges carried out to the sides.
- *The landing page's five columns lift under a pointer* in place of the underlined question (*"can you just make the column jump out?"*). Behind `(hover: hover)`, so a touch screen gets no effect and a tap opens the lesson.
- *The five jobs lesson's Job lever follows the walk* (*"sort the job choices to match the 1 of 7 sorting"*): All five, Repay, Spend, Save, Earmark, Invest. Its lead lists the jobs in that order too.
- The landing page's paycheck picture, and the open paycheck behind its Budget picture, follow his order for a paycheck: the debt and the essentials done, 4 of 8 (`siteHalfDone` in the kit).

**Not built:** Budget's month as land, which has no lever agreed yet.

**Checked (2026-12-29):** the Pages build; `links.test.mjs` (30 pages) and `calc_math.test.mjs` (101) pass; every page at 390 and 1280 wide walks to its last step, loads every picture, shows one at a time and has no sideways scroll or console error; every lever stop was pressed; the emergency fund's own figures at four pairs, the two marks included; the landing page's eleven doors all open. After the household page was removed: 29 pages in the link test. **Not checked:** iPhone Safari, reduce motion, scripts off in a real browser, and how the fade between pictures feels.

**The picture tests' masters are in the copy**, at `~/.cache/claryo-pictures/app/test/report_pictures/website_*.dart` (`website_kit`, `website_screens_test`, `website_protection_test`, `website_learn_test`, `website_mocks_test`). The app repo's ignored folder holds an older set of three. They should be copied there once run 10 has ended, since a cache folder is not a safe home.

### The dark theme (2026-12-30)

The founder's ask: *"we dont have any screen that shows a version in dark mode. im thinking we add a toggle somewhere in our header row and the whole site (and the phone displays of course) will change into dark mode."*

- **A switch in the header, on every page**: a moon by day, a sun at night, after Learn and Support. The choice is kept in the browser (`localStorage`, key `theme`) and holds across pages. The site opens light for anyone who has not chosen. Following the device's own setting on a first visit is not built.
- **The whole site turns**: the landing page, Learn and every lesson, Support, Beta, the legal pages and the 404 page. The dark colours are the app's own at night (`scene_tokens.dart`): its night ink, its light tag with dark ink, the blocks sunk towards the sky, and each tab's night sky behind the opening and behind a lesson.
- **Every picture of the app has a night twin**, drawn by the same picture tests in the app's dark theme: the phone's five screens, the five pages, the household's two stills and both films, and every Learn picture and tile. 149 files, 6.7 MB, under `assets/scene/night/` at the same paths as the day pictures. `assets/js/theme.js` turns a picture's address when the theme turns. `_tests/night.test.mjs` fails when a picture has no twin or a twin of another size.
- **How it turns**: the other theme's pictures on screen are fetched first, then the page crossfades over 300ms on `easeInOutCubic` where the browser has view transitions. Reduce motion, or a browser without them, changes at once. A page that opens dark keeps its pictures unseen until the night ones are in, so no day picture flashes.
- **With scripts off** the switch does not show and the page is light.
- **How the night pictures were taken**: `_plan/pictures/README.md`. Two switches were added to the copy's `website_kit.dart`: `WEBSITE_DARK` and `WEBSITE_TODAY`. The second was needed because the tests drew today's date into the pictures; the night pictures are dated 2026-12-29, the day the day pictures were drawn. Run 10 was not paused.
- **New files**: `assets/js/theme.js`, `assets/scene/night/`, `_tests/night.test.mjs`, `_plan/pictures/landing_pictures.py` (the landing page's pictures had no script before), `_plan/pictures/README.md`. `walk_pages.py` takes `--night`.
- **Still to do in the app repo, after run 10**: the `tech-website` skill says *Light only*; it needs this section's rules. The copy's picture tests still need a safe home there.

Checked (2026-12-30): the landing page top to bottom at 1200 and 375 wide in both themes; in dark, the Learn list, four lessons and Support; the switch both ways on the landing page and on a lesson; both films change with the theme and keep playing; no sideways scroll, no console errors; `night.test.mjs` (3), `links.test.mjs` (33) and `calc_math.test.mjs` (101) pass; the build serves `index.html` byte for byte. **Not checked:** iPhone Safari, Firefox, reduce motion, Beta, the legal pages and the 404 page one by one (they share Support's layout), and how the crossfade feels: the preview ran in a pane that was not on screen, where a fade only moves when a frame is drawn.

### After the dark theme went live (2026-12-30)

- **The household's films stood 43px to the right in Safari after the switch was used.** The founder's report: *"something wrong with the walking family when turning on dark mode"*. The film had `object-fit: cover`. When the theme turns a film that is already loaded, Safari keeps the box `cover` gives a video of no known size (2:1), so the film was drawn 43px right and cut at its right edge, over the still. It showed only on screen: Chromium and WebKit's in-memory snapshot both drew it right. The film has the still's shape, so the rule is now `object-fit: fill`, which needs no size. Checked on screen in the Mac's WebKit: three switches each way, the walking film and the at-home film.
- **The family is renamed** (founder, 2026-12-30): Mike (dad), Rose (mom), Tim (the boy), May (the girl); Nana and Biscuit keep their names, and the surname stays Sanchez. Changed in the landing page's tags and alt text, the lessons' words (`walk_pages.py` and the seven lessons that name him), and the copy's `website_kit.dart`, `website_learn_test.dart` and `website_protection_test.dart` (the policy *Maria life* is *Rose life*). All five picture tests were run again by day and at night; 38 day files and 29 night files changed (the films among them), the night ones each where a name is drawn. Seven of the day ones are Budget pictures with no name in them, which now show one more entry done (14 to 15 of 19): they had been drawn before `WEBSITE_TODAY` existed, and now agree with their night twins. The mockups under `_plan/mockups/` and the notes above keep the old names, as history.
- **Support is laid out as the landing page's Questions** (founder, 2026-12-30, picked over three cards with glyph chips and over the household's picture on top): the page's name, its one line and the address as the tag-coloured pill on the left, *Delete your account* and *Feedback board* on the right as hairline rows. The rows stand open and have no plus chip, because a store's reviewer has to find the delete steps without a tap. The words are unchanged. On a phone the address comes before the rows. Beta and the 404 page still use the layout's card.
- **The launch email says which phone** (founder, 2026-12-30: *"how can we improve the email so that we can ask if they're on android or apple?"*, picked over two buttons). The five *Email me when Claryo launches* links carry `data-launch`, and their address opens an email with one line to edit, *My phone: iPhone / Android (delete one)*: that is what a computer and a page without scripts get. On a phone or tablet `assets/js/launch-mail.js` puts the device in the subject instead (*…launches on iPhone*, *on iPad*, *on Android*) and drops the line. It reads the browser's own name on the page and sends nothing, so the no-third-party rule and the privacy policy stand. The card keeps its one button.
- **For the `tech-website` skill, after run 10**: these four, with the dark theme's rules above.

## Landing page — to settle one section at a time

The section list and each section's state are under *Approved mockups* and *Mockups in review*. Known from the start:

- It must read from top to bottom with no input.
- The hero, the four pillar sections and the closing section all show the old app and need new pictures.
- The iPad strip goes.
- Copy changes follow the section plan.

## Removing Tools — what it touches

- The header and footer in `index.html` and `_layouts/default.html` (they must change together).
- Seven links in `index.html`.
- One link in each of the five guides, and one in `tools/investment-rate/`.
- `404.html`.
- The six tool URLs are public. Each should redirect to its Learn page.
- `_layouts/tool.html` and the tool pages go. `calc-math.js` and its tests stay.

## Removing the iPad strip — what it touches

- The `ipads` section in `index.html`, its CSS, and its part of the motion script.
- The nav link to it, if any.
- Keep the code in git history for when it returns.

## Site rules that still hold

From the app repo's `tech-website` skill:

- No third-party requests, no analytics, no tracking.
- Every word a visitor reads is real text in the HTML. The page works with JavaScript off.
- Reduce motion shows the finished page.
- Light by default, with a dark theme the visitor turns on from the header (2026-12-30, *The dark theme* below). Every picture of the app has a night twin.
- Animate `transform` and `opacity` only.
- Agents never commit or push this repo. The founder does.

## Working on this while a run executes in the app repo

- This repo is separate, so edits here do not touch the run's working tree.
- No edits to tracked files in the app repo while a run is going. The `tech-website` skill lives there, so its updates wait until the run has ended and been committed.
- No heavy Flutter commands while a run is going. A Flutter web build for the Learn islands would wait, or be scheduled between runs.
- Port drawings from a commit, not from files the run is changing. Budget's land is being polished in run 10, so Budget's page goes last.
- This repo already has 12 uncommitted files on `main` as of 2026-12-29 (`index.html`, the default layout, `calc-math.js` and its tests, two guides, three tool pages, `404.html`, `learn/index.html`, `privacy/index.md`). They need to be committed or accounted for before the refresh edits the same files.

## Next steps

1. Decide A (how the islands reach the browser).
2. Settle the sample household (D).
3. ~~Mock up the landing page, one section at a time.~~ Done 2026-12-29: all five sections are under *Approved mockups*. Left on the landing page: the header and footer, which of sections 4 and 5 comes last, and the fixes held for the end.
4. Mock up the Learn pages, one page at a time. Same.
5. ~~Copy pass with Abby once the sections are fixed.~~ Done 2026-12-31: every page but the legal texts, at 7th grade or lower (`_tests/reading.test.mjs`).
6. Build, only what has an approved mockup.
