#!/usr/bin/env python3
"""Gatchaman official character design sheet + illustration generator.

Produces production-style model sheets for the five operatives, each with
four canon states (Human, Civilian, Bird Style, Demon Form), labelled
palette swatches (hexes from the Color Palette Codex), and design keys from
the Character Sheets Compendium. All colours are production canon.
"""
import os, math

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)))

INK = "#0D0E10"          # outline ink
PAPER = "#10141C"        # sheet background
PAPER_2 = "#151B26"
RULE = "#2A3344"
GOLD = "#E5B83B"
GOLD_DIM = "#9E781E"
TEXT = "#E8EDF4"
TEXT_DIM = "#9AA7B8"
TEXT_FAINT = "#5C6878"

# ----------------------------------------------------------------------
# Canon palettes (Color Palette Codex, extracted 1:1)
# ----------------------------------------------------------------------
CHARS = [
    dict(
        key="ken", slot="G-1", name="KENNETH \u201cKEN\u201d HAYABUSA FEALCEN",
        jp="\u96bc \u5065 \u30fb KEN HAYABUSA", species="PEREGRINE FALCON",
        birdstyle="BIRD STYLE \u00b7 WHITE FALCON", demon="DEMON FORM \u00b7 PEREGRINE FALCON",
        accent="#FF1A2E", neon="#FF1A2E", neon_name="NEON RED",
        register="Registered name \u00b7 Hayabusa = peregrine falcon (the honest name hides the most)",
        human=dict(skin="#F2D8C8", skin_sh="#D9B6A2", hair="#3B281E", eyes="#3B82C4",
                   hair_kind="spiky"),
        civ=dict(top="#18191C", pants="#2E4A6E", shoes="#3A261B",
                 notes="Black shirt \u00b7 indigo jeans \u00b7 dark brown loafers"),
        bird=dict(suit="#F5F6F8", gloves="#B8C0C8", cape="#F8F9FB", cape_in="#C81E2B",
                  helmet="#70767E", helmet_2="#1B1C20", beak="#E5B83B"),
        dem=dict(body="#121316", limbs="#7D8287", wings="#18191E", wing_in="#8C0F1A",
                 head="#3B3E44", head_2="#0D0E10", beak="#9E781E", eyes="#FF1A2E"),
        keys=[
            "Lean vertical silhouette \u2014 falcon stoop in motion design; sudden stops after long dives.",
            "Only Demon Form with blood-red cape interior (#8C0F1A) \u2014 interior flash reads warm against near-black body.",
            "Continuity anchor: Normal Car License only \u2014 never write him holding a Class A racing licence.",
            "Cross-dressing renders as competent disguise craft, never caricature.",
        ],
        swatches=[
            ("Skin", "#F2D8C8"), ("Skin shadow", "#D9B6A2"), ("Hair", "#3B281E"), ("Eyes", "#3B82C4"),
            ("Civ. shirt", "#18191C"), ("Civ. jeans", "#2E4A6E"), ("Civ. shoes", "#3A261B"),
            ("Suit", "#F5F6F8"), ("Gloves/boots", "#B8C0C8"), ("Cape", "#F8F9FB"), ("Cape interior", "#C81E2B"),
            ("Helmet grey", "#70767E"), ("Helmet black", "#1B1C20"), ("Beak visor", "#E5B83B"),
            ("Demon body", "#121316"), ("Demon limbs", "#7D8287"), ("Demon wings", "#18191E"),
            ("Wing interior", "#8C0F1A"), ("Demon head", "#3B3E44"), ("Demon beak", "#9E781E"),
            ("Neon eyes", "#FF1A2E"),
        ],
    ),
    dict(
        key="jun", slot="G-2", name="JUN WASAKA SHIRATORI",
        jp="\u767d\u9ce5 \u30b8\u30e5\u30f3 \u00b7 JUN SHIRATORI", species="ANDEAN CONDOR",
        birdstyle="BIRD STYLE \u00b7 BLUE CONDOR", demon="DEMON FORM \u00b7 ANDEAN CONDOR",
        accent="#00BFFF", neon="#00BFFF", neon_name="NEON BLUE",
        register="Registered name \u00b7 Shiratori = white bird \u2014 the name of light on the bird of shadow",
        human=dict(skin="#B88B68", skin_sh="#946948", hair="#16161B", eyes="#1C1A20",
                   hair_kind="bob"),
        civ=dict(top="#1E3F66", pants="#2B3544", shoes="#1B2028",
                 notes="Cobalt-navy jacket \u00b7 pale ice-blue shirt \u00b7 charcoal shorts \u00b7 long near-black boots"),
        bird=dict(suit="#162B4D", gloves="#007BA7", cape="#101B36", cape_in="#007BA7",
                  helmet="#121417", helmet_2="#6B737D", beak="#DCEEFF"),
        dem=dict(body="#0C334D", limbs="#054A66", wings="#091124", wing_in="#054A66",
                 head="#0E1012", head_2="#525860", beak="#3E4E5E", eyes="#00BFFF"),
        keys=[
            "Broad condor wings and armoured boots \u2014 Quechua high-altitude silhouette from researched motifs.",
            "Continuity anchor: boot is cerulean armoured boot #007BA7 \u2014 legacy \u201cwhite boot\u201d reference is corrected.",
            "No skirt in any state \u2014 practical movement; not only \u201cthe smart girl\u201d: fighter, engineer, deputy, and grieving sixteen-year-old.",
            "Cape reads midnight blue \u2192 cerulean gradient (#101B36 \u2192 #007BA7).",
        ],
        swatches=[
            ("Skin", "#B88B68"), ("Skin shadow", "#946948"), ("Hair", "#16161B"), ("Eyes", "#1C1A20"),
            ("Civ. jacket", "#1E3F66"), ("Civ. shirt", "#D6E4F0"), ("Civ. shorts", "#2B3544"), ("Civ. boots", "#1B2028"),
            ("Suit", "#162B4D"), ("Accents", "#4DA6FF"), ("Armour", "#007BA7"), ("Cape", "#101B36"),
            ("Helmet black", "#121417"), ("Helmet grey", "#6B737D"), ("Helmet light", "#B4BCC4"), ("Beak visor", "#DCEEFF"),
            ("Demon body", "#0C334D"), ("Demon accents", "#245B8A"), ("Demon limbs", "#054A66"),
            ("Wings start", "#091124"), ("Wings end", "#054A66"), ("Demon head", "#0E1012"), ("Demon beak", "#3E4E5E"),
            ("Neon eyes", "#00BFFF"),
        ],
    ),
    dict(
        key="joe", slot="G-3", name="JOSEPH \u201cJOE\u201d GUARAGUAO TAKANO",
        jp="\u9df9\u91ce \u30b8\u30e7\u30fc \u00b7 JOE TAKANO", species="RIDGEWAY HAWK",
        birdstyle="BIRD STYLE \u00b7 RED HAWK", demon="DEMON FORM \u00b7 RIDGEWAY HAWK",
        accent="#B829FF", neon="#B829FF", neon_name="NEON PURPLE",
        register="Registered name \u00b7 Takano = hawk field \u2014 he fled every field he was planted in",
        human=dict(skin="#CFA684", skin_sh="#AD805E", hair="#8B3A26", eyes="#5D58B8",
                   hair_kind="long"),
        civ=dict(top="#1E1A1B", pants="#263B54", shoes="#F2F0EB",
                 notes="Open leather jacket (shirtless beneath) \u00b7 racing jeans \u00b7 off-white shirt only if modesty demands"),
        bird=dict(suit="#C9242B", gloves="#536B82", cape="#663399", cape_in="#4B3D8E",
                  helmet="#54101C", helmet_2="#D9262E", beak="#A9A0BA"),
        dem=dict(body="#7A141A", limbs="#2F3E4E", wings="#3E1A5C", wing_in="#23194D",
                 head="#4D0B18", head_2="#470C16", beak="#4A4259", eyes="#B829FF"),
        keys=[
            "Hawk sharpness, aggressive shoulder line, weapon-ready posture \u2014 telegraphs nothing until the shuriken is airborne.",
            "Danger and cultivated beauty in one silhouette: crucifix visible, rosary gold #E0B23D, promise-string bracelet crimson-brown #7D2929.",
            "Cyborg \u2192 human progression must read physically across Movies 2\u20133 (three restoration stages, never collapsed).",
            "Religious imagery is personal and inherited \u2014 never reduce him to stereotype.",
        ],
        swatches=[
            ("Skin", "#CFA684"), ("Skin shadow", "#AD805E"), ("Hair", "#8B3A26"), ("Eyes", "#5D58B8"),
            ("Crucifix", "#C8CED4"), ("Tattoo", "#2B3036"), ("Bracelet", "#7D2929"),
            ("Civ. jacket", "#1E1A1B"), ("Civ. jeans", "#263B54"), ("Civ. shirt", "#F2F0EB"),
            ("Suit", "#C9242B"), ("Accents", "#6E1423"), ("Gloves/boots", "#536B82"), ("Cape", "#663399"),
            ("Cape interior", "#4B3D8E"), ("Helmet", "#54101C"), ("Hawk-eye mark", "#D9262E"), ("Visor", "#A9A0BA"),
            ("Demon body", "#7A141A"), ("Demon accents", "#470C16"), ("Demon limbs", "#2F3E4E"),
            ("Demon wings", "#3E1A5C"), ("Wing interior", "#23194D"), ("Demon head", "#4D0B18"), ("Demon beak", "#4A4259"),
            ("Neon eyes", "#B829FF"),
        ],
    ),
    dict(
        key="ryu", slot="G-4", name="RYU WASHIO BUNDJIL",
        jp="\u9df7\u5c3e \u7adc \u00b7 RYU WASHIO", species="WHITE-BELLIED SEA EAGLE",
        birdstyle="BIRD STYLE \u00b7 GREEN EAGLE", demon="DEMON FORM \u00b7 WHITE-BELLIED SEA EAGLE",
        accent="#39FF14", neon="#39FF14", neon_name="NEON GREEN",
        register="Registered name \u00b7 Washio = eagle tail \u2014 the gentlest eagle ever drawn",
        human=dict(skin="#A9754F", skin_sh="#825433", hair="#1A181B", eyes="#5C3A21",
                   hair_kind="curly", build="broad"),
        civ=dict(top="#A3D1A1", pants="#274E2B", shoes="#FF6B1A",
                 notes="Pale green shirt, darker green sleeves/trim \u00b7 bermuda shorts \u00b7 bright orange sneakers"),
        bird=dict(suit="#2E7D32", gloves="#3A4F41", cape="#2E7D32", cape_in="#1B4D20",
                  helmet="#2B6E30", helmet_2="#D4AF37", beak="#F36F21"),
        dem=dict(body="#15421B", limbs="#213027", wings="#17401C", wing_in="#0D2611",
                 head="#133818", head_2="#8A6D1B", beak="#558B16", eyes="#39FF14"),
        keys=[
            "Broad sea-eagle body, stable centre of gravity, amphibious equipment \u2014 weight and leverage.",
            "Palette register: stormwater, coastal vegetation, deep ocean \u2014 not generic military green.",
            "Bundjil / Aboriginal Australian consultation required \u2014 living culture, never fantasy decoration.",
            "Never play his build for comedy or his openness for weakness; marine expertise must affect plot outcomes.",
        ],
        swatches=[
            ("Skin", "#A9754F"), ("Skin shadow", "#825433"), ("Hair", "#1A181B"), ("Eyes", "#5C3A21"),
            ("Civ. shirt", "#A3D1A1"), ("Civ. trim", "#356839"), ("Civ. shorts", "#274E2B"), ("Civ. sneakers", "#FF6B1A"),
            ("Suit", "#2E7D32"), ("Suit light", "#4CAF50"), ("Gloves/boots", "#3A4F41"), ("Cape", "#2E7D32"),
            ("Cape trim", "#1B4D20"), ("Helmet", "#2B6E30"), ("Helmet gold", "#D4AF37"), ("Helmet brown", "#6D4C2F"),
            ("Eye markings", "#F4D03F"), ("Beak piece", "#F36F21"), ("Visor", "#9EF01A"),
            ("Demon body", "#15421B"), ("Body lighter", "#205926"), ("Demon limbs", "#213027"),
            ("Demon wings", "#17401C"), ("Wing trim", "#0D2611"), ("Demon head", "#133818"),
            ("Head gold", "#8A6D1B"), ("Head brown", "#402B19"), ("Demon beak", "#558B16"),
            ("Neon eyes", "#39FF14"),
        ],
    ),
    dict(
        key="jinpei", slot="G-5", name="YAN SHEN PING (JINPEI TSUBAKUROU)",
        jp="\u71d5 \u751a\u5e73 \u00b7 JINPEI TSUBAKUROU", species="EURASIAN EAGLE-OWL",
        birdstyle="BIRD STYLE \u00b7 YELLOW OWL", demon="DEMON FORM \u00b7 EURASIAN EAGLE-OWL",
        accent="#FFFF14", neon="#FFFF14", neon_name="NEON YELLOW",
        register="Registered name \u00b7 Tsubakurou = swallow \u2014 a nocturnal owl, and the swallow\u2019s clan is extinct",
        human=dict(skin="#ECCCB8", skin_sh="#CFA992", hair="#141418", eyes="#19181E",
                   hair_kind="wild", scale=0.86),
        civ=dict(top="#1B2D4F", pants="#C3B091", shoes="#17181C",
                 notes="Navy zip-up vest (charcoal straps, gold trim) over crimson undershirt \u00b7 khaki shorts"),
        bird=dict(suit="#F2C811", gloves="#F26419", cape="#15294A", cape_in="#008080",
                  helmet="#1D4ED8", helmet_2="#FCE300", beak="#FFF066"),
        dem=dict(body="#9E7F0A", limbs="#9E3A08", wings="#0A162B", wing_in="#004B4B",
                 head="#0E2554", head_2="#005454", beak="#8F7308", eyes="#FFFF14"),
        keys=[
            "Compact owl silhouette \u2014 near-silent nocturnal observation; wider, quieter Demon Form.",
            "Dark-teal ear tufts #005454 are the Chinese Xi\u0101o signature; neon yellow is the night watchman\u2019s lamp.",
            "Daylight yellow #F2C811 darkens to nocturnal gold in Demon Form \u2014 the swallow who became the owl.",
            "Keep vulnerability visible beside competence: medical kit, cake box, age-appropriate framing.",
        ],
        swatches=[
            ("Skin", "#ECCCB8"), ("Skin shadow", "#CFA992"), ("Hair", "#141418"), ("Eyes", "#19181E"),
            ("Vest", "#1B2D4F"), ("Vest straps", "#24272E"), ("Gold trim", "#D9A426"), ("Undershirt", "#C8232C"),
            ("Shorts", "#C3B091"), ("Moto. red", "#B81D24"), ("Moto. black", "#17181C"),
            ("Suit", "#F2C811"), ("Gloves/boots", "#F26419"), ("Cape", "#15294A"), ("Cape interior", "#008080"),
            ("Helmet", "#1D4ED8"), ("Helmet eyes", "#FCE300"), ("Eye outline", "#E34234"), ("Visor", "#FFF066"),
            ("Demon body", "#9E7F0A"), ("Demon limbs", "#9E3A08"), ("Demon wings", "#0A162B"),
            ("Wing interior", "#004B4B"), ("Demon head", "#0E2554"), ("Ear tufts", "#005454"),
            ("Eye outline", "#8C2318"), ("Demon beak", "#8F7308"), ("Neon eyes", "#FFFF14"),
        ],
    ),
]

# ----------------------------------------------------------------------
# figure construction helpers (stylised flat-vector model sheet style)
# ----------------------------------------------------------------------
def poly(pts, fill, stroke=INK, sw=2.5, opacity=1.0):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linejoin="round" opacity="{opacity}"/>' if opacity < 1 else
            f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linejoin="round"/>')

def path(d, fill, stroke=INK, sw=2.5, opacity=1.0):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linejoin="round" stroke-linecap="round" opacity="{opacity}"/>')

def circle(cx, cy, r, fill, stroke=INK, sw=2.5):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def rect(x, y, w, h, fill, stroke="none", sw=0, rx=0):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"'
    if rx: s += f' rx="{rx}"'
    if stroke != "none": s += f' stroke="{stroke}" stroke-width="{sw}"'
    return s + "/>"

def text(x, y, s, size=13, fill=TEXT, weight="700", anchor="start", spacing=None, family="Segoe UI, sans-serif", style=""):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    st = f' font-style="{style}"' if style else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{sp}{st}>{s}</text>')

# --- humanoid figure (front view, relaxed A-pose), returns svg group string
# canvas: x in [0,240], y in [0,560]; ground at y=540
def humanoid(c, civ, hair_kind="spiky", build="normal", scale=1.0, show_hair=True):
    s = []
    hx, hy = 120, 52 * scale
    hr = 20 * scale
    # proportions
    sh_y = hy + hr + 14*scale        # shoulder line
    waist_y = sh_y + 92*scale
    hip_y = waist_y + 22*scale
    knee_y = hip_y + 96*scale
    ankle_y = knee_y + 88*scale
    if build == "broad":
        sh_half, waist_half, hip_half = 46, 34, 40
        limb_w = 15
    else:
        sh_half, waist_half, hip_half = 34, 25, 30
        limb_w = 12
    sh_half *= scale; waist_half *= scale; hip_half *= scale; limb_w *= scale

    # legs
    for side in (-1, 1):
        lx = hx + side * hip_half * 0.5
        s.append(path(
            f"M {lx-limb_w*0.7} {hip_y} L {lx+limb_w*0.7} {hip_y} "
            f"L {lx+side*4*scale+limb_w*0.75} {knee_y} L {lx+side*4*scale-limb_w*0.75} {knee_y} Z",
            civ["pants"]))
        s.append(path(
            f"M {lx+side*4*scale-limb_w*0.75} {knee_y} L {lx+side*4*scale+limb_w*0.75} {knee_y} "
            f"L {lx+side*6*scale+limb_w*0.6} {ankle_y} L {lx+side*6*scale-limb_w*0.6} {ankle_y} Z",
            civ["pants"]))
        # shoe
        s.append(path(
            f"M {lx+side*6*scale-limb_w*0.7} {ankle_y} "
            f"L {lx+side*6*scale+limb_w*0.7} {ankle_y} "
            f"L {lx+side*6*scale+limb_w*1.15} {ankle_y+12*scale} "
            f"L {lx+side*6*scale-limb_w*1.1} {ankle_y+12*scale} Z",
            civ["shoes"]))

    # torso (shirt)
    s.append(path(
        f"M {hx-sh_half} {sh_y} Q {hx} {sh_y-8*scale} {hx+sh_half} {sh_y} "
        f"L {hx+waist_half} {waist_y} L {hx-waist_half} {waist_y} Z",
        civ["top"]))
    # belt / pants rise
    s.append(path(
        f"M {hx-waist_half} {waist_y} L {hx+waist_half} {waist_y} "
        f"L {hx+hip_half} {hip_y} L {hx-hip_half} {hip_y} Z", civ["pants"]))

    # arms (slightly out)
    for side in (-1, 1):
        ax = hx + side * sh_half
        elbow_x, elbow_y = ax + side*10*scale, sh_y + 52*scale
        wrist_x, wrist_y = ax + side*20*scale, elbow_y + 48*scale
        s.append(path(
            f"M {ax} {sh_y+4*scale} L {ax+side*limb_w} {sh_y+8*scale} "
            f"L {elbow_x+side*limb_w*0.7} {elbow_y} L {elbow_x-side*limb_w*0.6} {elbow_y+6*scale} Z", civ["top"]))
        s.append(path(
            f"M {elbow_x-side*limb_w*0.6} {elbow_y+4*scale} L {elbow_x+side*limb_w*0.7} {elbow_y} "
            f"L {wrist_x+side*limb_w*0.5} {wrist_y} L {wrist_x-side*limb_w*0.5} {wrist_y+4*scale} Z", civ["top"]))
        # hand
        s.append(circle(wrist_x, wrist_y + 8*scale, limb_w*0.55, c["skin"]))

    # neck + head
    s.append(rect(hx-7*scale, hy+hr-6*scale, 14*scale, 16*scale, c["skin_sh"], rx=3))
    # face
    s.append(circle(hx, hy, hr, c["skin"]))
    # jaw taper
    s.append(path(f"M {hx-hr*0.85} {hy+2*scale} Q {hx} {hy+hr*1.5} {hx+hr*0.85} {hy+2*scale} "
                  f"L {hx+hr*0.85} {hy-hr*0.2} L {hx-hr*0.85} {hy-hr*0.2} Z", c["skin"]))
    # eyes (simple)
    ey = hy - 2*scale
    for side in (-1, 1):
        s.append(f'<ellipse cx="{hx+side*hr*0.42}" cy="{ey}" rx="{3.2*scale}" ry="{2.1*scale}" fill="{c["eyes"]}" stroke="{INK}" stroke-width="1"/>')
    # hair by kind
    if show_hair:
        hcol = c["hair"]
        if hair_kind == "spiky":
            pts = [(hx-hr*1.05, hy+4*scale)]
            for i in range(6):
                t = i/5
                px = hx-hr*1.05 + t*hr*2.1
                spike = hr*0.55 if i in (1,3,5) else hr*0.85
                pts.append((px, hy-hr-spike))
            pts += [(hx+hr*1.05, hy+4*scale), (hx+hr*0.9, hy-hr*0.55), (hx-hr*0.9, hy-hr*0.55)]
            s.append(poly(pts, hcol))
        elif hair_kind == "bob":
            s.append(path(f"M {hx-hr*1.12} {hy+hr*0.75} L {hx-hr*1.12} {hy-hr*0.45} "
                          f"Q {hx} {hy-hr*1.55} {hx+hr*1.12} {hy-hr*0.45} "
                          f"L {hx+hr*1.12} {hy+hr*0.75} Q {hx+hr*0.95} {hy-hr*0.35} {hx+hr*0.7} {hy-hr*0.5} "
                          f"L {hx-hr*0.7} {hy-hr*0.5} Q {hx-hr*0.95} {hy-hr*0.35} {hx-hr*1.12} {hy+hr*0.75} Z", hcol))
        elif hair_kind == "long":
            s.append(path(f"M {hx-hr*1.15} {hy+hr*2.6} L {hx-hr*1.15} {hy-hr*0.5} "
                          f"Q {hx} {hy-hr*1.6} {hx+hr*1.15} {hy-hr*0.5} "
                          f"L {hx+hr*1.15} {hy+hr*2.6} Q {hx+hr*0.8} {hy+hr*0.5} {hx+hr*0.55} {hy-hr*0.4} "
                          f"L {hx-hr*0.55} {hy-hr*0.4} Q {hx-hr*0.8} {hy+hr*0.5} {hx-hr*1.15} {hy+hr*2.6} Z", hcol))
        elif hair_kind == "curly":
            s.append(path(f"M {hx-hr*1.18} {hy+hr*0.5} L {hx-hr*1.18} {hy-hr*0.5} "
                          f"Q {hx} {hy-hr*1.6} {hx+hr*1.18} {hy-hr*0.5} "
                          f"L {hx+hr*1.18} {hy+hr*0.5} Q {hx+hr*0.9} {hy-hr*0.3} {hx-hr*0.9} {hy-hr*0.3} Z", hcol))
            for dx in (-0.75, -0.35, 0, 0.35, 0.75):
                s.append(circle(hx+dx*hr, hy-hr*1.05, hr*0.24, hcol))
        else:  # wild
            s.append(path(f"M {hx-hr*1.1} {hy+2*scale} L {hx-hr*1.1} {hy-hr*0.5} "
                          f"Q {hx} {hy-hr*1.5} {hx+hr*1.1} {hy-hr*0.5} "
                          f"L {hx+hr*1.1} {hy+2*scale} Q {hx+hr*0.85} {hy-hr*0.4} {hx-hr*0.85} {hy-hr*0.4} Z", hcol))
            for dx, dy in ((-0.5,-1.35),(0,-1.55),(0.5,-1.35)):
                s.append(poly([(hx+dx*hr-hr*0.22, hy-hr*0.6),(hx+dx*hr, hy+dy*hr),(hx+dx*hr+hr*0.22, hy-hr*0.6)], hcol))
    return "\n".join(s)

# --- Bird Style figure: helmet + wing cloak + tail cape over humanoid base
def bird_figure(ch, scale=1.0, pose="stand"):
    b = ch["bird"]
    civ_for_base = dict(top=b["suit"], pants=b["suit"], shoes=b["gloves"])
    base = humanoid(ch["human"], civ_for_base, ch["human"]["hair_kind"], ch["human"].get("build","normal"), ch["human"].get("scale",1.0)*scale, show_hair=False)
    s = [base]
    hx, hy = 120, 52*scale*(ch["human"].get("scale",1.0))
    hr = 20*scale*(ch["human"].get("scale",1.0))
    sh_y = hy + hr + 14*scale*(ch["human"].get("scale",1.0))
    knee_y = sh_y + 210*scale*(ch["human"].get("scale",1.0))

    # tail cape at waist (feathered, trapezoid + feather tips)
    waist_y = sh_y + 92*scale*(ch["human"].get("scale",1.0))
    capew = 34*scale*(ch["human"].get("scale",1.0))
    feathers = []
    for i in range(5):
        t = i/4
        fx = hx - capew + t*2*capew
        fy = waist_y + (58 if i in (0,4) else 76 if i in (1,3) else 84)*scale
        feathers.append((fx, fy))
    s.append(poly([(hx-capew, waist_y-6), (hx+capew, waist_y-6)] + feathers[::-1], b["cape"], sw=2.5))

    # wing cloak: shoulder-anchored feathered panels both sides
    for side in (-1, 1):
        top_x = hx + side*30*scale
        pts = [
            (top_x, sh_y+2),
            (hx + side*118*scale, sh_y+66*scale),
            (hx + side*102*scale, sh_y+150*scale),
            (hx + side*54*scale, waist_y+52*scale),
            (hx + side*26*scale, waist_y+10*scale),
        ]
        s.append(poly(pts, b["cape"], sw=2.5))
        # feather separators
        for k in (1, 2, 3):
            x1 = hx + side*(30 + k*22)*scale
            y1 = sh_y + (2 + k*14)*scale
            x2 = hx + side*(102 - k*14)*scale
            y2 = sh_y + (150 - k*34)*scale
            s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="1.4" opacity="0.55"/>')
        # cape interior flash (visible edge)
        s.append(poly([(hx + side*118*scale, sh_y+66*scale), (hx + side*102*scale, sh_y+150*scale),
                       (hx + side*94*scale, sh_y+138*scale)], b["cape_in"], sw=2))

    # helmet: rounded dome over head + beak visor
    s.append(path(f"M {hx-hr*1.18} {hy+hr*0.5} L {hx-hr*1.18} {hy-hr*0.5} "
                  f"Q {hx} {hy-hr*1.85} {hx+hr*1.18} {hy-hr*0.5} "
                  f"L {hx+hr*1.18} {hy+hr*0.5} Q {hx} {hy+hr*0.9} {hx-hr*1.18} {hy+hr*0.5} Z", b["helmet"]))
    # helmet crown second tone
    s.append(path(f"M {hx-hr*1.18} {hy-hr*0.5} Q {hx} {hy-hr*1.85} {hx+hr*1.18} {hy-hr*0.5} "
                  f"Q {hx} {hy-hr*0.75} {hx-hr*1.18} {hy-hr*0.5} Z", b["helmet_2"]))
    # face opening (lower face exposed by design)
    s.append(path(f"M {hx-hr*0.72} {hy+hr*0.55} Q {hx} {hy+hr*1.25} {hx+hr*0.72} {hy+hr*0.55} "
                  f"Q {hx} {hy+hr*0.45} {hx-hr*0.72} {hy+hr*0.55} Z", ch["human"]["skin"], sw=1.6))
    # beak visor (gold), pointing down-over the face guard
    s.append(poly([(hx-8*scale, hy-hr*0.15), (hx+8*scale, hy-hr*0.15), (hx, hy+hr*0.62)], b["beak"], sw=2))
    # eye slits
    for side in (-1, 1):
        s.append(f'<ellipse cx="{hx+side*hr*0.5}" cy="{hy-hr*0.28}" rx="{4*scale}" ry="{2.6*scale}" fill="{INK}" stroke="none"/>')
    # chest emblem: stylised G-mark (circle + wing chevron)
    cy = sh_y + 34*scale
    s.append(circle(hx, cy, 11*scale, b["gloves"], sw=2))
    s.append(poly([(hx-7*scale, cy+2*scale), (hx, cy-6*scale), (hx+7*scale, cy+2*scale),
                   (hx, cy+6*scale)], b["cape_in"], sw=1.6))
    # boot / glove accents
    return "\n".join(s)

# --- Demon Form: bird-headed winged warrior, neon eyes, dark palette
def demon_figure(ch, scale=1.0):
    d = ch["dem"]
    s = []
    hx = 120
    hy = 70*scale
    hr = 26*scale
    sh_y = hy + hr + 10*scale
    waist_y = sh_y + 84*scale
    hip_y = waist_y + 20*scale
    knee_y = hip_y + 88*scale
    ankle_y = knee_y + 80*scale

    # big wings behind
    for side in (-1, 1):
        outer = [
            (hx + side*20*scale, sh_y+8*scale),
            (hx + side*160*scale, sh_y-36*scale),
            (hx + side*190*scale, sh_y+60*scale),
            (hx + side*150*scale, sh_y+150*scale),
            (hx + side*70*scale, waist_y+66*scale),
            (hx + side*24*scale, sh_y+30*scale),
        ]
        s.append(poly(outer, d["wings"], sw=3))
        # wing interior flash
        s.append(poly([
            (hx + side*160*scale, sh_y-30*scale),
            (hx + side*186*scale, sh_y+56*scale),
            (hx + side*150*scale, sh_y+60*scale),
        ], d["wing_in"], sw=2))
        # feather lines
        for k in range(1, 4):
            x1 = hx + side*(40 + k*34)*scale
            y1 = sh_y + (34 - k*8)*scale
            x2 = hx + side*(176 - k*26)*scale
            y2 = sh_y + (44 + k*30)*scale
            s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="1.6" opacity="0.5"/>')

    # legs: digitigrade talon limbs
    for side in (-1, 1):
        lx = hx + side*20*scale
        s.append(path(f"M {lx-10*scale} {hip_y} L {lx+10*scale} {hip_y} "
                      f"L {lx+side*14*scale+9*scale} {knee_y} L {lx+side*14*scale-9*scale} {knee_y} Z", d["body"]))
        s.append(path(f"M {lx+side*14*scale-9*scale} {knee_y} L {lx+side*14*scale+9*scale} {knee_y} "
                      f"L {lx+side*6*scale+7*scale} {ankle_y} L {lx+side*6*scale-7*scale} {ankle_y} Z", d["limbs"]))
        # talon foot: 3 claws
        fx = lx + side*6*scale
        for cl in (-1, 0, 1):
            s.append(poly([(fx+cl*8*scale-4*scale, ankle_y), (fx+cl*8*scale+4*scale, ankle_y),
                           (fx+cl*9*scale, ankle_y+18*scale)], d["limbs"], sw=2))

    # torso
    s.append(path(f"M {hx-26*scale} {sh_y} Q {hx} {sh_y-10*scale} {hx+26*scale} {sh_y} "
                  f"L {hx+20*scale} {waist_y} L {hx-20*scale} {waist_y} Z", d["body"]))
    # rib/strata accents
    s.append(path(f"M {hx-24*scale} {sh_y+22*scale} Q {hx} {sh_y+30*scale} {hx+24*scale} {sh_y+22*scale} "
                  f"Q {hx} {sh_y+26*scale} {hx-24*scale} {sh_y+22*scale} Z", d["wing_in"], sw=1.5))

    # arms with talon claws
    for side in (-1, 1):
        ax = hx + side*26*scale
        ex, ey = ax + side*22*scale, sh_y + 44*scale
        wx, wy = ex + side*18*scale, ey + 44*scale
        s.append(path(f"M {ax} {sh_y+4*scale} L {ax+side*10*scale} {sh_y+9*scale} "
                      f"L {ex+side*8*scale} {ey} L {ex-side*7*scale} {ey+5*scale} Z", d["body"]))
        s.append(path(f"M {ex-side*7*scale} {ey+4*scale} L {ex+side*8*scale} {ey} "
                      f"L {wx+side*6*scale} {wy} L {wx-side*6*scale} {wy+5*scale} Z", d["limbs"]))
        for cl in (-1, 0, 1):
            s.append(poly([(wx+cl*7*scale-3.4*scale, wy+5*scale), (wx+cl*7*scale+3.4*scale, wy+5*scale),
                           (wx+cl*8.5*scale, wy+19*scale)], d["limbs"], sw=1.8))

    # neck + bird head
    s.append(poly([(hx-8*scale, hy+hr*0.4), (hx+8*scale, hy+hr*0.4),
                   (hx+7*scale, hy+hr*0.95), (hx-7*scale, hy+hr*0.95)], d["head"], sw=2.2))
    # head dome
    s.append(path(f"M {hx-hr} {hy+hr*0.35} L {hx-hr} {hy-hr*0.35} "
                  f"Q {hx} {hy-hr*1.5} {hx+hr} {hy-hr*0.35} "
                  f"L {hx+hr} {hy+hr*0.35} Q {hx} {hy+hr*0.8} {hx-hr} {hy+hr*0.35} Z", d["head"], sw=3))
    # head second tone (crown strata / tufts)
    s.append(path(f"M {hx-hr} {hy-hr*0.35} Q {hx} {hy-hr*1.5} {hx+hr} {hy-hr*0.35} "
                  f"Q {hx} {hy-hr*0.55} {hx-hr} {hy-hr*0.35} Z", d["head_2"], sw=2))
    # ear tufts (owl)
    if ch["key"] == "jinpei":
        for side in (-1, 1):
            s.append(poly([(hx+side*hr*0.55, hy-hr*0.75), (hx+side*hr*1.25, hy-hr*1.55),
                           (hx+side*hr*0.85, hy-hr*0.35)], d["head_2"], sw=2.2))
    # beak
    s.append(poly([(hx-9*scale, hy+hr*0.25), (hx+9*scale, hy+hr*0.25), (hx+3*scale, hy+hr*1.05),
                   (hx-3*scale, hy+hr*1.05)], d["beak"], sw=2.2))
    s.append(f'<line x1="{hx-9*scale}" y1="{hy+hr*0.42}" x2="{hx+9*scale}" y2="{hy+hr*0.42}" stroke="{INK}" stroke-width="1.6"/>')
    # NEON EYES with glow
    glow = f'<filter id="neon{ch["key"]}" x="-120%" y="-120%" width="340%" height="340%">' \
           f'<feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    for side in (-1, 1):
        exx, eyy = hx + side*hr*0.5, hy - hr*0.18
        s.append(f'<ellipse cx="{exx}" cy="{eyy}" rx="{6.5*scale}" ry="{4.6*scale}" fill="{d["eyes"]}" filter="url(#neon{ch["key"]})" stroke="none"/>')
    return glow, "\n".join(s)

# ----------------------------------------------------------------------
# SHEET assembly
# ----------------------------------------------------------------------
def sheet(ch):
    W, H = 1600, 1000
    s = []
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI, sans-serif">')
    # background
    s.append(rect(0, 0, W, H, PAPER))
    s.append(rect(0, 0, W, 12, ch["accent"]))
    # subtle grid
    for gy in range(0, H, 50):
        s.append(f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="{RULE}" stroke-width="0.5" opacity="0.25"/>')
    for gx in range(0, W, 50):
        s.append(f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}" stroke="{RULE}" stroke-width="0.5" opacity="0.25"/>')

    # ---------- header ----------
    s.append(text(40, 62, "SCIENCE NINJA TEAM GATCHAMAN \u00b7 OFFICIAL CHARACTER DESIGN SHEET", 15, TEXT_FAINT, "800", spacing="3"))
    s.append(text(40, 116, ch["name"], 42, TEXT, "900"))
    s.append(text(40, 148, f'{ch["jp"]}  \u2014  {ch["species"]}', 16, TEXT_DIM, "600", spacing="1"))
    # slot badge
    s.append(rect(1290, 40, 270, 96, PAPER_2, RULE, 1.5, rx=10))
    s.append(rect(1290, 40, 270, 10, ch["accent"], rx=0))
    s.append(text(1314, 88, ch["slot"], 40, ch["accent"], "900"))
    s.append(text(1314, 116, f'{ch["neon_name"]} {ch["neon"]}', 13, TEXT_DIM, "700"))
    # register note
    s.append(text(40, 176, ch["register"], 13, TEXT_FAINT, "600", style="italic"))
    s.append(f'<line x1="40" y1="196" x2="1560" y2="196" stroke="{RULE}" stroke-width="1.5"/>')

    # ---------- three figure stages ----------
    labels = [("1 \u00b7 CIVILIAN / HUMAN", ch["human"], 200, 0.88),
              ("2 \u00b7 BIRD STYLE", None, 640, 0.88),
              ("3 \u00b7 DEMON FORM", None, 1080, 0.80)]
    # stage frames
    for (lab, _, x, sc) in labels:
        s.append(rect(x, 216, 400, 560, PAPER_2, RULE, 1.5, rx=12))
        s.append(text(x+20, 246, lab, 13, ch["accent"], "800", spacing="2"))
        # ground ellipse
        s.append(f'<ellipse cx="{x+200}" cy="{216+560-38}" rx="120" ry="16" fill="#000" opacity="0.35"/>')

    # 1 civilian
    cx_off = 200+200-120
    civ = ch["civ"]
    civ_map = dict(top=civ["top"], pants=civ["pants"], shoes=civ["shoes"])
    hum = humanoid(ch["human"], civ_map, ch["human"]["hair_kind"], ch["human"].get("build","normal"), ch["human"].get("scale",1.0))
    s.append(f'<g transform="translate({cx_off},240)">{hum}</g>')
    s.append(text(200+20, 216+560-14, civ["notes"][:70], 11.5, TEXT_FAINT, "600"))

    # 2 bird style
    bx_off = 640+200-120
    bird = bird_figure(ch)
    s.append(f'<g transform="translate({bx_off},238)">{bird}</g>')
    s.append(text(640+20, 216+560-14, f'{ch["birdstyle"]} \u2014 \u201cBird, Go!\u201d voice-print 3,600 MHz+', 11.5, TEXT_FAINT, "600"))

    # 3 demon form
    dx_off = 1080+200-120
    glow, dem = demon_figure(ch)
    s.append(f'<g transform="translate({dx_off},236)">{dem}</g>')
    s.append(text(1080+20, 216+560-14, f'{ch["demon"]} \u2014 {ch["neon_name"]} eyes', 11.5, TEXT_FAINT, "600"))
    # stage arrows
    for ax in (608, 1048):
        s.append(f'<path d="M {ax} 500 L {ax+28} 500 M {ax+20} 492 L {ax+28} 500 L {ax+20} 508" stroke="{GOLD_DIM}" stroke-width="3" fill="none"/>')

    # ---------- design keys box ----------
    s.append(rect(40, 812, 620, 150, PAPER_2, RULE, 1.5, rx=12))
    s.append(text(64, 842, "DESIGN KEYS \u00b7 ARTIST NOTES", 13, GOLD, "800", spacing="2"))
    for i, k in enumerate(ch["keys"][:4]):
        yy = 868 + i*24
        s.append(f'<rect x="64" y="{yy-8}" width="6" height="6" fill="{GOLD_DIM}"/>')
        s.append(text(80, yy, k[:86], 12.5, TEXT_DIM, "600"))

    # ---------- palette swatches ----------
    s.append(rect(690, 812, 870, 150, PAPER_2, RULE, 1.5, rx=12))
    s.append(text(714, 842, f'COLOR PALETTE CODEX \u00b7 {len(ch["swatches"])} REGISTERED HEXES \u00b7 PRODUCTION CANON', 13, GOLD, "800", spacing="2"))
    cols = 15
    sw_w, sw_h = 46, 18
    x0, y0 = 714, 852
    for i, (name, hx) in enumerate(ch["swatches"]):
        r, c = divmod(i, cols)
        x = x0 + c*(sw_w+9)
        y = y0 + r*40
        if y + sw_h > 946: break
        s.append(rect(x, y, sw_w, sw_h, hx, "rgba(255,255,255,0.25)", 1, rx=3))
        s.append(text(x+1, y+sw_h+10, hx, 7.5, TEXT_DIM, "700"))
        s.append(text(x+1, y+sw_h+18, name[:10], 6.5, TEXT_FAINT, "600"))

    # footer
    s.append(f'<line x1="40" y1="972" x2="1560" y2="972" stroke="{RULE}" stroke-width="1"/>')
    s.append(text(40, 990, "GATCHAMAN PRODUCTION COMMITTEE \u00b7 CHARACTER SHEETS COMPENDIUM EDITION 5.0 \u00b7 PALETTE \u00b6 COLOR PALETTE CODEX", 10.5, TEXT_FAINT, "700", spacing="1.5"))
    s.append(text(1560, 990, "DO NOT INTRODUCE UNREGISTERED HUES", 10.5, GOLD_DIM, "800", anchor="end", spacing="1.5"))
    s.append(glow)
    s.append("</svg>")
    return "\n".join(s)

# ----------------------------------------------------------------------
# team illustrations
# ----------------------------------------------------------------------
def team_keyvisual():
    W, H = 1600, 900
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI, sans-serif">']
    s.append(f'''<defs>
      <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#0C1119"/><stop offset="55%" stop-color="#14213B"/><stop offset="100%" stop-color="#1B2B45"/>
      </linearGradient>
      <radialGradient id="sun" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stop-color="#F2C94C" stop-opacity="0.95"/><stop offset="60%" stop-color="#F2C94C" stop-opacity="0.35"/><stop offset="100%" stop-color="#F2C94C" stop-opacity="0"/>
      </radialGradient>
      <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#101B36"/><stop offset="100%" stop-color="#060A10"/>
      </linearGradient>
    </defs>''')
    s.append(rect(0, 0, W, H, "url(#sky)", "none"))
    # stars
    import random
    random.seed(7)
    for _ in range(90):
        x, y = random.random()*W, random.random()*H*0.45
        r = random.random()*1.4+0.4
        o = random.random()*0.6+0.15
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#E5B83B" opacity="{o:.2f}"/>')
    # sun + glow
    s.append(f'<ellipse cx="800" cy="640" rx="460" ry="300" fill="url(#sun)"/>')
    s.append(circle(800, 640, 110, "#F2C94C", "none", 0))
    # sea
    s.append(f'<rect x="0" y="700" width="{W}" height="200" fill="url(#sea)"/>')
    # sun path on water
    for i in range(9):
        y = 706 + i*20
        w = 240 - i*18
        o = 0.5 - i*0.045
        s.append(f'<ellipse cx="800" cy="{y}" rx="{max(w,30)}" ry="4" fill="#F2C94C" opacity="{max(o,0.05):.2f}"/>')
    # distant God Bird silhouette
    gb = "M 300 150 L 360 168 L 348 196 L 316 190 L 296 172 Z"
    s.append(f'<path d="{gb}" fill="#0A0E15" opacity="0.9"/>')
    s.append(f'<path d="M 300 150 L 360 168 L 330 172 Z" fill="#1B2B45"/>')
    # five bird-form flight silhouettes (species-coded)
    flights = [
        (430, 300, "#F5F6F8", 1.15, "ken"),   # white falcon, high
        (640, 240, "#4DA6FF", 1.0, "jun"),    # blue condor
        (850, 310, "#C9242B", 1.05, "joe"),   # red hawk
        (1060, 250, "#2E7D32", 1.1, "ryu"),   # green eagle
        (1240, 330, "#F2C811", 0.85, "jinpei")# yellow owl, low
    ]
    for (fx, fy, col, sc, key) in flights:
        ch = next(c for c in CHARS if c["key"] == key)
        b = ch["bird"]
        # stylised diving raptor: body + two swept wings + tail
        body = f"M {fx} {fy} L {fx+34*sc} {fy+14*sc} L {fx+12*sc} {fy+30*sc} Z"
        s.append(f'<path d="{body}" fill="{b["suit"]}" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M {fx} {fy} L {fx-92*sc} {fy-26*sc} L {fx-70*sc} {fy+34*sc} L {fx-8*sc} {fy+16*sc} Z" fill="{b["cape"]}" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M {fx+6*sc} {fy+4*sc} L {fx+96*sc} {fy-30*sc} L {fx+74*sc} {fy+30*sc} L {fx+8*sc} {fy+18*sc} Z" fill="{b["cape"]}" stroke="{INK}" stroke-width="2"/>')
        # cape interior flash
        s.append(f'<path d="M {fx-8*sc} {fy+16*sc} L {fx-70*sc} {fy+34*sc} L {fx-60*sc} {fy+20*sc} Z" fill="{b["cape_in"]}"/>')
        s.append(f'<path d="M {fx+8*sc} {fy+18*sc} L {fx+74*sc} {fy+30*sc} L {fx+64*sc} {fy+16*sc} Z" fill="{b["cape_in"]}"/>')
        # helmet head
        s.append(f'<circle cx="{fx+20*sc}" cy="{fy+2*sc}" r="{11*sc}" fill="{b["helmet"]}" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M {fx+26*sc} {fy-2*sc} L {fx+42*sc} {fy+8*sc} L {fx+26*sc} {fy+10*sc} Z" fill="{b["beak"]}" stroke="{INK}" stroke-width="1.6"/>')
        s.append(f'<circle cx="{fx+22*sc}" cy="{fy}" r="{2.6*sc}" fill="{ch["neon"]}" opacity="0.9"/>')
        # tail
        s.append(f'<path d="M {fx+12*sc} {fy+30*sc} L {fx-6*sc} {fy+58*sc} L {fx+22*sc} {fy+40*sc} Z" fill="{b["cape"]}" stroke="{INK}" stroke-width="1.6"/>')
        # name tag
        s.append(text(fx-40*sc, fy+120*sc, f'{ch["slot"]} {key.upper()}', 12, TEXT_DIM, "800", spacing="2"))
    # title lockup
    s.append(f'<rect x="0" y="780" width="{W}" height="120" fill="#060A10" opacity="0.82"/>')
    s.append(f'<line x1="0" y1="780" x2="{W}" y2="780" stroke="{GOLD_DIM}" stroke-width="2"/>')
    s.append(text(W/2, 838, "SCIENCE NINJA TEAM", 34, TEXT_DIM, "300", "middle", spacing="14"))
    s.append(text(W/2, 888, "GATCHAMAN", 44, GOLD, "900", "middle", spacing="8"))
    s.append("</svg>")
    return "\n".join(s)

def demon_lineup():
    W, H = 1700, 760
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI, sans-serif">']
    s.append(rect(0, 0, W, H, "#060910"))
    # faint moon
    s.append(f'<circle cx="{W/2}" cy="-140" r="420" fill="#0F1524" opacity="0.9"/>')
    import random
    random.seed(3)
    for _ in range(70):
        x, y = random.random()*W, random.random()*H*0.5
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.random()*1.2+0.3:.1f}" fill="#E8EDF4" opacity="{random.random()*0.4+0.1:.2f}"/>')
    s.append(text(60, 70, "THE FIVE DEMON FORMS", 30, TEXT, "900", spacing="6"))
    s.append(text(60, 102, "\u201cWhen you see neon, something irreversible is happening.\u201d \u2014 chromatic storytelling law, Master Series Bible Part VII", 14, TEXT_DIM, "600", style="italic"))
    # filters
    filters = []
    for ch in CHARS:
        filters.append(f'<filter id="glow-{ch["key"]}" x="-150%" y="-150%" width="400%" height="400%">'
                       f'<feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/>'
                       f'<feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
    s.append("<defs>" + "".join(filters) + "</defs>")
    x = 130
    short_names = {"ken": "KEN", "jun": "JUN", "joe": "JOE", "ryu": "RYU", "jinpei": "JINPEI"}
    for ch in CHARS:
        glow, fig = demon_figure(ch, scale=0.98)
        # strip per-figure filter id remap: reuse id with key
        fig = fig.replace(f'filter="url(#neon{ch["key"]})"', f'filter="url(#glow-{ch["key"]})"')
        s.append(f'<g transform="translate({x-120+0},110)">{fig}</g>')
        # pedestal
        s.append(f'<ellipse cx="{x}" cy="{636}" rx="96" ry="14" fill="#000" opacity="0.6"/>')
        # neon underline
        s.append(f'<rect x="{x-90}" y="640" width="180" height="4" rx="2" fill="{ch["neon"]}" filter="url(#glow-{ch["key"]})"/>')
        s.append(text(x, 674, f'{ch["slot"]} \u00b7 {short_names[ch["key"]]}', 16, TEXT, "900", "middle"))
        s.append(text(x, 700, f'{ch["species"]}', 11.5, TEXT_DIM, "700", "middle", spacing="1.5"))
        s.append(text(x, 726, f'{ch["neon_name"]}  {ch["neon"]}', 12, ch["neon"], "800", "middle"))
        x += 300
    s.append("</svg>")
    return "\n".join(s)

# ----------------------------------------------------------------------
def main():
    os.makedirs(OUT, exist_ok=True)
    for ch in CHARS:
        fn = os.path.join(OUT, f'sheet_{ch["key"]}.svg')
        with open(fn, "w", encoding="utf-8") as f:
            f.write(sheet(ch))
        print("wrote", fn)
    fn = os.path.join(OUT, "team_keyvisual.svg")
    with open(fn, "w", encoding="utf-8") as f:
        f.write(team_keyvisual())
    print("wrote", fn)
    fn = os.path.join(OUT, "demon_forms_lineup.svg")
    with open(fn, "w", encoding="utf-8") as f:
        f.write(demon_lineup())
    print("wrote", fn)

if __name__ == "__main__":
    main()
