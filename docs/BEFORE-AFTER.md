# Before and after

Measured on 27 Nov 2026 with Lighthouse 13.6.0 (headless Chrome, default mobile and desktop presets). "Before" is https://www.interactup.in/, "after" is https://prafullj0shi.github.io/interactup-reimagine/. Raw numbers are in [`lighthouse/results.json`](lighthouse/results.json).

## Screens

| | Before | After |
|---|---|---|
| Desktop, first screen | ![Current site, desktop](screenshots/before-desktop.webp) | ![Reimagined site, desktop](screenshots/after-desktop.webp) |
| Mobile, first screen | ![Current site, mobile](screenshots/before-mobile.webp) | ![Reimagined site, mobile](screenshots/after-mobile.webp) |

## What changed and why

| Problem on the current site | Change | Why |
|---|---|---|
| A splash loader shows before any content; 15,677 KiB is transferred on first load | No loader; one HTML file, one CSS file, one small JS file, four subset fonts, lazy-loaded WebP posters (155 KiB total) | The first thing a visitor sees should be the content. Mobile LCP went from 27.2 s to 0.8 s (medians) |
| 12-item sidebar plus a theme toggle compete with the hero | Six-item top navigation in reading order | Fewer, clearer destinations; the order matches the page |
| Initiatives are spread across a quiz, carousels and modals | One table: name, what happens, cadence, cost, apply link; filter chips; details on demand | A student can compare all nine options and their cost in one view |
| "100% free" appears next to a paid initiative | Cost column shows each price; the only paid one is marked | Honest pricing builds trust |
| Speaker booth needs microphone permission and browser speech recognition | Topic + 30-second timer, no recording | Works on every device and browser, no permission prompt, nothing recorded |
| Streak rules are explained by a simulator you must click through | Short paragraph and one state diagram | The rule ("a loss never costs your level") is readable at a glance |
| Member/admin console code ships to every visitor | Public page only; member login links to the current site | Smaller page, smaller attack surface for a public landing page |
| Bold all-caps display type, several accent colours | Two fonts (Newsreader, IBM Plex Sans), one accent, fixed type and spacing scale | Calmer, more readable, closer to a printed programme |

## Lighthouse

Median of three runs for mobile; desktop "before" is a single run. Scores are out of 100.

| | Performance | Accessibility | Best practices | SEO | FCP | LCP | TBT | Transferred |
|---|---|---|---|---|---|---|---|---|
| Before, mobile | 40 | 96 | 96 | 100 | 7.8 s | 27.2 s | 604 ms | 15,677 KiB |
| **After, mobile** | **100** | **100** | **100** | **100** | 0.8 s | 0.8 s | 90 ms | 155 KiB |
| Before, desktop | 63 | 98 | 96 | 100 | 1.7 s | 4.5 s | 75 ms | 15,552 KiB |
| **After, desktop** | **100** | **100** | **100** | **100** | 0.3 s | 0.3 s | 0 ms | 155 KiB |

After, mobile performance ranged 98–100 across the three runs (TBT 86–159 ms). Lab scores depend on the machine running them; re-run with `scripts/lighthouse.ps1` (Windows) or `scripts/lighthouse.sh`.

## Checks beyond Lighthouse

- Keyboard: the first Tab reaches "Skip to content"; every control shows a 2px accent focus ring.
- No-JS: all initiatives, links and figures render without JavaScript; JS only adds filters, the circle finder, the timer and the estimator.
- Links: `python scripts/check_links.py` checked 35 external links, 0 failing (27 Nov 2026).
- Diagram: passes the diagram self-check and connector-geometry check.
