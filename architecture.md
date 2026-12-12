# Architecture

## Build Shape

Content-led site, 7 pages (user-requested scope).

## Stack Decision

- Plain HTML + CSS + vanilla JavaScript. No build step, no framework, no packages.
- Rationale: content site, zero backend needs, opens directly in any browser and deploys statically (Vercel-ready).

## Structure Overview

```
gatchaman-site/
├── index.html          # 1. Homepage
├── about.html          # 2. About the anime
├── story.html          # 3. Story and world
├── characters.html     # 4. Characters
├── episodes.html       # 5. OVA Episodes and Movie Guide
├── merchandise.html    # 6. Merchandise and publications
├── info.html           # 7. Information and website utilities
├── css/style.css       # shared design system
├── js/main.js          # FAQ accordions, demo form handlers
├── art/                # SVG design sheets + _preview/ PNG renders
├── media/              # trailer placeholder (README)
├── project-brief.md, architecture.md, design.md, build-blueprint.md, build-status.md
└── work-cards/, prompts/, templates/  # KDBM Lite process files
```

## Component Map

- Shared: site header + nav (7 links, `aria-current` on active page), hero band, footer (4-column grid).
- index: hero logo type, neon team strip (G-1..G-5), trailer video block, news list, release/streaming cards.
- about/story/characters/episodes/merchandise/info: `section` + `panel`/`ep-card`/`merch-card`/`data-table`/`timeline` components.
- info: FAQ accordions (`button.faq-q` + `aria-expanded`), demo contact + newsletter forms.

## Data / State Model

No application state. All content is static canon text from the Master Series Bible and Color Palette Codex, embedded per page.

## Storage Logic

None. Forms are demo-only (JS handlers, no data stored, no localStorage).

## User Flow

Home → (trailer / synopsis / news / streaming) → About → Story & World → Characters → Episodes & Movies → Merchandise → Info. Cross-links between all pages via shared nav and footer; next-page CTA buttons at the end of each page's main content.

## File Expectations

- 7 valid HTML5 files with matching nav/footer.
- `css/style.css` (~450 lines, design tokens in `:root`).
- `js/main.js` (IIFE; FAQ, newsletter, contact handlers).
- `art/*.svg` + `art/_preview/*.png` (1600×1000 renders).

## Constraints

- No backend, no build step, no packages.
- All artwork is original SVG (no copied brand assets).
- Canon color hexes only (from the Color Palette Codex).

## Technical Non-Goals

- No CMS, no search, no i18n machinery (language links are placeholders), no analytics.

## Verification Notes

- Serve with `python -m http.server` and check every page loads, all internal links resolve (grep for hrefs), no missing assets (PNG/SVG paths), mobile viewport readable.
