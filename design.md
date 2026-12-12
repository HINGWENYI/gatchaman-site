# Design Direction

## Design Inspiration URL

No getdesign.md reference. Formula: **Gatchaman Project × Gatchamania.Net × Criterion Collection × High-End Anime Artbook** — museum-like presentation, premium archival feel, fan passion and franchise documentation, cinematic scope and contemporary values.

## Style Grid

| Position | Past | Present | Future |
|---|---|---|---|
| Design | Tatsunoko nostalgia | Cinematic storytelling | Premium franchise presentation |
| Reference | Vintage anime heritage | Modern editorial web design | Museum-quality digital archive |

## Emotional Tone

- **Primary emotion: Nostalgic Wonder** — rediscovering a treasured childhood anime through adult eyes.
- **Secondary emotion: Hopeful Maturity** — the themes are older, the audience is older, but the optimism remains intact.

Key words: Heroic · Reflective · Intelligent · Human · Elegant · Timeless · International · Hopeful.

### The three staying-power tests

1. Landing (first impression): "This is a celebration of 55 years of Gatchaman."
2. After five minutes: "This version deeply understands these characters."
3. After thirty minutes: "Gatchaman was always bigger than I remembered."

## What We Borrow

- **Layout:** modern editorial web design — large full-bleed hero sections with minimal text and powerful statements ("FIVE WINGS. FIVE CONTINENTS. ONE CHOSEN FAMILY."); magazine-style character layouts (large portraits, smaller info blocks — not wiki pages); world pages styled like National Geographic, artbooks, and documentary sites, not fandom databases. Homepage = 40% visual / 60% editorial — an exhibition, not a streaming-service homepage or shop.
- **Spacing:** generous negative space around statements; art dominates, text supports.
- **Color mood:** nocturnal cinematic (Deep Midnight, Space Black) alternating with editorial daylight (Ivory Paper), with the five character hues as the only saturated accents — derived directly from the Color Palette Codex.
- **Typography feel:** prestige serif display (Cinzel / Cormorant Garamond) for anniversary titles and hero headlines; clean humanist sans (Inter / Source Sans Pro) for encyclopedic body; EB Garamond Italic for character quotes and hero quotations.
- **Card/button style:** archival plate style — thin rules, museum caption labels, restrained buttons; character accents as thin eyelines and small chips, never flooding surfaces.
- **Mobile feel:** full-bleed art scales down with the statement typography; magazine layouts stack portrait-first.

## What We Do Not Copy

- Brand/logo: no external brand logos; the site mark remains an original SVG.
- Content/copy: original text and the project's own series bible only.
- Testimonials/stats: none.
- Photos/private identity: no photos; original artwork only.
- Exact layout of Gatchaman Project, Gatchamania.Net, or Criterion: borrow the *register* (museum, archive, editorial), never a cloned template.

## Color System (from the Color Palette Codex)

### Base colors

| Name | Hex | Use |
|---|---|---|
| Deep Midnight | `#121A2E` | Primary background |
| Space Black | `#0D0E10` | Cinematic sections |
| Ivory Paper | `#F5F3ED` | Editorial sections |

### Character accent colors (Neon Eye Codex, sheet 2 — canon)

| Character | Accent | Hex | Emotional register |
|---|---|---|---|
| Ken | Neon Red | `#FF1A2E` | Grief and grief mastered |
| Jun | Neon Blue | `#00BFFF` | Cold precision breaking into protective fury |
| Joe | Neon Purple | `#B829FF` | Catholic stoicism cracking into Dominican fire |
| Ryu | Neon Green | `#39FF14` | The gentle giant's grief — and the mercy after |
| Jinpei | Neon Yellow | `#FFFF14` | A child's rage disciplined into guardianship |

### Character-specific derived hues (Master Palette, sheet 1 — anchor hexes per operative)

- **Ken:** white Bird Style `#F5F6F8`, cape red `#C81E2B`, gold visor `#E5B83B`; Demon body `#121316`, wing interior `#8C0F1A`.
- **Jun:** navy `#162B4D`, diamond blue `#4DA6FF`, cerulean armor `#007BA7`; Demon body `#0C334D`, dark cerulean `#054A66`.
- **Joe:** red `#C9242B`, burgundy `#6E1423`, slate `#536B82`, purple cape `#663399`; Demon body `#7A141A`/`#470C16`.
- **Ryu:** green `#2E7D32`/`#4CAF50`, orange accents `#FF6B1A`; Demon greens `#15421B`/`#205926`.
- **Jinpei:** yellow `#F2C811`, orange `#F26419`, teal `#004B4B`, ear tufts `#005454`.

Rules: gold `#E5B83B` (beak-visor / anniversary brass) is the global brand accent. No unregistered hue ever enters a canon costume or component. Neon accents never carry body text (contrast) — only accents, eyelines, chips, and swatches.

## Visual Mood

Nostalgic, cinematic, archival, elegant, hopeful.

## Typography

| Role | Font | Purpose / feel |
|---|---|---|
| H1 — display | Cinzel or Cormorant Garamond | Anniversary titles, hero headlines, film section titles — prestige and heritage |
| Body | Inter or Source Sans Pro | Readability, encyclopedic content |
| Quotes | EB Garamond Italic | Character introductions, hero quotations |

Kanji/kana accents (科学忍者隊ガッチャマン) set in a Japanese serif stack (Hiragino Mincho / Yu Mincho / MS Mincho) to match the editorial register.

## Layout Rules

- **Homepage:** 40% visual / 60% editorial; an exhibition, not a shop or streaming grid. Hero → statement typography → key art → anniversary framing → editorial synopsis → archive navigation.
- **Hero sections:** large art, minimal text, one powerful statement. Period-delimited lines, uppercase display serif.
- **Character sections:** magazine layouts — large portrait, smaller information blocks beside it (identity, heritage, psychology, abilities, relationships). Not wiki tables.
- **World/story pages:** documentary register — full-bleed art with caption plates, National Geographic-style pacing, artbook spreads for locations and lore.
- **Episode/movie pages:** film section titles in display serif; each work treated like a Criterion entry (numbered, logline, large art, synopsis).
- **Merchandise:** artbook catalogue plates rather than shop cards.
- **Info:** quiet editorial utility page.

## Photography & Artwork Rules

- Preferred ratios: 16:9, 3:2, vertical posters.
- Avoid: square galleries.
- Artwork style: large, full-bleed, painterly, atmospheric. The artwork dominates; the text supports.

## Motion Design

Use: slow fades, soft parallax, feather movement, atmospheric particles, cloud layers, ocean movement.
Avoid: neon cyberpunk effects, fast animations, excessive particles, game UI aesthetics.

All motion must respect `prefers-reduced-motion`.

## Visual Materials (recurring motifs)

Feathers · Flight trails · Handwritten notes · Archival documents · Pilot maps · Sketchbook margins · Film frames · Character signatures · World maps.

These support the idea that the visitor is exploring an anniversary archive.

## Component Style

- Buttons: quiet archival buttons (thin border, ivory/gold), no glowing neon.
- Cards: editorial plates with hairline rules and small-caps caption labels; character accent as a 3–4px eyeline.
- Inputs: paper-tone fields on ivory sections, midnight fields on dark sections.
- Status chips: small-caps labels; restrained color.

## Mobile Rules

Portrait-first stacking for magazine layouts; full-bleed art retains impact at small widths; statement typography scales via `clamp()`; body text ≥16px; tap targets ≥44px.

## Accessibility Basics

- WCAG AA contrast in both dark (midnight) and light (ivory) sections.
- Body text never set in neon hues; ivory text on midnight for body, ink-on-paper on editorial sections.
- Skip link, focus-visible, ARIA patterns, reduced-motion — all preserved.

## Anti-Slop Rules

- No fake logos.
- No fake testimonials.
- No fake stats; numbers come from the bible (18 techniques, 3 OVAs, 3 features).
- No lorem ipsum in final proof.
- No neon cyberpunk effects or game UI aesthetics.
- One clear primary action per page.
- Readable on phone width.

## Design Verification Checklist

- [ ] Landing feeling: "a celebration of 55 years of Gatchaman."
- [ ] Hero sections show large art + one powerful statement, minimal text.
- [ ] Character sections read as magazine layouts, not wiki tables.
- [ ] Base colors match the codex (#121A2E / #0D0E10 / #F5F3ED); character accents match the Neon Eye Codex hexes exactly.
- [ ] Typography follows the three-role system (display serif / humanist sans / Garamond italic).
- [ ] Motion stays in the slow-fade / parallax / atmospheric family; reduced-motion respected.
- [ ] Mobile width readable; portrait-first stacking.
- [ ] Nothing clones Gatchaman Project, Gatchamania.Net, or Criterion Collection.
- [ ] The build avoids fake claims and generic AI decoration.
