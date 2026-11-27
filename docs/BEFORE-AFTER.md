# Before and after

## Method

- Tool: Lighthouse 13.6.0 (CLI) in headless Chrome on a Linux machine, default mobile preset (simulated Moto G Power, slow 4G) and `--preset=desktop`.
- Date: 27 November 2026.
- Current site: `https://www.interactup.in/` and `https://www.interactup.in/immersion.html`.
- Redesign: the live GitHub Pages URLs, measured after deployment.
- Three runs per page and form factor unless noted; the tables show medians. Every run is in [`lighthouse/results.json`](lighthouse/results.json).

## Home page

| | Performance | Accessibility | Best practices | SEO | FCP | LCP | TBT | CLS | Transfer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| interactup.in, mobile | 40 | 96 | 96 | 100 | 7.8 s | 27.2 s | 604 ms | 0.001 | 15,677 KiB |
| Redesign, mobile | 100 | 100 | 100 | 100 | 0.89 s | 0.89 s | 56 ms | 0 | 68 KiB |
| interactup.in, desktop (1 run) | 63 | 98 | 96 | 100 | 1.7 s | 4.5 s | 75 ms | 0.001 | 15,552 KiB |
| Redesign, desktop | 100 | 100 | 100 | 100 | 0.33 s | 0.33 s | 0 ms | 0 | 68 KiB |

## University Immersion page

| | Performance | Accessibility | Best practices | SEO | FCP | LCP | TBT | CLS | Transfer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| interactup.in/immersion.html, mobile | 49 | 98 | 96 | 92 | 7.67 s | 7.67 s | 414 ms | 0 | 1,446 KiB |
| Redesign, mobile | 99 | 100 | 100 | 100 | 0.78 s | 0.78 s | 145 ms | 0 | 66 KiB |
| interactup.in/immersion.html, desktop (1 run) | 86 | 91 | 96 | 92 | 1.64 s | 1.72 s | 36 ms | 0.006 | 1,446 KiB |
| Redesign, desktop | 100 | 100 | 100 | 100 | 0.28 s | 0.28 s | 0 ms | 0 | 66 KiB |

## What made the difference

- Images: the current home page transfers 14,099 KiB of images in 18 requests, mostly full-size PNG committee portraits of about 1 MB each. The redesign loads four WebP posters of about 22 KB each, lazily.
- No splash loader, and no 482 KiB of scripts or 17 third-party requests (503 KiB) on first load.
- Two self-hosted, subset fonts (44 KB, no third-party font host).
- One stylesheet (17 KB) and one script (10 KB), no framework, no third-party requests.
- Archive posters as small WebP files, lazy-loaded with fixed dimensions.

## Screenshots

| | Current site | Redesign |
| --- | --- | --- |
| Desktop, first view | <img src="assets/before-desktop.webp" alt="Current site on desktop: a black splash screen with the logo and the words Accelerating Potential" width="100%"> | <img src="assets/after-desktop.webp" alt="Redesign on desktop: overview text, motto, WhatsApp button and the speaker clock" width="100%"> |
| Mobile, first view | <img src="assets/before-mobile.webp" alt="Current site on a phone during loading" width="200"> | <img src="assets/after-mobile.webp" alt="Redesign on a phone: title, description, motto and WhatsApp button" width="200"> |
