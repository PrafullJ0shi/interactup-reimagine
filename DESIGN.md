# DESIGN.md

Design system for the InteractUp website reimagination. Written before any page code; every value used in `assets/css/site.css` comes from this file.

## 1. Intent

InteractUp is a student community for public speaking, peer support and leadership. The current site carries that content, but it sits behind a splash loader, a 12-item sidebar, a theme toggle, a 3D orbit animation, heavy media and a member/admin console bundled into the same page (15,677 KiB transferred; mobile LCP 27.2 s, median of 3 Lighthouse runs).

The redesign treats the site as a **printed programme**: a reader should be able to answer three questions in under a minute.

1. What is InteractUp? (one sentence, their own motto)
2. Which initiative fits me, what does it cost, and how often does it meet?
3. Where do I apply?

Everything else (archive, immersion programme, streak ladder) is reference material, laid out like a well-set report: one column for reading, a narrow margin for notes and figures.

## 2. Colour

One accent. Everything else is ink on paper.

| Token | Value | Use | Contrast on `paper` |
|---|---|---|---|
| `paper` | `#FBFAF6` | page background | — |
| `paper-2` | `#F2EFE7` | table header, form fields, diagram canvas | — |
| `ink` | `#1C1D21` | body text, headings, strokes | 16.1 : 1 |
| `muted` | `#4A4D55` | secondary text, captions | 8.1 : 1 |
| `soft` | `#62656D` | margin notes, table meta | 5.6 : 1 |
| `rule` | `rgba(28,29,33,0.14)` | hairlines (decorative only) | — |
| `rule-solid` | `#8E8A80` | input borders, diagram strokes | 3.3 : 1 |
| `accent` | `#A4321C` | primary action, focus ring, 1–2 focal marks per view | 6.6 : 1 (white on accent 6.9 : 1) |
| `accent-tint` | `rgba(164,50,28,0.07)` | focal diagram node fill | — |

Rules:

- No gradients, glows or shadows. Separation is done with whitespace and 1px rules.
- The accent is never decoration. It marks the single primary action per section, the focus ring, and at most two elements per diagram.
- Links are `ink` with an underline; hover moves the underline to `accent`.
- Every text/background pair is checked against WCAG 2.x AA (4.5 : 1 body, 3 : 1 for large text and essential strokes).

## 3. Typography

Two families, both self-hosted as WOFF2 (Latin subset), `font-display: swap`.

| Family | Role | Why |
|---|---|---|
| **Newsreader** (variable, opsz 6–72, wght 400–600, + italic) | headings, body copy, pull quote | a reading serif with an optical-size axis: large sizes tighten, small sizes open up |
| **IBM Plex Sans** (400, 600) | navigation, labels, tables, buttons, figures, diagram text | clear figures and tabular numerals for prices and dates |

No third family. Monospace is not needed on this site.

### Type scale (fixed, ratio ≈ 1.25, base 18px)

| Step | px / line-height | Family | Use |
|---|---|---|---|
| `--t-xs` | 13 / 18 | Plex | eyebrows (uppercase, +0.08em), diagram sublabels |
| `--t-sm` | 15 / 22 | Plex | nav, tables, captions, buttons, margin notes |
| `--t-md` | 18 / 30 | Newsreader | body |
| `--t-lg` | 22 / 30 | Newsreader | lede, h3 |
| `--t-xl` | 28 / 34 | Newsreader 500 | h2 |
| `--t-2xl` | 36 / 42 | Newsreader 500 | h1 on mobile |
| `--t-3xl` | 52 / 58 | Newsreader 500 | h1 on desktop (≥ 900px) |

Body measure is capped at 68ch.

## 4. Spacing

4px base. Only these values are used for margins, padding and gaps:

`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96`  → `--s-1 … --s-9`

- Section rhythm: `--s-8` (64) between sections on mobile, `--s-9` (96) on desktop.
- Each section opens with a 1px `rule` and an eyebrow number (`01`, `02` …), like a report chapter.

## 5. Layout

- Container max 1120px, side padding 24px (16px under 400px).
- Desktop (≥ 900px): two-column grid, `minmax(0, 680px)` reading column + `280px` margin column, 64px gap. Margin holds sidenotes, key figures and small diagrams' captions.
- Mobile: one column; margin notes drop below the paragraph they annotate.
- No card grids. Repeated items are **tables** (initiatives, portal links) or **numbered lists with rules** (pillars, stages).

## 6. Components

| Component | Spec |
|---|---|
| Button (primary) | Plex 600 15px, `accent` fill, white text, 12×16 padding, radius 4, no shadow. One per section at most. |
| Button (secondary) | Plex 600 15px, transparent, 1px `ink` border, radius 4. |
| Filter chips | `button[aria-pressed]`, 1px `rule-solid` border; pressed = `ink` fill, `paper` text. |
| Table | Plex 15px, `paper-2` header row, 1px rules between rows, no zebra, numerals tabular. On < 700px rows stack with `data-label` captions. |
| Focus | 2px `accent` outline, 2px offset, on every interactive element. Never removed. |
| Figures | caption in Plex 15px `muted`, figure number in 600. |

## 7. Diagrams

Diagrams follow the editorial diagram rules (inline SVG, accessible `<title>`/`<desc>`, right-angle connectors, ≤ 9 nodes, accent on 1–2 elements, no shadows). Site tokens replace the diagram defaults:

- paper/ink/muted/accent as in §2; node names in Plex 600, sublabels and arrow labels in Plex 400 uppercase 11px.
- Source files live in `docs/diagrams/` and are inlined into `index.html`.

## 8. Motion and interaction

- No splash screen, no auto-play, no parallax, no scroll-jacking.
- `prefers-reduced-motion` disables the only transition (the practice timer bar).
- Every interactive feature works by keyboard and announces results through `aria-live`.
- Without JavaScript the page is complete: all initiatives listed, all links working. JS only adds filtering, the circle finder, the practice timer and the cost estimator.

## 9. Performance budget

| Item | Budget |
|---|---|
| HTML + CSS + JS (uncompressed) | < 90 KB |
| Fonts | 4 WOFF2 files, < 280 KB total, only Latin |
| Images | WebP, lazy-loaded below the fold, explicit width/height |
| Third-party requests | 0 on load |
| Lighthouse (mobile) | ≥ 90 in all four categories |

## 10. Content rule

Every fact on the page (numbers, initiatives, prices, schedules, names, links) comes from the live interactup.in site as fetched on 27 Nov 2026. See `docs/CONTENT-SOURCES.md`. Where the original copy was promotional, the redesign keeps the fact and drops the adjectives.
