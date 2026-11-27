# Architecture

The site is two static HTML pages. There is no framework, server, database or tracking. A small Python script turns editable content data and page templates into the two pages, and GitHub Pages serves them.

<p align="center"><img src="assets/architecture.png" alt="Architecture diagram. In the build zone, content data (data/*.json) and page templates (src/*.html) feed the build script (scripts/build.py), which writes two static pages. The pages and the hand-written CSS, JS and fonts are pushed to the GitHub repository's main branch, deployed by GitHub Pages and served over HTTPS to the visitor's browser. From the browser, every apply link leads out to InteractUp's own forms and WhatsApp groups." width="100%"></p>

*Fig. A. Build and deploy. Accent marks the two focal points: the one build step and the live host. Vector version: [`assets/architecture.svg`](assets/architecture.svg); source: [`assets/architecture.html`](assets/architecture.html).*

## Pieces

| Piece | Path | Role |
| --- | --- | --- |
| Content data | `data/site.json`, `data/archive.json`, `data/immersion.json`, `data/topics.json` | Every initiative, price, notice, form link, archive entry, mind game and schedule item. Edit these to change content. |
| Page templates | `src/index.html`, `src/immersion.html`, `src/_head.html`, `src/_foot.html` | Page structure and fixed copy, with `{{PLACEHOLDERS}}` for generated parts. |
| Build script | `scripts/build.py` | Fills the templates from the data, draws Fig. 1 (clock), Fig. 2 (ladder) and Fig. 3 (learning cycle) as inline SVG, and writes `index.html` and `immersion.html`. Standard library only. |
| Static pages | `index.html`, `immersion.html`, `404.html` | What GitHub Pages serves. Committed, so the repository works without running the build. |
| Assets | `assets/css/site.css`, `assets/js/site.js`, `assets/fonts/`, `assets/img/` | One stylesheet built from the `DESIGN.md` tokens, one script for the interactive parts, subset IBM Plex fonts and the images. |
| Hosting | GitHub Pages, `main` branch, root folder | Serves the files over HTTPS. Every push to `main` redeploys. |
| External channels | Google Forms, WhatsApp groups, `wa.me/918383848516`, interactup.in media | InteractUp's own sign-up and contact channels. The site links to them; it stores nothing. |

## Runtime behaviour

- **Without JavaScript** every fact, table, figure and link is readable, because all of it is in the HTML.
- **With JavaScript** (`assets/js/site.js`, about 10 KB):
  - the section tabs highlight the section in view;
  - the priority and mind-game filters show and hide table rows and announce the count;
  - the speaker clock draws a topic and runs a 30-second timer from the system clock, so it stays accurate if the tab is throttled;
  - the ladder simulator follows the current site's rules (a win promotes; a loss pauses the streak and keeps the level; the next win reclaims it);
  - the estimator computes ₹3,000 × students × days in Indian digit grouping;
  - the contact and proposal forms validate, build a plain-text message and open `https://wa.me/918383848516?text=…`. A copy button is the fallback. Nothing is sent from the site itself.
- **Fonts** are preloaded and use `font-display: swap`. Archive posters load lazily with fixed dimensions, so there is no layout shift.

## Deploy

1. Edit `data/` or `src/`, then run `python scripts/build.py` (`py scripts\build.py` on Windows).
2. Check locally with `python -m http.server 8000`.
3. Commit and push to `main`. GitHub Pages publishes within about a minute.
4. Optional checks: `python scripts/check_links.py` (all external links) and `scripts/lighthouse.sh` or `scripts\lighthouse.ps1`.

## Why this shape

- **Static over a framework.** The content changes a few times a month. Static files cost nothing to host, cannot go down with a server and load in under a second on a phone.
- **Data in JSON.** The team can update an initiative or notice in one file without touching layout.
- **Generated figures.** The clock and diagrams are drawn by the build script from the same numbers the text uses, so they cannot drift apart.
