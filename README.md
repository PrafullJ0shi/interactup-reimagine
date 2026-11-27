<p align="center">
  <a href="https://prafullj0shi.github.io/interactup-reimagine/"><img src="docs/assets/banner.png" alt="InteractUp, reimagined: every initiative, what it costs and where to apply, on one fast, accessible page" width="100%"></a>
</p>

<p align="center">
  <a href="https://prafullj0shi.github.io/interactup-reimagine/"><img alt="Live on GitHub Pages" src="https://img.shields.io/badge/live-GitHub%20Pages-161412?style=flat-square"></a>
  <a href="docs/lighthouse/results.json"><img alt="Lighthouse mobile 100 / 100 / 100 / 100" src="https://img.shields.io/badge/Lighthouse%20mobile-100%20%C2%B7%20100%20%C2%B7%20100%20%C2%B7%20100-A83C0C?style=flat-square"></a>
  <a href="docs/BEFORE-AFTER.md"><img alt="Page weight 68 KiB, down from 15,677 KiB" src="https://img.shields.io/badge/page%20weight-68%20KiB%20(was%2015%2C677)-45413B?style=flat-square"></a>
  <a href="#accessibility"><img alt="WCAG 2.2 AA" src="https://img.shields.io/badge/WCAG%202.2-AA-45413B?style=flat-square"></a>
  <a href="LICENSE"><img alt="MIT licence for the code" src="https://img.shields.io/badge/code-MIT-45413B?style=flat-square"></a>
</p>

# InteractUp, reimagined

A redesign of [interactup.in](https://www.interactup.in/), the website of a student community for public speaking, leadership and peer support, built for **Round 1 of InteractUp Nexus** (Website Reimagination Challenge).

**Live:** https://prafullj0shi.github.io/interactup-reimagine/ &nbsp;·&nbsp; **Immersion page:** https://prafullj0shi.github.io/interactup-reimagine/immersion.html

The site is set as an **issued programme sheet**: the running order a speaker is handed backstage, with the discipline of a technical instrument plate. It answers three questions in order: what InteractUp is, which initiative fits me and what it costs, and where I apply. Every fact, price, form and image comes from the current site; nothing about the organisation was invented.

| Desktop | Mobile |
| --- | --- |
| <img src="docs/assets/after-desktop.webp" alt="Desktop view: the overview with the motto, the WhatsApp call to action and Fig. 1, the 30-second speaker clock, running with a drawn topic" width="100%"> | <img src="docs/assets/after-mobile.webp" alt="Mobile view at 390 pixels: document head, scrolling section tabs, title, motto and the WhatsApp button" width="260"> |

## What changed

| Current site | Redesign | Why |
| --- | --- | --- |
| Splash loader, 12-item sidebar, theme toggle, 15,677 KiB | No loader, seven tabs in page order (six sections and the immersion page), 68 KiB | The content is visible in under a second on a phone (mobile LCP 27.2 s to 0.89 s) |
| Initiatives spread across a quiz, carousels and pop-ups | **Table 1**: all nine initiatives with what happens, how often, cost and a direct apply link | One place to compare and act |
| Hero says "100% free" while one programme costs ₹2,500 | A cost column; the paid option is stated in words | Honest pricing |
| Three-step quiz | One question, *"What is your main priority right now?"*, filters the same table | Same matches as the quiz, one click instead of three |
| Speaker booth needs microphone permission and speech recognition | **Fig. 1**: a working 30-second clock with InteractUp's own topic list; no recording | Works on every phone and browser, nothing leaves the device |
| Streak simulator explains the rules only after clicking | **Fig. 2**: the ladder as a state diagram, with Win and Loss buttons that move a marker | The key rule (a loss never costs your level) is visible before any click |
| Immersion page with modals and a 2-step form | Facts readout, **Fig. 3** learning cycle, day tabs, cohort estimator, one proposal form | Deans and placement cells get the numbers first |
| Member and admin console shipped to every visitor | Public pages only; member login links to the current site | Smaller, safer public site |

## Features

- **Programme sheet layout**: document head, registration marks, hairline rules, numbered figures and tables. No cards, gradients or shadows.
- **Fig. 1, speaker booth**: draw a random topic from the current site's list, start a 30-second clock, pause or reset. The last seconds are announced to screen readers.
- **Table 1, initiatives** with a priority filter taken from the current site's "Find your circle" quiz; each row opens for details.
- **Fig. 2, certificate ladder** state diagram with a live simulator (win, lose, reset).
- **Events, notices and the archive**: three open competitions, the May 2026 notices, four poster plates and all 19 archive entries linking to the original files.
- **Application portal**: all ten entry points (WhatsApp, seven forms, LinkedIn programme, team chat) in one table.
- **Contact and proposal forms that really work on static hosting**: they validate, then write a WhatsApp message to InteractUp's published team number (+91 83838 48516) and open it. A *Copy* button is the fallback. Both forms say plainly that nothing is sent from the website.
- **University Immersion Programme page**: key facts, Fig. 3 learning cycle, competencies, formats, a filterable table of the ten mind games, Delhi itinerary, day-by-day schedule tabs, a cohort estimator (₹3,000 × students × days) and the proposal hand-off.
- **No JavaScript needed to read**: every fact and link is in the HTML; one 10 KB script (4 KB gzipped) adds the interactive parts.

## Lighthouse, before and after

Lighthouse 13.6.0, headless Chrome, 27 Nov 2026. Medians of three runs (one run for the current site on desktop). Raw numbers: [`docs/lighthouse/results.json`](docs/lighthouse/results.json). Method and per-page detail: [`docs/BEFORE-AFTER.md`](docs/BEFORE-AFTER.md).

| Home page | Performance | Accessibility | Best practices | SEO | LCP | Total blocking | Page weight |
| --- | --- | --- | --- | --- | --- | --- | --- |
| interactup.in, mobile | 40 | 96 | 96 | 100 | 27.2 s | 604 ms | 15,677 KiB |
| **Redesign, mobile** | **100** | **100** | **100** | **100** | **0.89 s** | **56 ms** | **68 KiB** |
| interactup.in, desktop | 63 | 98 | 96 | 100 | 4.5 s | 75 ms | 15,552 KiB |
| **Redesign, desktop** | **100** | **100** | **100** | **100** | **0.33 s** | **0 ms** | **68 KiB** |

The immersion page went from 49 / 98 / 96 / 92 to 99 / 100 / 100 / 100 on mobile (LCP 7.67 s to 0.78 s, 1,446 KiB to 66 KiB), and from 86 / 91 / 96 / 92 to 100 on all four on desktop.

## Design

The full system is in [`DESIGN.md`](DESIGN.md), written before any code.

- **One accent**, kiln orange `#A83C0C`: InteractUp's brand orange (`#EA580C`) deepened until it passes AA on the paper (5.4:1). It marks only the main action, the focus ring, the clock hand and the focal node of each figure.
- **Two typefaces**: IBM Plex Sans for reading and IBM Plex Mono for every number, price and time. Self-hosted and subset, 44 KB in total.
- **Fixed scales**: six type sizes (12 to 44 px) and nine spacing steps (4 to 96 px). Zero radius, zero shadow.
- **Figures follow editorial diagram rules**: inline SVG, right-angle connectors, at most nine nodes, accent on one or two elements, a `<title>` and `<desc>` on each.

| Fig. 2, streak ladder | Immersion page |
| --- | --- |
| <img src="docs/assets/after-streak.webp" alt="The certificate ladder diagram with Silver 2 outlined and the Paused state filled in kiln orange after a lost match, beside the simulator buttons and the rules list" width="100%"> | <img src="docs/assets/after-immersion.webp" alt="The University Immersion Programme page: title, description, request-a-proposal button and a readout of duration, cohort size, location and starting rate" width="100%"> |

## Accessibility

- Semantic landmarks, a skip link, one `h1` per page, real tables with header cells, labelled forms with inline errors.
- A 2 px kiln-orange focus ring on every control; touch targets of at least 44 px.
- Filters are native radio buttons; result counts, clock warnings and simulator moves go to `aria-live` regions; the schedule uses the ARIA tab pattern with arrow keys.
- All text meets WCAG 2.2 AA contrast; the hairline grey is used only for rules, never for text.
- Responsive from 320 px with no horizontal page scroll; tables reflow into labelled rows on phones.
- `prefers-reduced-motion` turns off the clock hand's easing; nothing else moves.

## Run it locally

You need **Python 3.12 or newer** (the build script uses only the standard library). Node.js is only needed for Lighthouse.

**Windows (PowerShell)**

```powershell
git clone https://github.com/PrafullJ0shi/interactup-reimagine.git
cd interactup-reimagine
py scripts\build.py            # rebuilds index.html and immersion.html from data\ and src\
py -m http.server 8000         # then open http://localhost:8000
py scripts\check_links.py      # optional: checks every external link
.\scripts\lighthouse.ps1       # optional: Lighthouse reports in lighthouse-out\
```

**macOS / Linux**

```sh
git clone https://github.com/PrafullJ0shi/interactup-reimagine.git
cd interactup-reimagine
python3 scripts/build.py
python3 -m http.server 8000
python3 scripts/check_links.py
sh scripts/lighthouse.sh
```

The built `index.html` and `immersion.html` are committed, so you can also skip the build and just serve the folder. To change an initiative, a notice or a link, edit `data/site.json` and run the build again.

## Project structure

```
interactup-reimagine/
├── index.html, immersion.html   built pages (committed, served by GitHub Pages)
├── 404.html
├── DESIGN.md                    design system: colour, type, spacing, figures
├── data/
│   ├── site.json                initiatives, notices, portal, archive plates
│   ├── archive.json             all 19 archive entries
│   ├── immersion.json           mind games, places, day-by-day schedule
│   └── topics.json              speaker-booth topics
├── src/                         page templates and shared head/footer
├── scripts/
│   ├── build.py                 data + templates -> static pages (draws Figs. 1 to 3)
│   ├── check_links.py           HTTP status of every external link
│   └── lighthouse.sh / .ps1     Lighthouse runs, mobile and desktop
├── assets/
│   ├── css/site.css             one stylesheet, tokens from DESIGN.md
│   ├── js/site.js               clock, filters, ladder, estimator, form hand-off
│   ├── fonts/                   IBM Plex Sans and Mono, subset (OFL)
│   └── img/                     logo, archive posters, social preview
└── docs/
    ├── ARCHITECTURE.md          how the site is built and deployed
    ├── BEFORE-AFTER.md          measurements and method
    ├── CONTENT-SOURCES.md       where every fact comes from
    ├── assets/                  banner, screenshots, architecture diagram
    └── lighthouse/results.json  raw Lighthouse numbers
```

How the pieces fit together is in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Content and credits

All content, prices, forms, posters and the logo belong to InteractUp and are taken from [interactup.in](https://www.interactup.in/); see [`docs/CONTENT-SOURCES.md`](docs/CONTENT-SOURCES.md). Committee names are left out because the source marks its roster as demo data. This is a reimagination concept for a hackathon, not the official site.

Code under the [MIT licence](LICENSE). IBM Plex is under the SIL Open Font License (`assets/fonts/OFL.txt`).

Designed and built by Prafull Joshi.
