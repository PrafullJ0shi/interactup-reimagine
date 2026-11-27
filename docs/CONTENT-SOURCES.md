# Content sources

Every fact on the reimagined page comes from the live InteractUp site, fetched on 27 Nov 2026. Nothing was added about the organisation. Where the original copy was promotional, the redesign keeps the fact and drops the adjectives.

| Section on the new page | Source on interactup.in |
|---|---|
| Motto, hero description, WhatsApp link | Home hero (`index.html`), "Join Official WhatsApp" button |
| 5,000+ members, 45+ institutions, 120+ showcases | Page meta description and the "National Impact & Achievements Showcase" slide in `app.js` |
| 14+ initiatives | "14+ Active Initiatives" badge and "14+ Inclusive Initiatives" figure |
| Three pillars | "Our growth promise: Development & Happiness" block |
| Initiatives table (9 rows: name, description, cadence, cost, apply link, details) | `initiativesData` in `app.js` (Find Your Circle / initiatives explorer) |
| LinkedIn Personal Branding cost (₹2,500) | `initiativesData` → `cost: "Paid (2500 Rs)"` |
| Circle finder priorities | "Find your perfect circle" quiz, question 2 |
| Practice topics | `genZTopics` in `app.js` (30-second speaker booth) |
| Streak ladder rules and levels | "Certificate streak system" section and the streak simulator logic in `app.js` (levels Bronze 2 → Gold 1; a loss resets the streak but keeps the level; the next win reclaims it) |
| Active competitions | `DEFAULT_TEAM_DATA.competitions` in `app.js` |
| May 2026 notices | "Announcements & newsletters" section |
| Archive (19 entries, 4 posters) | `galleryData` in `app.js`; images from `assets/gallery/` |
| University Immersion Programme | `immersion.html`: duration, cohort size, location, ₹3,000/student/day starting rate, four-stage cycle, formats, inclusions, estimator formula (20 students × 2 days = ₹1,20,000) |
| Application portal (10 entries) | "Centralized application portal" list in `app.js` and the footer WhatsApp contact |

## Left out on purpose

- **Member and admin console** (team login, leaderboard, demerits, passcodes, cloud sync). It is an internal tool; the redesign links to the current site for member login instead of bundling it into the public page.
- **Committee member names.** The roster in `app.js` is labelled as demo data and the live section says "Tenure rosters & profiles under curation", so names are not shown.
- **Microphone scoring in the speaker booth.** Replaced by a plain timer; see the design note on the page.
- **LinkedIn post generator.** Out of scope for a public landing page.
