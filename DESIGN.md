# Design

InteractUp is a student community for public speaking, leadership and peer support. This redesign sets its website as an **issued programme sheet**: the printed running order a speaker is handed backstage, crossed with the discipline of a technical instrument plate. It should look as if it were typeset and issued, not generated.

The page answers three questions in order: what InteractUp is, which initiative fits me and what it costs, and where I apply. Everything else (the streak rules, notices, the archive, the immersion programme) supports those three.

## Why this direction

- The community's core drill is a timed talk: a surprise topic and a 30-second clock. The one instrument on the page is that clock (Fig. 1). It is a working stopwatch, not an illustration. Remove it and a plain timer with the same buttons remains.
- A programme sheet is built from things a reader can act on: a running order, a timetable, a list of contacts. So the layout is tables, ruled lists and captioned figures, not cards.
- It passes the substitution test. Swap the logo and name and the page no longer makes sense: the figures are a speaking clock and a certificate ladder, and every row links to a real InteractUp form or WhatsApp group.

## Avoid (checked before every commit)

- Multi-hue gradients, glows, halos, glassmorphism, neon, `backdrop-filter`, drop shadows.
- Hero formula: pill badge, giant headline, two buttons, logo strip. Three identical feature cards. Uniform card grids. Rounded icon tiles.
- Giant decorative statistics. InteractUp's published figures (5,000+ members and so on) appear once, in a small readout table, with "as published by InteractUp" beside them.
- Fake section indices such as "01 / THE VISION". Numbers appear only where the source numbers things (the four-stage learning cycle, figure and table captions).
- Emoji, stock icon sets, decorative illustrations, pulsing dots, scroll-triggered fade-ins.
- Vague taglines and filler adjectives ("premium", "seamless", "next-generation"). Copy keeps the fact and drops the adjective.
- Invented content. No made-up stats, testimonials, partner logos or names. Committee rosters stay out because the source marks them as demo data.

## Colour

One ink family and one accent. The accent is InteractUp's own brand orange (`#EA580C` on interactup.in), deepened until it passes WCAG AA as text on the paper.

| Role | Value | Contrast on paper | Use |
| --- | --- | --- | --- |
| Paper | `#F0EDE7` | | Page ground |
| Sheet | `#F7F5F1` | | Table bands, form fields, figure wells |
| Ink | `#161412` | 15.7:1 | Text, rules that carry structure, the clock face |
| Muted | `#45413B` | 8.7:1 | Captions, meta, secondary labels |
| Quiet | `#6B665E` | 4.9:1 | Field borders, tick marks, disabled text |
| Hairline | `#B9B3A8` | rules only | Table lines and separators (never text) |
| Accent, kiln orange | `#A83C0C` | 5.4:1 (white on it 6.3:1) | Primary action, focus ring, the clock hand, the focal node of Fig. 2 |

The accent appears on at most four kinds of element across the whole site. Paid versus free is said in words ("Paid, ₹2,500"), not colour.

## Type

Two families, both self-hosted and subset to Latin plus the rupee sign (about 44 KB in total):

- **IBM Plex Sans**, Regular 400 and SemiBold 600, for prose, headings and labels. Labels are set in small capitals with +0.04em tracking.
- **IBM Plex Mono**, Regular 400, for every number, price, time, cadence and the document head. Tabular figures throughout.

No Inter, Roboto, Space Grotesk, Geist or display serif.

### Type scale (fixed, px / line-height)

| Token | Size | Line | Use |
| --- | --- | --- | --- |
| `--t-xs` | 12 | 16 | Small-caps labels, figure captions, document head |
| `--t-sm` | 14 | 20 | Table cells, meta, form labels |
| `--t-md` | 16 | 26 | Body |
| `--t-lg` | 20 | 28 | Section titles (h2), lede |
| `--t-xl` | 28 | 34 | Page title (h1) |
| `--t-xxl` | 44 | 44 | The clock readout only |

## Spacing scale (fixed, px)

`4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96`, as `--s-1` to `--s-9`. Denser inside a table (8 and 12) than between sections (64 and 96). No other values.

## Grid and form

- A centred sheet, at most 1,040 px wide, with 16 px side margins on phones and 32 px from 720 px up.
- A 12-column grid on desktop. The reading column is 7 columns (about 600 px); figures and readouts take the other 5.
- Hairline rules separate regions. Zero border radius. Zero shadow.
- Corner registration marks on the sheet and a document head: series, revision, issue date and source.
- Every figure and table has a caption of the form "Fig. 1." or "Table 2." under or above it.

## Page structure

**index.html, the programme sheet**

1. Document head and tab navigation: Overview, Initiatives, Streak, Notices, Archive, Apply, then Immersion (its own page).
2. Overview: what InteractUp is, the motto, the primary action (join the WhatsApp community), the three pillars as a ruled list, the published figures as a small readout, and **Fig. 1, the 30-second speaker booth**.
3. Initiatives: **Table 1**, all nine initiatives with cadence, cost and a direct apply link, filtered by "What is your main priority right now?" (the question from the current site's circle quiz). Each row opens for details.
4. Streak: **Fig. 2**, the certificate ladder as a state diagram, with Win and Loss buttons that move a marker through it.
5. Notices: open competitions and the May 2026 notices, as a dated running order.
6. Archive: four posters with captions and the full list of 19 archive entries.
7. Apply and contact: **Table 3**, all ten entry points, and a contact form that writes a WhatsApp message.

**immersion.html, the University Immersion Programme**

Key facts readout, the four-stage learning cycle (Fig. 3), competencies, formats and mind games, the day-by-day schedule, the cohort estimator, inclusions, outcomes and a proposal form that hands off to WhatsApp, exactly as the current page does.

## Figures

Diagrams follow the editorial diagram rules: inline SVG on the paper ground, right-angle connectors only, at most 9 nodes and 12 arrows, accent on one or two elements, every label on an opaque mask, `role="img"` with a `<title>` and `<desc>`. The static frame carries every fact; interaction only highlights.

- **Fig. 1, speaker booth clock.** A 30-second dial: one tick per second, a numeral every five, a kiln-orange hand. The readout under it is Plex Mono. Draw a topic, start, the hand steps once a second, and the last five seconds are announced to screen readers.
- **Fig. 2, certificate ladder.** Seven levels stacked bottom to top (Newcomer, Bronze 2 to Gold 1) with a Paused state beside them. Accent on the Paused node and its return arrow, because that is the rule worth remembering: a loss pauses the streak and never costs the level.
- **Fig. 3, four-stage learning cycle.** Four nodes in a loop on the immersion page. Accent on Applied simulation, where each cycle starts.

## Interaction

- Filters are real `<input type="radio">` controls, so they work with a keyboard and announce their state. Result counts go to an `aria-live` region.
- Every control has a visible 2 px kiln-orange focus ring offset by 2 px, and touch targets of at least 44 px.
- Forms never pretend to send. Labelled as such, they compose a WhatsApp message to InteractUp's published number (+91 83838 48516) and open it; a copy button is the fallback.
- `prefers-reduced-motion: reduce` removes the hand's 150 ms easing. Nothing else moves.
- All content and links are in the HTML. JavaScript (one small file, no framework) adds the filters, clock, ladder, estimator and form hand-off.

## Accessibility and performance targets

- WCAG 2.2 AA contrast for all text, semantic landmarks, a skip link, real tables with header cells, alt text on every image.
- Mobile first. Tables reflow into labelled rows below 720 px. No horizontal page scroll at 320 px.
- No third-party requests. Lighthouse 95 or more on all four categories, mobile and desktop, measured against the current site's baseline in `docs/lighthouse/`.
