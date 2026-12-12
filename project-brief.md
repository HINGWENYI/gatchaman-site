# Project Brief

## Project Identity

- Name: Gatchaman Official Site (folder: `gatchaman-site`)
- Project: Multi-page promotional website for the Science Ninja Team Gatchaman animated OVA and movie trilogy.

## One-Sentence Concept

A seven-section content website that presents the Gatchaman OVA/movie saga — story, world, characters, episode guide, merchandise, and site information — using the series' own canon visual identity (daylight Bird Style palettes vs. Demon Form neon).

## Target User

Two audiences, for the upcoming 55th anniversary of Science Ninja Team Gatchaman (original series aired October 1972; anniversary lands October 2027):

1. Anime fans looking for new OVA and movie series to watch.
2. Fans of the original 1972 Gatchaman who want to see the reimagining.

## User Goal

The visitor should be able to do all four, in escalating depth:

1. Understand what the new saga is about and decide whether to watch it (homepage + about).
2. Find out when and where to watch — release dates and streaming platforms (homepage + episodes page).
3. Get the full, detailed deep-dive — story, world, characters, all the lore (story + characters + episodes pages).
4. See how the 1972 classic was reimagined — what's preserved vs. what's new (currently spread across the FAQ, About's production history, and the episodes page's "Adapts" lines; a dedicated legacy-vs-reimagining presentation would serve this goal best).

## Build Shape

Content-led site (multi-page, explicitly requested by the user — the "very small site" guardrail is expanded by user request to 7 pages).

## Shape Confirmation

Confirmed — the user's spec lists exactly 7 sections, all informational.

## Version-One Success

All of the following:

- All 7 sections complete with canon content, working links, and mobile readability (verified ✓).
- A dedicated "Legacy vs. Reimagining" presentation — what's preserved from the 1972 series vs. what's new (serves the legacy-fan audience).
- The 55th-anniversary angle visible on the homepage (badge and/or hero text).
- Live on GitHub + Vercel with proof (repo URL + live URL).

## Now / Later / Never

### Now

- 7 HTML pages: Homepage, About, Story & World, Characters, Episodes & Movies, Merchandise, Info.
- Shared CSS design system (dark theme, five neon hues, gold accents).
- Inline SVG artwork + generated character design sheets.
- FAQ accordions, demo contact/newsletter forms (no backend), language placeholders.
- "Legacy vs. Reimagining" presentation and 55th-anniversary homepage angle.

### Later

- Real trailer video file (media/trailer.mp4 is currently a placeholder).
- Real social/streaming URLs and contact email addresses (currently example placeholders).
- Additional languages beyond English.
- Actual announced release dates and streaming availability, once they exist.

### Never

- Backend, login, database, payments, live APIs.
- Fan-made content presented as official; invented lore beyond the production bible's own canon.
- Presenting release dates, streaming windows, or news as officially announced — **no release dates have been announced.** All dates on the site are the treatment's projected/placeholder schedule and must read as such (e.g. "target window", not "confirmed").

## Assumptions

- The series bible markdown files and the Color Palette Codex xlsx are the canon source of truth for all content.
- **No release dates have been announced.** This website is the OVA and movie series *treatment* and series-bible presentation. All release windows ("Spring 2027" etc.), streaming-platform listings, and news items are the treatment's own projections for presentation purposes — they must be worded as targets/windows, never as confirmed announcements.
- This is a fan/student production site; the "Tatsunoko Production / Gatchaman Production Committee" copyright line is the site's in-fiction styling, kept as-is from the user's own prior build.

## Proof Target

All 7 pages open without errors from a local server, every nav/footer link resolves, mobile width is readable, and content matches the user's 7-section spec.

## Trainer / Learner Notes

- Build shape inference: the spec is purely informational (read/navigate), so content-led site is the natural fit; the multi-page scope is the user's explicit requirement, not a guardrail breach.
- Voice actor names on character pages (CV lines) are casting suggestions from the prior session, not bible canon.
