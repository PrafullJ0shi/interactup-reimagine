<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/banner-dark.png">
    <img alt="InteractUp, reimagined: an editorial rebuild of interactup.in" src="docs/img/banner-light.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://prafullj0shi.github.io/interactup-reimagine/"><img alt="Live on GitHub Pages" src="https://img.shields.io/badge/live-GitHub%20Pages-A4321C"></a>
  <a href="docs/BEFORE-AFTER.md#lighthouse"><img alt="Lighthouse mobile: 100 / 100 / 100 / 100 (median of 3)" src="https://img.shields.io/badge/Lighthouse%20mobile-100%20%2F%20100%20%2F%20100%20%2F%20100-1C1D21"></a>
  <a href="docs/BEFORE-AFTER.md#lighthouse"><img alt="Page weight 155 KiB, down from 15,677 KiB" src="https://img.shields.io/badge/page%20weight-155%20KiB-1C1D21"></a>
  <img alt="No framework, no build step" src="https://img.shields.io/badge/stack-HTML%20%2B%20CSS%20%2B%206%20KB%20JS-1C1D21">
  <a href="LICENSE"><img alt="License: MIT (code)" src="https://img.shields.io/badge/license-MIT-1C1D21"></a>
</p>

A reimagined website for [InteractUp](https://www.interactup.in/), a student-led community for public speaking, leadership and peer support. Built for Round 1 of the InteractUp Nexus National Hackathon (Website Reimagination Challenge).

**Live:** https://prafullj0shi.github.io/interactup-reimagine/

The rebuild treats the site as a printed programme. A visitor should be able to answer three questions within a minute: what InteractUp is, which initiative fits them and what it costs, and where to apply. All content comes from the current site; nothing about the organisation was invented ([sources](docs/CONTENT-SOURCES.md)).

## Status

Version 1.0.0, deployed. What is true today:

- **Fast.** Mobile LCP 0.8 s against 27.2 s on the current site; 155 KiB transferred against 15,677 KiB. Medians of three Lighthouse 13.6 runs on 27 Nov 2026 ([details](docs/BEFORE-AFTER.md#lighthouse)).
- **Accessible.** Lighthouse accessibility 100 on mobile and desktop; skip link, visible focus ring, semantic tables and landmarks, `aria-live` results, AA contrast on every token ([DESIGN.md](DESIGN.md#2-colour)).
- **Complete without JavaScript.** Every initiative, link and figure is in the HTML. The 6 KB script only adds filtering, the circle finder, the practice timer and the cost estimator.
- **Not the official site.** It is a concept. Forms and WhatsApp links point to InteractUp's real ones, and member login points to the current site.
- **Limits.** Lab scores depend on the machine that runs them. No real-user testing has been done yet. Posters are InteractUp's own images, compressed but not redesigned.

## Before and after

| Current site (mobile) | Reimagined (mobile) |
|---|---|
| <img src="docs/screenshots/before-mobile.webp" alt="Current interactup.in on a phone: all-caps hero, sidebar menu button, theme toggle" width="320"> | <img src="docs/screenshots/after-mobile.webp" alt="Reimagined site on a phone: serif motto, short description, two actions" width="320"> |

| | Before, mobile | After, mobile | Before, desktop | After, desktop |
|---|---|---|---|---|
| Performance | 40 | **100** | 63 | **100** |
| Accessibility | 96 | **100** | 98 | **100** |
| Best practices | 96 | **100** | 96 | **100** |
| SEO | 100 | **100** | 100 | **100** |
| LCP | 27.2 s | **0.8 s** | 4.5 s | **0.3 s** |
| Transferred | 15,677 KiB | **155 KiB** | 15,552 KiB | **155 KiB** |

Mobile figures are medians of 3 runs (after, mobile performance ranged 98–100); desktop "before" is one run. Raw data: [docs/lighthouse/results.json](docs/lighthouse/results.json).

### What changed

| Current site | Reimagined | Why |
|---|---|---|
| Splash loader, 12-item sidebar, theme toggle | Six-item top navigation in page order | Content first; fewer, clearer destinations |
| Initiatives spread across a quiz, carousels and modals | One table: what happens, cadence, cost, apply link, with filters | Compare all nine options and their cost in one view |
| "100% free" next to a paid initiative | A cost column; the one paid option is marked | Honest pricing |
| Speaker booth needs microphone permission | Topic + 30-second timer, nothing recorded | Works on every device, no permission prompt |
| Streak rules shown through a click-through simulator | One paragraph and one state diagram | The key rule, "a loss never costs your level", is readable at a glance |
| Member/admin console shipped to every visitor | Public page only | Smaller page, smaller attack surface |

The full list, with screenshots, is in [docs/BEFORE-AFTER.md](docs/BEFORE-AFTER.md).

## Design

[DESIGN.md](DESIGN.md) was written before any page code. In short:

- **One accent** (`#A4321C`) for the primary action, the focus ring and at most two diagram elements. Everything else is ink on paper; no gradients, glows or shadows.
- **Two families:** Newsreader for reading, IBM Plex Sans for labels, tables and numbers. Self-hosted Latin subsets, 135 KB in total.
- **Fixed scales:** type 13 / 15 / 18 / 22 / 28 / 36 / 52 px, spacing 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 96 px.
- **Report layout:** a 680px reading column with a 280px margin for notes and figures. Repeated items are tables or ruled lists, not card grids.

<p align="center"><img src="docs/screenshots/after-ladder.webp" alt="Streak ladder section: paragraph and state diagram, Newcomer to Gold with a paused state on loss" width="100%"></p>

## Run it locally (Windows)

No build step is needed to view the site. You need Git and Python 3 (or any static server).

```powershell
git clone https://github.com/PrafullJ0shi/interactup-reimagine
cd interactup-reimagine
python -m http.server 8000
# open http://localhost:8000 in your browser
```

Opening `index.html` by double-clicking also works, apart from the 404 page.

### Edit and rebuild

`index.html` is generated from `src/index.template.html`. The build inlines the streak-ladder SVG and the archive list:

```powershell
python scripts\build.py          # writes index.html
python scripts\check_links.py    # checks every external link
.\scripts\lighthouse.ps1         # Lighthouse, needs Node.js 18+ and Chrome
```

On macOS or Linux use `python3` and `./scripts/lighthouse.sh`.

## Project layout

```
index.html                 generated page (deployed)
src/index.template.html    page source
assets/css/site.css        all styles, tokens from DESIGN.md
assets/js/site.js          filters, circle finder, timer, estimator
assets/fonts/              Newsreader and IBM Plex Sans, Latin subsets
data/                      archive entries and practice topics from interactup.in
scripts/                   build, diagram generator, link check, Lighthouse
docs/                      before/after, content sources, Lighthouse data, screenshots, diagram
```

## Deployment

GitHub Pages serves the `main` branch root. Every push to `main` redeploys in about a minute. There is no server, database or tracking.

## Roadmap and changes

- [ROADMAP.md](ROADMAP.md): what comes next (dark mode, Hindi, real-user testing, a separate member portal).
- [CHANGELOG.md](CHANGELOG.md)

## Credits

Content, logo and event images belong to InteractUp and are taken from [interactup.in](https://www.interactup.in/) for this concept. Fonts: Newsreader (Production Type) and IBM Plex Sans (IBM), both SIL Open Font License 1.1. Code and design by Prafull Joshi, MIT licence.
