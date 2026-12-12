# Build Blueprint

## Source Files

- `project-brief.md` — identity and scope.
- `architecture.md` — stack and structure.
- `design.md` — visual direction.
- Canon sources (user-provided): Master Series Bible v4.0, Series Bible & Character Sheets v2.0, Color Palette Codex xlsx.

## Project Identity

Official promotional website for the Science Ninja Team Gatchaman OVA and movie trilogy. Folder `gatchaman-site/`.

## Build Shape

Content-led site, 7 pages (user-requested scope).

## Version-One Promise

Seven complete, canon-accurate, mobile-readable pages covering exactly the sections the user specified, with a consistent nocturnal-neon design system.

## Scope Lock

### Now

The 7 pages, shared CSS/JS, generated SVG artwork, demo forms, FAQ accordions.

### Later

Real trailer file, real social/contact URLs, translated pages.

### Never

Backend, auth, database, payments, live APIs, non-canon content.

## Architecture Summary

Plain HTML/CSS/JS static site, no build step. Shared header/footer on all pages; per-page section components; `css/style.css` design tokens; `js/main.js` interactions.

## Data / State / Storage Rules

Static content only. No storage. Demo forms display a confirmation message and store nothing.

## Design Direction Summary

Borrow: the saga's own chromatic-storytelling codex — night-navy base, five neon character hues as accents, gold beak-visor accent, gradient hero type, kanji labels, neon-tinted cards and eyelines. Do not copy: any external brand, logo, or layout; no photos; only original SVG artwork.

## Implementation Rules

- Canon hexes only, from the Color Palette Codex.
- Every page keeps the same nav order and footer.
- One gold primary CTA per page end.
- Accessibility features as listed in design.md.

## File and Folder Expectations

As listed in `architecture.md` — 7 HTML files, css/style.css, js/main.js, art/ (7 SVG + 7 preview PNG), media/ (placeholder trailer).

## Work Card Plan

- 01 — Project skeleton and design system: DONE (prior session).
- 02 — Homepage and About: DONE (prior session).
- 03 — Story, Characters, Episodes, Merchandise, Info pages: DONE (prior session).
- 04 — Final QA pass, minor fixes, verification: this session.

## Review Mirror

Check the site against brief/design/blueprint: goal match, shape guardrails, main flow, mobile readability, no fake claims, one primary action, factual content correct. Single smallest useful fix only.

## Proof Ladder

- Strong: GitHub repo + Vercel live URL.
- Good: GitHub repo + localhost screenshots.
- Minimum: localhost screenshots + explanation.

## 60-Second Explanation Template

"Five young operatives from five continents defend the world from a machine empire in a 3-OVA + 3-film saga. The site covers story, world, characters, episode guide, merchandise, and info across seven pages, styled with the series' own five-neon-eye palette."

## Guardrails for the Coding Agent

- Read `build-status.md`, this blueprint, and the current work card before editing.
- Implement only the current work card; do not jump ahead.
- Stop after verification; update `build-status.md` after each work card.
- No backend/auth/database/API/payments/secrets.
- No invented claims, testimonials, logos, or real numbers — content comes from the bible and codex only.
- Apply content-led site guardrails (factual content, working links, one primary action, responsive layout).
- Demo forms must be clearly demo-only (no data stored).
