# Content sources

Every fact on the redesigned pages comes from the live InteractUp site, fetched on 27 Nov 2026. Nothing was added about the organisation. Where the original copy was promotional, the redesign keeps the fact and drops the adjectives.

## Programme sheet (`index.html`)

| Section | Source on interactup.in |
| --- | --- |
| Motto, description, WhatsApp community link | Home hero and the "Join Official WhatsApp" button |
| Readout: 5,000+ members, 45+ institutions, 120+ showcases, 14+ initiatives | Page meta description, the "National Impact & Achievements Showcase" slide in `app.js` and the "14+ Active Initiatives" badge |
| Three pillars | "Our growth promise: Development & Happiness" block |
| Table 1, nine initiatives (description, details, cadence, cost, apply link) | `initiativesData` in `app.js` |
| Priority filter and its matches | "Find your perfect circle" quiz, question 2, and `renderQuizResults()` in `app.js` (speaking, branding and friendship map exactly; "startup" uses the quiz's founder matches; the quiz has no direct match for "case solving", so it points to Mind Nutrients, whose topics include case frameworks, and the weekend showcases, where the case challenge runs) |
| LinkedIn Personal Branding cost (₹2,500) | `initiativesData` → `cost: "Paid (2500 Rs)"` |
| Fig. 1 topics | `genZTopics` in `app.js` (30-second speaker booth) |
| Fig. 2 rules and levels | "Certificate streak system" section and the simulator in `app.js`: levels Bronze 2 to Gold 1; a loss resets the streak but keeps the level; the next win reclaims it without promotion |
| Open competitions | `DEFAULT_TEAM_DATA.competitions` in `app.js` |
| May 2026 notices | "Announcements & newsletters" section |
| Archive: 4 plates, 19 entries | `galleryData` in `app.js`; posters converted to WebP from `assets/gallery/`; every entry links to the original file |
| Table 2, application portal (10 entries) | "Centralized application portal" list in `app.js` and the footer WhatsApp contact |
| Team number +91 83838 48516 | The `wa.me/918383848516` links used throughout the current site |

## University Immersion Programme (`immersion.html`)

| Section | Source on interactup.in/immersion.html |
| --- | --- |
| Facts: 2–7 days, 20+ students, New Delhi, from ₹3,000 per student per day, customisable per department | Hero facts strip |
| Fig. 3 and the four stages | "Pedagogical Architecture" section |
| Twelve competencies | "Core Competencies & Technical Capabilities" list |
| Formats and assessment dimensions, InteractUp Credits | "Workshops & Performance Arenas" and "Assessment System" sections |
| Real Delhi Market Challenge | "Flagship Field Simulation" section |
| Table 3, ten mind games (focus, track, best for, brief) | `mindGames` array in the page script |
| City and cultural exposure (12 places), evenings, post-immersion pathways | `featuredMonuments` and `moreDelhiPlaces` arrays; "Evenings & Celebration" and "Beyond The Immersion" sections |
| Schedule tabs (Day 1, Day 2, Day 3, Days 3–7+) | `itineraryData` in the page script |
| Estimator formula and inclusions | "Cohort Budget Estimator" (₹3,000 × students × days; 20 students × 2 days = ₹1,20,000) and "All-Inclusive Programme Coverage" |
| Learning outcomes | "Institutional & Student Learning Outcomes" list |
| Proposal form fields and WhatsApp hand-off | "Request University Proposal" modal (institution, coordinator, email, phone, cohort size, month → "Continue to WhatsApp") |

## Left out on purpose

- **Member and admin console** (team login, leaderboard, demerits, passcodes, cloud sync): an internal tool. The footer links to the current site for member login.
- **Committee member names and photos**: the roster in `app.js` is labelled as demo data and the live section says "Tenure rosters & profiles under curation".
- **Microphone scoring in the speaker booth**: replaced by a plain clock; see the note under Fig. 1.
- **LinkedIn post generator**: out of scope for a public site.
- **Monument photos** on the immersion page: they are embedded stock-style images, so the redesign lists the places in text.
