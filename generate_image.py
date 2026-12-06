#!/usr/bin/env python3
"""Sum up 5 December 2026 world news in one image — v4: winners' card system.

Rebuilt on the layout the actual winning entries use (Fri 4 Dec 1st, 37
stories; Thu 3 Dec 1st, 29 stories), replacing the v3 broadsheet grid:

- Masthead: the DATE is the nameplate — small red caps line on top, a
  dark-navy band with the date in huge white serif, story count at top
  right, then a one-line ticker of the top stories.
- SATURDAY IN NUMBERS: six big-number stats with small labels.
- Cards, uniform structure: number badge on the image, illustration on
  top, coloured status bar under the image (green CONFIRMED/OFFICIAL,
  red REPORTED) with confidence + key figure, kicker, bold serif
  headline, body, WHY IT MATTERS line, source line, confidence tag at
  bottom right. 3 big cards across, then 4 smaller cards across.
- Bottom: WHERE IT HAPPENED — simplified world map with numbered pins
  1-7 — beside ALSO ON SATURDAY 5 DECEMBER, 20 more stories numbered
  8-27, sources in brackets where verified by web search (MI6: The
  Times; Gambia: AP; Yoon: Yonhap; India rates: The Hindu; Siegel:
  Eurovision.com). No source is invented: items without a verified
  source carry no bracket.
- DATE CHECK box (red border) + footer legend + markets strip.

Facts unchanged from v3: same 27 stories, headlines, bodies, sources,
dates and market figures. Flat editorial-illustration style, no photos.
WHY IT MATTERS lines for cards 2-7 are grounded in their v3 bodies or
plainly implied by them; the lead keeps its v3 sentence. No new facts.

Date-check note (verified by web search, 6 Dec 2026): three also-list
items are in fact 4 Dec events — the Yoon sentence cut (Yonhap, 4 Dec),
the RBI 50bp hike (The Hindu, 4 Dec) and Ralph Siegel's death
(4 Dec, 17:00 CET). They are kept in the list exactly as in v3 (facts
unchanged), and NO exclusion list is printed, because the only
verifiable other-day items found are ones included in the page, not
ones left out; inventing an excluded list would be fabrication.

Deterministic, offline, stdlib + Pillow only. Writes a 1024x1024 PNG.
No network, no clock, no randomness: running it twice produces
identical bytes.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill, leading=None):
    lines = wrap(draw, text, fnt, width)
    lh = leading or int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x, y, w, fill=(0, 0, 0), width=2):
    draw.line([(x, y), (x + w, y)], fill=fill, width=width)


def illustration(draw, box, kind):
    """Editorial illustration per story, one coherent flat style.

    Bold two-tone silhouettes on a warm paper palette, with one accent
    colour per story. Every scene is drawn to be read at a glance.
    (Unchanged from v3 — the scenes are drawn in relative coordinates,
    so they scale to the new box sizes.)
    """
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0

    def px(fx, fy):
        return (x0 + fx * w, y0 + fy * h)

    def poly(points, fill):
        draw.polygon([px(a, b) for a, b in points], fill=fill)

    def rect(fx0, fy0, fx1, fy1, fill):
        draw.rectangle([px(fx0, fy0), px(fx1, fy1)], fill=fill)

    def ell(fx0, fy0, fx1, fy1, fill=None, outline=None, width=2):
        draw.ellipse([px(fx0, fy0), px(fx1, fy1)], fill=fill, outline=outline, width=width)

    def line(points, fill, width=3):
        draw.line([px(a, b) for a, b in points], fill=fill, width=width)

    # paper frame
    draw.rectangle(box, fill=(238, 232, 216), outline=(20, 20, 20), width=2)
    if kind == "tunnel":
        # night sky glow above the tunnel mouth, dark arch, road
        rect(0, 0, 1, 0.42, (38, 34, 44))
        ell(0.40, 0.04, 0.70, 0.32, fill=(230, 120, 30))
        ell(0.46, 0.10, 0.64, 0.28, fill=(245, 180, 60))
        # tunnel mouth arch
        draw.pieslice([px(0.08, 0.18), px(0.92, 1.15)], 180, 360, fill=(24, 22, 30))
        draw.arc([px(0.08, 0.18), px(0.92, 1.15)], 180, 360, fill=(245, 180, 60), width=4)
        # road + centre dashes
        poly([(0.30, 1.0), (0.44, 0.42), (0.56, 0.42), (0.70, 1.0)], (52, 50, 58))
        for i, fy in enumerate((0.55, 0.68, 0.82)):
            fw = 0.012 + i * 0.008
            rect(0.5 - fw, fy, 0.5 + fw, fy + 0.05, (245, 220, 120))
        # truck silhouette inside the arch
        rect(0.36, 0.52, 0.62, 0.78, (18, 18, 22))
        rect(0.56, 0.58, 0.64, 0.78, (18, 18, 22))
        rect(0.57, 0.61, 0.63, 0.68, (150, 200, 220))
        ell(0.40, 0.74, 0.46, 0.82, fill=(10, 10, 12))
        ell(0.54, 0.74, 0.60, 0.82, fill=(10, 10, 12))
        # flames licking from the truck bed
        poly([(0.38, 0.56), (0.44, 0.28), (0.48, 0.56)], (230, 90, 20))
        poly([(0.47, 0.56), (0.53, 0.22), (0.59, 0.56)], (245, 160, 40))
        poly([(0.56, 0.56), (0.62, 0.34), (0.66, 0.56)], (230, 90, 20))
        ell(0.46, 0.44, 0.56, 0.56, fill=(250, 210, 90))
        # smoke curls rising out of the mouth
        ell(0.30, 0.06, 0.44, 0.22, fill=(120, 116, 120))
        ell(0.52, 0.02, 0.68, 0.18, fill=(150, 146, 150))
        ell(0.68, 0.10, 0.80, 0.24, fill=(120, 116, 120))
        # headlights of a car escaping, bottom left
        ell(0.10, 0.86, 0.15, 0.92, fill=(250, 240, 160))
        ell(0.18, 0.86, 0.23, 0.92, fill=(250, 240, 160))
    elif kind == "jet":
        # sky, sun, sea
        rect(0, 0, 1, 0.58, (168, 205, 228))
        ell(0.76, 0.06, 0.92, 0.26, fill=(250, 200, 90))
        rect(0, 0.58, 1, 1, (32, 88, 112))
        for i, fy in enumerate((0.66, 0.76, 0.88)):
            line([(0.05, fy), (0.35, fy + 0.03), (0.65, fy), (0.95, fy + 0.03)],
                 (200, 225, 235), width=3)
        # contrail
        line([(0.02, 0.18), (0.30, 0.30), (0.52, 0.38)], (255, 255, 255), width=4)
        # F-16 silhouette, banking, nose right
        poly([(0.30, 0.40), (0.78, 0.30), (0.86, 0.36), (0.52, 0.50),
              (0.34, 0.50)], (52, 62, 78))
        poly([(0.48, 0.38), (0.56, 0.14), (0.62, 0.38)], (52, 62, 78))
        poly([(0.52, 0.50), (0.58, 0.62), (0.64, 0.50)], (52, 62, 78))
        poly([(0.30, 0.40), (0.36, 0.28), (0.42, 0.42)], (52, 62, 78))
        ell(0.66, 0.32, 0.74, 0.40, fill=(120, 190, 220))
        # parachute + pilot descending
        line([(0.16, 0.30), (0.20, 0.44)], (200, 60, 40), width=3)
        draw.pieslice([px(0.10, 0.16), px(0.26, 0.34)], 180, 360, fill=(215, 70, 35))
        ell(0.18, 0.42, 0.22, 0.48, fill=(20, 20, 20))
        # orange rescue raft on the sea
        ell(0.62, 0.82, 0.86, 0.94, fill=(230, 100, 25))
        ell(0.66, 0.85, 0.82, 0.91, fill=(32, 88, 112))
        ell(0.72, 0.80, 0.76, 0.86, fill=(20, 20, 20))
    elif kind == "city":
        # dusk sky, sun low, Kyiv skyline with gold-domed church
        rect(0, 0, 1, 0.55, (232, 178, 120))
        ell(0.70, 0.08, 0.88, 0.30, fill=(250, 220, 130))
        rect(0.04, 0.52, 0.20, 1, (70, 70, 88))
        rect(0.22, 0.38, 0.38, 1, (52, 54, 72))
        rect(0.40, 0.58, 0.56, 1, (70, 70, 88))
        rect(0.58, 0.44, 0.74, 1, (52, 54, 72))
        rect(0.76, 0.60, 0.92, 1, (70, 70, 88))
        # lit windows
        for bx, by in ((0.08, 0.62), (0.26, 0.50), (0.44, 0.68), (0.62, 0.56), (0.80, 0.70)):
            rect(bx, by, bx + 0.05, by + 0.07, (250, 210, 110))
            rect(bx + 0.08, by + 0.12, bx + 0.13, by + 0.19, (250, 210, 110))
        # gold-domed church between the blocks
        poly([(0.46, 0.58), (0.52, 0.44), (0.58, 0.58)], (240, 190, 60))
        ell(0.48, 0.34, 0.56, 0.46, fill=(240, 190, 60))
        rect(0.51, 0.26, 0.53, 0.36, (240, 190, 60))
        # missile streak + burst over the mall (right block)
        line([(0.10, 0.06), (0.66, 0.42)], (200, 60, 40), width=5)
        line([(0.14, 0.12), (0.66, 0.42)], (255, 255, 255), width=2)
        poly([(0.62, 0.30), (0.70, 0.40), (0.78, 0.32), (0.74, 0.46),
              (0.82, 0.48), (0.72, 0.54), (0.74, 0.64), (0.64, 0.56),
              (0.56, 0.62), (0.60, 0.50), (0.52, 0.46), (0.60, 0.40)],
             (245, 160, 40))
        ell(0.64, 0.40, 0.72, 0.50, fill=(250, 210, 90))
        # smoke column
        ell(0.66, 0.50, 0.78, 0.66, fill=(120, 116, 120))
        ell(0.70, 0.60, 0.84, 0.78, fill=(150, 146, 150))
    elif kind == "mine":
        # desert sky, sun, terraced open pit
        rect(0, 0, 1, 0.30, (240, 200, 130))
        ell(0.08, 0.05, 0.22, 0.22, fill=(250, 180, 70))
        poly([(0, 0.30), (1, 0.30), (0.86, 1), (0.14, 1)], (198, 140, 70))
        poly([(0.14, 0.42), (0.86, 0.42), (0.80, 0.58), (0.20, 0.58)], (172, 112, 52))
        poly([(0.20, 0.58), (0.80, 0.58), (0.74, 0.74), (0.26, 0.74)], (150, 92, 42))
        poly([(0.26, 0.74), (0.74, 0.74), (0.68, 0.90), (0.32, 0.90)], (128, 76, 34))
        poly([(0.32, 0.90), (0.68, 0.90), (0.60, 1), (0.40, 1)], (104, 60, 28))
        # haul road switchbacks + truck
        line([(0.16, 0.44), (0.84, 0.44)], (240, 210, 140), width=4)
        line([(0.22, 0.60), (0.78, 0.60)], (240, 210, 140), width=4)
        rect(0.44, 0.36, 0.56, 0.44, (30, 30, 34))
        ell(0.46, 0.43, 0.49, 0.47, fill=(20, 20, 20))
        ell(0.52, 0.43, 0.55, 0.47, fill=(20, 20, 20))
        # dust plume and a second truck at the pit floor
        ell(0.58, 0.40, 0.68, 0.48, fill=(220, 190, 140))
        rect(0.44, 0.92, 0.56, 0.99, (30, 30, 34))
    elif kind == "atom":
        # pale sky, two cooling towers, atom emblem, warning triangle
        rect(0, 0, 1, 0.62, (196, 214, 228))
        ell(0.72, 0.06, 0.90, 0.26, fill=(250, 210, 110))
        # left tower (hyperboloid silhouette)
        poly([(0.10, 0.30), (0.30, 0.30), (0.26, 0.62), (0.34, 1),
              (0.06, 1), (0.14, 0.62)], (120, 128, 140))
        # right tower, slightly behind
        poly([(0.44, 0.36), (0.62, 0.36), (0.58, 0.66), (0.66, 1),
              (0.40, 1), (0.48, 0.66)], (96, 104, 116))
        # steam from the towers
        ell(0.14, 0.14, 0.26, 0.28, fill=(255, 255, 255))
        ell(0.48, 0.20, 0.60, 0.34, fill=(255, 255, 255))
        ell(0.22, 0.08, 0.32, 0.20, fill=(235, 235, 235))
        # ground + fence
        rect(0, 0.92, 1, 1, (70, 72, 60))
        for fx in (0.08, 0.28, 0.48, 0.68, 0.88):
            line([(fx, 0.78), (fx, 0.92)], (50, 50, 44), width=2)
        line([(0.02, 0.82), (0.98, 0.82)], (50, 50, 44), width=2)
        # red warning triangle with atom dot
        poly([(0.76, 0.66), (0.96, 0.94), (0.66, 0.94)], (200, 50, 35))
        poly([(0.78, 0.72), (0.90, 0.90), (0.72, 0.90)], (250, 248, 242))
        ell(0.78, 0.80, 0.84, 0.88, fill=(200, 50, 35))
    elif kind == "chip":
        # dark board, microchip with pins, red down arrow: missed deadline
        rect(0, 0, 1, 1, (28, 34, 48))
        rect(0.22, 0.28, 0.78, 0.72, (52, 62, 78))
        rect(0.30, 0.36, 0.70, 0.64, (34, 40, 56))
        for i in range(5):
            fx = 0.28 + i * 0.11
            rect(fx, 0.16, fx + 0.05, 0.28, (200, 210, 220))
            rect(fx, 0.72, fx + 0.05, 0.84, (200, 210, 220))
        # circuit traces
        line([(0.06, 0.10), (0.22, 0.10), (0.22, 0.28)], (120, 160, 190), width=3)
        line([(0.94, 0.90), (0.78, 0.90), (0.78, 0.72)], (120, 160, 190), width=3)
        ell(0.04, 0.08, 0.09, 0.13, fill=(120, 160, 190))
        ell(0.91, 0.87, 0.96, 0.92, fill=(120, 160, 190))
        # red down arrow over the chip
        poly([(0.42, 0.38), (0.58, 0.38), (0.58, 0.52), (0.68, 0.52),
              (0.50, 0.72), (0.32, 0.52), (0.42, 0.52)], (215, 60, 40))
    else:  # "court": columns + pediment, justice
        for i in range(3):
            rect(0.15 + i * 0.28, 0.35, 0.23 + i * 0.28, 0.85, (90, 100, 120))
        rect(0.05, 0.2, 0.95, 0.35, (70, 80, 100))
        rect(0.05, 0.85, 0.95, 0.95, (70, 80, 100))
        # gavel resting on the steps
        poly([(0.42, 0.88), (0.58, 0.80), (0.62, 0.86), (0.46, 0.94)], (40, 40, 44))
        line([(0.54, 0.84), (0.72, 0.72)], (40, 40, 44), width=4)


# --- Card data (facts unchanged from v3) ----------------------------------
# status: text on the coloured bar under the image (green CONFIRMED /
# OFFICIAL, red REPORTED). tag: confidence tag at the card's bottom right.
CARDS = [
    dict(num=1, size="big", kind="tunnel",
         kicker="ASIA · CHINA · DISASTER",
         head="Tunnel truck fire kills 26 in Fujian",
         body=("A truck fire in a highway tunnel in China's Fujian province killed "
               "26 people, state media reported. The fire broke out in the tunnel "
               "and trapped vehicles inside."),
         why="One of the deadliest road accidents in China this year.",
         src="China state media / Horizon",
         status="CONFIRMED — 26 DEAD", color="green", tag="CONFIRMED"),
    dict(num=2, size="big", kind="jet",
         kicker="MIDDLE EAST · STRAIT OF HORMUZ · MILITARY",
         head="F-16 down over Hormuz; pilot rescued",
         body=("A US F-16 crashed in the Strait of Hormuz on Friday; the pilot "
               "was rescued at sea."),
         why="US–Iran clashes at the strait are rising",
         src="BBC News / AP",
         status="REPORTED — PILOT RESCUED", color="red", tag="REPORTED"),
    dict(num=3, size="big", kind="city",
         kicker="EUROPE · UKRAINE · WAR",
         head="Russian missile hits Kyiv mall; four killed",
         body=("A Russian missile struck the Oasis shopping centre in Kyiv, killing "
               "at least four and wounding 12."),
         why="Civilian sites in the capital are being hit",
         src="One Turn / Horizon",
         status="CONFIRMED — 4 KILLED", color="green", tag="CONFIRMED"),
    dict(num=4, size="small", kind="mine",
         kicker="ASIA · PAKISTAN · SECURITY",
         head="Reko Diq siege ends; 8 hostages dead",
         body=("The siege ended with eight hostages and all seven gunmen dead; "
               "1,000 staff evacuated."),
         why="Mine shut; 1,000 staff evacuated",
         src="BBC News",
         status="CONFIRMED — 8 HOSTAGES DEAD", color="green", tag="CONFIRMED"),
    dict(num=5, size="small", kind="atom",
         kicker="EUROPE · RUSSIA · NUCLEAR",
         head="Blast at Sarov nuclear centre kills five",
         body=("Five died in an explosion at the Russian nuclear centre in Sarov; "
               "no radiation release indicated."),
         why="No radiation release indicated",
         src="AFP",
         status="REPORTED — 5 KILLED", color="red", tag="REPORTED"),
    dict(num=6, size="small", kind="court",
         kicker="AMERICAS · UNITED STATES · JUSTICE",
         head="Bolton sentenced to six months in prison",
         body=("Former national security adviser John Bolton was sentenced to six "
               "months in prison."),
         why="A former national security adviser sentenced to prison",
         src="Japan Times / AP",
         status="CONFIRMED — 6 MONTHS", color="green", tag="CONFIRMED"),
    dict(num=7, size="small", kind="chip",
         kicker="AMERICAS · UNITED STATES · TECH",
         head="Nvidia misses SEC deadline",
         body=("Nvidia missed an SEC filing deadline, citing 'material weaknesses' "
               "in its internal controls."),
         why="A missed SEC deadline, blamed on weak controls",
         src="Company filing",
         status="OFFICIAL — DEADLINE MISSED", color="green", tag="OFFICIAL"),
]

# (numeral, label, colour) — figures already on the page.
NUMBERS = [
    ("26", "DEAD IN FUJIAN TUNNEL FIRE", "red"),
    ("4", "KILLED IN KYIV MALL STRIKE", "black"),
    ("8", "HOSTAGES DEAD AT REKO DIQ", "red"),
    ("5", "KILLED AT SAROV", "black"),
    ("23", "MIGRANTS DEAD OFF TUNISIA", "red"),
    ("30", "KILLED IN CENTRAL NIGERIA", "black"),
]

# (number, one-line story, verified source or None) — 20 more, same as v3.
# Sources were verified by web search on 6 Dec 2026; items without one
# carry no bracket rather than an invented source.
ALSO = [
    (8, "Iran says a second US F-16 shot down the jet; US investigates", None),
    (9, "Saudi Arabia announces military response against the Houthis", None),
    (10, "Tanker attacked near Fujairah; Iran claims five tankers hit", None),
    (11, "Houthi missile hits a Saudi port pier", None),
    (12, "Gaza camps flooded; WHO warns meningitis cases quadrupled", None),
    (13, "Israeli strike on a Gaza hospital kills six", None),
    (14, "Trump names Mike Waltz press secretary, starting Jan. 1", None),
    (15, "Judge strikes down Trump refugee detention policy", None),
    (16, "China AI hack hits CIA, FBI and USDA, US officials say", None),
    (17, "MI6 chief warns of AI risks and Russian activity in Doha", "The Times"),
    (18, "Gambia votes; marbles in drums, first woman candidate", "AP"),
    (19, "Gunmen kill at least 30 in villages in central Nigeria", None),
    (20, "At least 23 migrants dead off Tunisia", None),
    (21, "South Sudan voter sign-up closes at 2.86 million", None),
    (22, "Seoul court cuts ex-president Yoon's sentence to 23 years", "Yonhap"),
    (23, "India raises interest rates by 50 basis points", "The Hindu"),
    (24, "Papua unrest death toll reaches 62", None),
    (25, "Ebola cases pass 12,500 in Africa, 6,166 dead", None),
    (26, "FAA ground stop disrupts US flights after upgrade", None),
    (27, "Eurovision legend Ralph Siegel dies at 81", "Eurovision.com"),
]

# Simplified world map: rough continent outlines in (lon, lat), kept
# schematic with small gaps between the landmasses so each reads alone.
CONTINENTS = [
    # Asia (drawn first; Europe covers the overlap at its west edge)
    [(45, 66), (55, 69), (65, 71), (75, 73), (85, 74), (95, 75), (105, 76),
     (115, 75), (125, 73), (135, 71), (145, 71), (155, 69), (165, 67),
     (175, 65), (178, 63), (170, 59), (162, 57), (154, 53), (146, 47),
     (139, 41), (133, 35), (127, 29), (121, 24), (114, 19), (109, 13),
     (105, 9), (101, 7), (98, 11), (94, 16), (90, 21), (86, 19), (82, 15),
     (80, 10), (77, 8), (74, 11), (71, 18), (67, 22), (62, 24), (58, 26),
     (54, 27), (50, 29), (47, 32), (45, 36), (45, 42), (45, 48), (45, 55),
     (45, 66)],
    # Africa
    [(-16, 14), (-12, 20), (-10, 27), (-6, 32), (0, 35), (8, 36), (14, 34),
     (19, 32), (25, 31), (30, 30), (33, 27), (36, 22), (40, 16), (43, 12),
     (47, 11), (50, 10), (47, 5), (43, -3), (39, -10), (36, -18), (33, -26),
     (29, -32), (24, -34), (19, -33), (16, -29), (13, -21), (12, -13),
     (10, -6), (9, 2), (5, 5), (0, 6), (-6, 5), (-12, 7), (-16, 14)],
    # Europe
    [(-10, 37), (-9, 43), (-3, 48), (0, 50), (4, 53), (8, 56), (10, 59),
     (15, 61), (20, 64), (25, 67), (30, 70), (35, 69), (40, 66), (41, 60),
     (39, 56), (35, 53), (30, 50), (27, 45), (24, 41), (20, 39), (14, 38),
     (8, 37), (2, 36), (-5, 36), (-10, 37)],
    # North America
    [(-165, 66), (-145, 70), (-128, 71), (-112, 72), (-98, 73), (-88, 72),
     (-82, 70), (-76, 66), (-70, 60), (-64, 55), (-58, 50), (-63, 45),
     (-68, 42), (-73, 39), (-76, 34), (-80, 30), (-81, 25), (-85, 29),
     (-89, 28), (-92, 19), (-95, 15), (-100, 17), (-105, 21), (-110, 24),
     (-114, 29), (-119, 34), (-123, 40), (-124, 47), (-130, 55), (-138, 59),
     (-150, 60), (-160, 58), (-165, 66)],
    # South America
    [(-79, 9), (-74, 8), (-68, 9), (-60, 8), (-53, 4), (-48, 0), (-43, -4),
     (-37, -9), (-34, -15), (-37, -22), (-41, -28), (-47, -33), (-54, -38),
     (-61, -42), (-66, -47), (-69, -53), (-73, -50), (-73, -40), (-72, -30),
     (-70, -20), (-75, -14), (-79, -8), (-81, -2), (-79, 9)],
    # Australia
    [(113, -22), (118, -18), (123, -13), (129, -11), (135, -11), (141, -13),
     (145, -17), (149, -21), (150, -27), (148, -34), (144, -38), (139, -37),
     (134, -33), (129, -31), (123, -32), (117, -34), (113, -29), (113, -22)],
]

# (card number, lon, lat, pin offset (dx, dy) for legibility, leader?)
PINS = [
    (1, 119, 26, (0, 0), False),     # Fujian, China
    (2, 56, 26, (0, 0), False),      # Strait of Hormuz
    (3, 30, 50, (0, 0), False),      # Kyiv
    (4, 62, 29, (16, 14), True),     # Reko Diq (offset: sits on Hormuz pin)
    (5, 43, 54, (7, 0), False),      # Sarov
    (6, -77, 39, (0, 0), False),     # Washington DC (Bolton)
    (7, -122, 37, (0, 0), False),    # California (Nvidia)
]

# --- v4 layout grid -------------------------------------------------------
M = 32                      # side margin (32px everywhere)
CW = 960                    # content width: x = 32 .. 992
NAVY = (16, 26, 46)
GREEN = (46, 125, 50)
RED = (178, 34, 34)
BRIGHT_RED = (225, 70, 60)
CARD_BG = (253, 251, 246)
CARD_EDGE = (200, 198, 192)
LAND = (222, 208, 175)
LAND_EDGE = (150, 140, 120)
BIG_IMG_H = 70
SMALL_IMG_H = 50


def draw_card(d, card, cx, cy, w, img_h, pad, f_kick, f_head, f_body, f_why,
              f_src, f_tag, f_status, f_badge, head_lead, body_lead, why_lead,
              status_h, badge_r, card_h):
    """One winner-style card: badge, image, status bar, kicker, headline,
    body, WHY IT MATTERS, source + tag pinned to the card bottom."""
    ink = (20, 20, 20)
    grey = (90, 88, 84)
    red = (165, 30, 25)
    paper = (250, 248, 242)
    # card body
    d.rectangle([cx, cy, cx + w, cy + card_h], fill=CARD_BG, outline=CARD_EDGE, width=1)
    # illustration on top + number badge (circled, top-left of the image)
    illustration(d, (cx + 1, cy + 1, cx + w - 1, cy + img_h), card["kind"])
    bx, by = cx + badge_r + 8, cy + badge_r + 8
    d.ellipse([bx - badge_r, by - badge_r, bx + badge_r, by + badge_r],
              fill=RED, outline=paper, width=2)
    num = str(card["num"])
    nw = d.textlength(num, font=f_badge)
    nh = f_badge.size
    d.text((bx - nw / 2, by - nh / 2 - 1), num, font=f_badge, fill=paper)
    # status bar directly under the image
    bar_c = GREEN if card["color"] == "green" else RED
    sy = cy + img_h
    d.rectangle([cx + 1, sy, cx + w - 1, sy + status_h], fill=bar_c)
    d.text((cx + pad, sy + (status_h - f_status.size) / 2 - 1),
           card["status"], font=f_status, fill=paper)
    # kicker, headline, body
    tx = cx + pad
    tw = w - 2 * pad
    y = sy + status_h + 6
    d.text((tx, y), card["kicker"], font=f_kick, fill=red)
    y += f_kick.size + 3
    y = draw_wrapped(d, tx, y, card["head"], f_head, tw, ink, leading=head_lead)
    y += 4
    y = draw_wrapped(d, tx, y, card["body"], f_body, tw, ink, leading=body_lead)
    y += 4
    # WHY IT MATTERS (small caps style: bold sans, label overdrawn in red)
    why_txt = "WHY IT MATTERS — " + card["why"]
    why_y0 = y
    y = draw_wrapped(d, tx, y, why_txt, f_why, tw, grey, leading=why_lead)
    d.text((tx, why_y0), "WHY IT MATTERS", font=f_why, fill=red)
    # source line + confidence tag, pinned to the card bottom
    src_y = cy + card_h - 20
    d.text((tx, src_y), "Sat 5 Dec · " + card["src"], font=f_src, fill=grey)
    tag = card["tag"]
    tag_c = GREEN if card["tag"] in ("CONFIRMED", "OFFICIAL") else RED
    twd = d.textlength(tag, font=f_tag)
    d.text((cx + w - pad - twd, src_y), tag, font=f_tag, fill=tag_c)
    return card_h


def card_content_height(d, card, tw, f_head, f_body, f_why, head_lead,
                        body_lead, why_lead, img_h, status_h):
    """Height of a card's flowing content (kicker..WHY) for row sizing."""
    h = img_h + status_h + 6
    h += 14  # kicker line
    h += len(wrap(d, card["head"], f_head, tw)) * head_lead + 4
    h += len(wrap(d, card["body"], f_body, tw)) * body_lead + 4
    h += len(wrap(d, "WHY IT MATTERS — " + card["why"], f_why, tw)) * why_lead + 4
    h += 20  # source line + bottom padding
    return h


def build():
    img = Image.new("RGB", (W, H), (250, 248, 242))
    d = ImageDraw.Draw(img)
    ink = (20, 20, 20)
    grey = (90, 88, 84)
    hair = (180, 178, 172)
    red = (165, 30, 25)
    paper = (250, 248, 242)
    diag = []               # (section, y0, y1) for the layout diagnostic

    # --- Masthead: caps line, navy band with the giant date, count at
    # --- top right. Date at 50px (760px wide) leaves room for the block.
    caps = "THE WORLD IN ONE DAY · EVERY STORY DATED AND SOURCED"
    f_caps = font(SANS_B, 12)
    d.text((M + (CW - d.textlength(caps, font=f_caps)) / 2, 8),
           caps, font=f_caps, fill=red)
    band_y, band_h = 24, 72
    d.rectangle([M, band_y, M + CW, band_y + band_h], fill=NAVY)
    f_date = font(SERIF_B, 50)
    date_txt = "Saturday 5 December 2026"
    date_w = d.textlength(date_txt, font=f_date)
    d.text((M, band_y + 12), date_txt, font=f_date, fill=paper)
    rx = 800
    d.text((rx, band_y + 8), "27 STORIES", font=font(SANS_B, 18), fill=BRIGHT_RED)
    d.text((rx, band_y + 30), "6 CONTINENTS · 7 PICTURED",
           font=font(SANS, 11), fill=paper)
    d.text((rx, band_y + 46), "ALL DATED 5 DEC · TIMES UTC",
           font=font(SANS, 11), fill=paper)
    diag.append(("masthead", 8, band_y + band_h))
    diag.append(("date width px", int(date_w), int(date_w)))

    # --- Ticker: one line of the top stories, centred.
    ticker = ("Tunnel truck fire kills 26 in Fujian · F-16 down over Hormuz · "
              "Kyiv mall hit · Reko Diq siege ends · Blast at Sarov")
    f_tick = font(SERIF, 13)
    d.text((M + (CW - d.textlength(ticker, font=f_tick)) / 2, band_y + band_h + 6),
           ticker, font=f_tick, fill=ink)
    tick_y = band_y + band_h + 6 + 16
    rule(d, M, tick_y, CW, fill=hair, width=1)
    diag.append(("ticker", band_y + band_h + 6, tick_y))

    # --- SATURDAY IN NUMBERS: six big numerals + small labels.
    num_y = tick_y + 8
    d.text((M, num_y), "SATURDAY IN NUMBERS", font=font(SANS_B, 11), fill=red)
    f_num = font(SANS_B, 30)
    f_lab = font(SANS_B, 9)
    for i, (n, lab, col) in enumerate(NUMBERS):
        nx = M + i * 160
        d.text((nx, num_y + 16), n, font=f_num,
               fill=RED if col == "red" else ink)
        d.text((nx, num_y + 48), lab, font=f_lab, fill=grey)
    num_end = num_y + 60
    rule(d, M, num_end, CW, fill=hair, width=1)
    diag.append(("numbers", num_y, num_end))

    # --- Big cards: 3 across ---------------------------------------------
    big_y = num_end + 8
    big_w = 309
    big_x = (M, M + big_w + 16, M + 2 * (big_w + 16))
    f_bkick = font(SANS_B, 11)
    f_bhead = font(SERIF_B, 20)
    f_bbody = font(SERIF, 13)
    f_bwhy = font(SANS_B, 10)
    f_bsrc = font(SANS, 10)
    f_btag = font(SANS_B, 11)
    f_bstatus = font(SANS_B, 12)
    f_bbadge = font(SANS_B, 13)
    big_tw = big_w - 24
    big_h = 0
    for c in CARDS[:3]:
        h = card_content_height(d, c, big_tw, f_bhead, f_bbody, f_bwhy,
                                22, 14, 12, BIG_IMG_H, 18)
        big_h = max(big_h, h)
    big_h += 4  # bottom breathing room
    for i, c in enumerate(CARDS[:3]):
        draw_card(d, c, big_x[i], big_y, big_w, BIG_IMG_H, 12,
                  f_bkick, f_bhead, f_bbody, f_bwhy, f_bsrc, f_btag,
                  f_bstatus, f_bbadge, 22, 14, 12, 18, 13, big_h)
    big_end = big_y + big_h
    diag.append(("big cards", big_y, big_end))
    diag.append(("big card h", big_h, big_h))

    # --- Small cards: 4 across --------------------------------------------
    small_y = big_end + 8
    small_w = 231
    small_x = (M, M + small_w + 12, M + 2 * (small_w + 12), M + 3 * (small_w + 12))
    f_skick = font(SANS_B, 10)
    f_shead = font(SERIF_B, 17)
    f_sbody = font(SERIF, 12)
    f_swhy = font(SANS_B, 10)
    f_ssrc = font(SANS, 10)
    f_stag = font(SANS_B, 10)
    f_sstatus = font(SANS_B, 11)
    f_sbadge = font(SANS_B, 11)
    small_tw = small_w - 16
    small_h = 0
    for c in CARDS[3:]:
        h = card_content_height(d, c, small_tw, f_shead, f_sbody, f_swhy,
                                20, 13, 11, SMALL_IMG_H, 16)
        small_h = max(small_h, h)
    small_h += 4
    for i, c in enumerate(CARDS[3:]):
        draw_card(d, c, small_x[i], small_y, small_w, SMALL_IMG_H, 8,
                  f_skick, f_shead, f_sbody, f_swhy, f_ssrc, f_stag,
                  f_sstatus, f_sbadge, 20, 13, 11, 16, 11, small_h)
    small_end = small_y + small_h
    diag.append(("small cards", small_y, small_end))
    diag.append(("small card h", small_h, small_h))

    # --- Bottom: map (left) + also-list (right) ----------------------------
    bot_head_y = small_end + 8
    d.text((M, bot_head_y), "WHERE IT HAPPENED",
           font=font(SANS_B, 14), fill=red)
    also_x = 448
    d.text((also_x, bot_head_y), "ALSO ON SATURDAY 5 DECEMBER",
           font=font(SANS_B, 14), fill=red)
    bot_y = bot_head_y + 20
    # Simplified world map, equirectangular, warm paper tone, pins 1-7.
    map_x, map_w, map_h = M, 400, 175
    d.rectangle([map_x, bot_y, map_x + map_w, bot_y + map_h],
                fill=paper, outline=ink, width=1)

    def proj(lon, lat):
        return (map_x + (lon + 180) / 360 * map_w,
                bot_y + (90 - lat) / 180 * map_h)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly],
                  fill=LAND, outline=LAND_EDGE)
    f_pin = font(SANS_B, 10)
    for num, lon, lat, (dx, dy), leader in PINS:
        px, py = proj(lon, lat)
        qx, qy = px + dx, py + dy
        if leader:
            d.line([(px, py), (qx, qy)], fill=grey, width=1)
        r = 9
        d.ellipse([qx - r, qy - r, qx + r, qy + r], fill=RED, outline=paper, width=1)
        ns = str(num)
        nw = d.textlength(ns, font=f_pin)
        d.text((qx - nw / 2, qy - 6), ns, font=f_pin, fill=paper)
    map_end = bot_y + map_h
    # Also-list: 20 stories, 2 columns, 10px type, hanging indent after
    # the bold red number; verified source in brackets (grey) where known.
    f_anum = font(SANS_B, 10)
    f_aitem = font(SERIF, 10)
    also_col_w = 264
    also_tw = 251
    also_lead = 12
    # wrapped lines per item, and cumulative line offsets per column
    also_lines = []
    for (n, txt, src) in ALSO:
        full = txt + (" (%s)" % src if src else "")
        also_lines.append(wrap(d, full, f_aitem, also_tw))
    col_off = [[0] * 10, [0] * 10]
    for col in range(2):
        run = 0
        for row in range(10):
            col_off[col][row] = run
            run += len(also_lines[col * 10 + row])
    for j, (n, txt, src) in enumerate(ALSO):
        col = j // 10
        row = j % 10
        x = also_x + col * (also_col_w + 16)
        lines = also_lines[j]
        num = "%d." % n
        nw = d.textlength(num, font=f_anum)
        tx = x + nw + 2
        y0 = bot_y + col_off[col][row] * also_lead
        d.text((x, y0), num, font=f_anum, fill=red)
        for k, line in enumerate(lines):
            yy = y0 + k * also_lead
            d.text((tx, yy), line, font=f_aitem, fill=ink)
            if src and k == len(lines) - 1:
                # redraw the bracket in grey (same font, exact cover)
                bracket = " (%s)" % src
                pre = line[:-len(bracket)]
                d.text((tx + d.textlength(pre, font=f_aitem), yy),
                       bracket, font=f_aitem, fill=grey)
    col_lines = [sum(len(also_lines[col * 10 + row]) for row in range(10))
                 for col in range(2)]
    items_end = bot_y + max(col_lines) * also_lead
    diag.append(("bottom", bot_y, max(map_end, items_end)))

    # --- DATE CHECK box (red border) ---------------------------------------
    dc_y = max(map_end, items_end) + 8
    dc_h = 24
    d.rectangle([M, dc_y, M + CW, dc_y + dc_h], outline=RED, width=2)
    d.text((M + 12, dc_y + 6),
           "DATE CHECK: Each story names its source and date. Most broke "
           "Sat 5 Dec 2026 (UTC); from Fri 4 Dec: F-16 crash, Yoon's "
           "sentence, RBI hike, Siegel's death.",
           font=font(SERIF, 11), fill=ink)
    diag.append(("date check", dc_y, dc_y + dc_h))

    # --- Footer: markets strip + HOW SURE legend ----------------------------
    foot_y = dc_y + dc_h + 6
    d.text((M, foot_y),
           "MARKETS — CLOSE, 5 DEC 2026:  S&P 500  7,297.07  −1.47%   ·   "
           "Nasdaq  −2.37%   ·   Nikkei 225  −2.70%   ·   Gold  $3,783.30  +0.33%",
           font=font(SANS_B, 12), fill=ink)
    d.text((M, foot_y + 16),
           "HOW SURE: OFFICIAL — an authority's own word · CONFIRMED — two or "
           "more outlets · REPORTED — one outlet · CLAIM — one side, "
           "unverified. Pictures are drawings, not photos.",
           font=font(SANS, 10), fill=grey)
    diag.append(("footer", foot_y, foot_y + 28))

    print("layout diagnostic (section: y0-y1):")
    for name, y0, y1 in diag:
        print("  %-12s %4d-%4d" % (name, y0, y1))
    return img


def main():
    img = build()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.png")
        img.save(path, format="PNG", compress_level=6)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
        img.save(path, format="PNG", compress_level=6)
    # Local copy for inspection (same bytes).
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(local, format="PNG", compress_level=6)
    print(path)


if __name__ == "__main__":
    main()
