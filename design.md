# Design Direction

## Design Inspiration URL

No getdesign.md reference. Fallback: custom direction derived from the series' own art-direction codex — "chromatic storytelling: Galactor's darkness vs. five daylight raptor palettes collapsing into nocturnal shadows pierced by five neon eye hues."

## What We Borrow

- Layout: single-column sections with a max-1180px wrap; 2–4 column responsive card grids; alternating tinted sections.
- Spacing: generous section padding (78px), 24px grid gaps, roomy panel padding (26px).
- Color mood: deep night-navy background (#0A0E14) — the Demon Form nocturnal world — with the five neon hues used as accents and the gold (#E5B83B) beak-visor tone as the primary brand accent.
- Typography feel: bold condensed-feel headers (900 weight, wide letter-spacing, uppercase for kickers/labels), calm readable body in system UI sans with Japanese fallbacks (Hiragino/Yu Gothic/Meiryo) for the kanji accents.
- Card/button style: rounded 10–14px panels with thin #243046 borders; gold gradient primary buttons; neon-tinted chips and eyeline strips per character.
- Mobile feel: grids collapse via `auto-fit/minmax`; episode cards and neon strip stack to one column below ~720–760px.

## What We Do Not Copy

- Brand/logo: no external brand logos; the site logo is an original SVG shield/bird mark.
- Content/copy: all text is original or quoted from the project's own series bible.
- Testimonials/stats: none.
- Photos/private identity: no photos; all imagery is generated SVG.
- Exact layout if it would look like a clone: n/a — inspiration is the property's own codex.

## Visual Mood

Nocturnal, mythic, premium, chromatic, hopeful.

## Layout Rules

- Hero on every page: kanji kicker, gradient-tracked title, italic tagline.
- Homepage: hero → synopsis + key visual → team strip → trailer → news → release/streaming → core-rule band.
- Content pages alternate `section` / `section-tint` bands; each page ends with a next-page CTA.
- Tables for structured canon data (timeline, locations, neon codex); cards for profiles, episodes, merchandise.

## Color / Contrast Rules

- Background #0A0E14, panels #131A28, body text #9AA7B8 on dark (AA), headings #E8EDF4.
- Five neon hues (#FF1A2E, #00BFFF, #B829FF, #39FF14, #FFFF14) reserved as character/state accents; gold as global accent.
- Neon hues are never used for body text (contrast too low) — only accents, chips, eyelines, and swatches.

## Typography Feel

Official, mythic, bold. Uppercase kickers with 0.3em tracking; gradient-tracked hero titles; kanji section labels as a bilingual signature detail.

## Component Style

- Buttons: gold gradient (primary, dark text), ghost outline (secondary).
- Cards: `panel` (bordered dark card), `ep-card` (thumb + body, neon eyeline), `merch-card` (SVG product visual + facts).
- Inputs: dark fields with blue focus ring.
- Status chips: `st-now` green / `st-pre` yellow availability badges; news badges colored by category.

## Mobile Rules

- Nav wraps; grids collapse to 1 column; episode thumbs shrink; footer stacks. Text remains ≥12px; tap targets ≥40px (nav links, buttons, FAQ buttons).

## Accessibility Basics

- Skip-to-content link; `:focus-visible` gold outline; `aria-current="page"` on active nav; `aria-expanded`/`aria-controls` on FAQ accordions; descriptive alt text on artwork; `role="status"` on form feedback; `prefers-reduced-motion` respected.

## Anti-Slop Rules

- No fake logos (original SVG mark only).
- No fake testimonials.
- No fake stats; all numbers come from the bible (18 techniques, 3 OVAs, 165 palette rows, etc.).
- No lorem ipsum; all sections carry real content.
- One clear primary action per page (gold CTA).
- Readable on phone width.

## Design Verification Checklist

- [x] The first screen matches the intended mood (night sky, gradient title, five-hue strip).
- [x] The layout supports the user goal (news/watch links on home; guide navigation).
- [x] Mobile width is readable.
- [x] Nothing clones another brand.
- [x] The build avoids fake claims and generic AI decoration.
