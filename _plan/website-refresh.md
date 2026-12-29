# Website refresh — plan notes

**Status: brainstorm. Nothing here is approved to build yet.**
Started 2026-12-29. This folder starts with `_`, so GitHub Pages does not publish it. The repo is public, so the file can still be read on GitHub.

## The gate before any build (founder, 2026-12-29)

**No code is written until its mockup is approved**, the same way the app's runs work.

1. Claude makes a mockup of one section or one page.
2. The founder approves it or sends it back.
3. The approved mockup is written into this plan, with where its picture is kept.
4. Only then is that section or page built. The approved mockup is the spec. A departure from it is a question, not a choice.

## Approved mockups

None yet.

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

### D. The sample household

Who they are, their names, and their figures. The site scales amounts per currency (÷10 for USD, ÷2.5 for AED), so every figure must stay round at both and totals must still add up.

## Learn pages — to settle one page at a time

Each page: the island on one side, a few levers on the other. The levers below are Claude's candidates, read from what each drawing stands for in the app. None is agreed.

| Page | What the island shows | Candidate levers |
|---|---|---|
| **Home** | The household and the six steps | Who is in the household |
| **Budget** | The month as land. A payday is a pool, filled as its entries are done | Add a payday. Tick entries done |
| **Cash Flow** | Income as a waterfall, streams as wide as each share, a reservoir for months saved, a hole for debt, a pond for money with no plan | Income. How much goes to Save, Repay, Invest and Spend |
| **Protection** | Three rings round the house: fence (medical), hedge (health), stone wall (life), with threats outside | Life coverage amount. Health and medical held or not |
| **Growth** | The orchard, under "Your portfolio now pays for N of 30 days" | Share of income invested. Size of the portfolio |

## Landing page — to settle one section at a time

Not planned yet. Known so far:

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
- Light only today. Day and night skies would change this for the drawings.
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
3. Mock up the landing page, one section at a time. Each approval goes under *Approved mockups*.
4. Mock up the Learn pages, one page at a time. Same.
5. Copy pass with Abby once the sections are fixed.
6. Build, only what has an approved mockup.
