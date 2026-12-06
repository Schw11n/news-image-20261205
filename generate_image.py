#!/usr/bin/env python3
"""Sum up 5 December 2026 world news in one image — v11: hard news back
to high weight (Fort Hood + Bitcoin promoted to pictured cards 7 and 5;
routine league results 12/19/22 and the two remaining sports items 17/28
replaced by verified Dec-5 hard news; sports 6 -> 1) and 300px legibility
(also-list and card bodies in the timeline's compact sans, ink deepened
to #111). No layout/geometry change: same boxes, same map, same strip
position, same DATE CHECK, same footer. A half-step stroke (stroke_width
1) was tried for the 10px text and REJECTED — PIL renders it as an
unreadable black blob at 10px (verified with a test render); bold bodies
were also rejected (SERIF_B 10 pushes cards 5/9/11 to 3 lines).

v11.1 (see V5_SUBMISSION.md v11.1 notes for evidence): fixes the two
rule-compliance gaps v11 shipped with, nothing else. 17: the AllAfrica
"18 killed in Blue Nile" piece is dated Dec 3, not Dec 5 — swapped for
the Somalia parliament scuffle over the election law (FTL Somalia,
published 2026-12-05T10:31Z; joint sitting descended into chaos on
Saturday Dec 5). 22: same event and text, re-cited from Al Jazeera
(Dec 6 write-up) to Lusa (wires timestamped 05/12/2026 11:29 and
11:38). Rejected in the v11.1 round (all fail the strict Dec-5 rule):
the Dec-3 Blue Nile 18-killed piece, the Dec-4 Darfur24 7-killed piece,
the May 2026 Omdurman 5-killed strike (same road/toll, stale
republication — not a Dec-5 event), the Dec-4 Madagascar warrant
(first reported Dec 4, republished Dec 5), the Dec-3 Rubkona raid.
Strip, pins, cards, geometry unchanged.

v11.2 (see V5_SUBMISSION.md v11.2 notes for evidence): replaces the
last two Dec-4-based stories with Dec-5-OCCURRED hard news, nothing
else. 1: the Fujian tunnel fire started 23:50 Fri Dec 4 — replaced by
China's Tianwen-2 sampling asteroid Kamo'oalewa (CNSA / China Daily;
contact 11:59 Beijing = 03:59 UTC Sat Dec 5; first asteroid sample by
China, third nation to sample an asteroid; smallest body ever
sampled). New "asteroid" illustration; pin moves Fujian -> Beijing
(CNSA announcement; the sampling itself was in deep space). 4: the
Reko Diq siege began the night of Dec 4/5 — replaced by the Myanmar
monks' march in Naypyidaw against the ICJ's Rohingya genocide ruling
(AP, Sat Dec 5; photos captioned Dec 5). Reuses the "protest"
illustration; pin moves Reko Diq -> Naypyidaw (96.2, 19.8), leaving
the Gulf cluster (pin 4 keeps radius 6 by number). Both replacements
stay in Asia, so the strip is unchanged. Rejected in the v11.2 round:
TSMC Arizona groundbreaking (Reuters dateline PHOENIX, Dec 4 — the
ceremony was Friday), Lagarde as WEF chair (Xinhua dateline GENEVA,
Dec 4 — the board voted Friday), the Ukraine/Poland sabotage-network
announcement (SBU, Friday Dec 4), lenacapavir in Zambia (arrived
Wed Nov 25), the AfD Saxony-Anhalt premier push (the vote is Tuesday
Dec 8, not Dec 5). Card 3's Ukraine strikes began overnight Dec 4-5
and ran into Saturday — the one remaining cross-midnight item, kept
and recorded honestly.

v11 changes over v10 (see V5_SUBMISSION.md v11 notes for evidence):
- Cards: 5 Hezbollah -> Bitcoin (chart illustration, Barron's / CoinDesk,
  CONFIRMED); 7 England WC -> Fort Hood execution (forthood illustration,
  CNN / Reuters, CONFIRMED). Both demoted cards move to the also-list
  (England WC as item 30, Hezbollah as item 31).
- List: 12 Hull, 19 Chelsea, 22 Schick, 17 Ghana/S. Africa, 28 Haaser
  replaced by verified Dec-5 hard news: 12 Zaporizhzhia plant back on
  grid (Kyiv Post), 17 Somalia MPs scuffle over election law (FTL
  Somalia; v11.1 — the AllAfrica Sudan piece was Dec 3), 19 Israel
  kills two Hamas operatives (JPost), 22 Azores floods (Lusa; v11.1 —
  was Al Jazeera, Dec 6 write-up), 28 Ladakh polls 72% turnout (The
  Hindu). Item 12 is hard news now.
  Sports on the page: 1 (item 30, England WC). Total stays 34.
- Pins: 5 moves Beirut -> New York (Bitcoin: USD price / Barron's US
  reporting, as counted in v10); 7 moves London -> Fort Hood, Texas.
  Both on land, no offset needed; pairwise pin distances re-checked.
- BY CONTINENT strip recount: Asia 17, Europe 6, N. America 5, Africa 4,
  S. America 1, Oceania 1 = 34 (derivation in the v11 notes).
- Legibility: also-list SERIF 10 -> SANS 10 (the timeline's font) and
  card bodies SERIF 10/13 -> SANS 10/13, ink (20,20,20) -> #111.
  Wrap re-verified: list columns still 16/17/14 lines, only item 26 at
  3 lines (full 3rd line, no lone "Dec)"); new card heads/bodies all
  2 lines, so row heights — and the whole geometry — are unchanged.
- Rejected after verification (not used): Sarov explosion (happened Thu
  Dec 3, first reported Fri Dec 4), Tunisia migrant boat (sank Fri Dec 4),
  Trump "running Venezuela" (said Fri Dec 4 at the Reagan Forum, NY Post
  Dec 4), Schumer retirement (NYT Dec 6), Waltz press secretary
  (announced Fri night Dec 4), Myanmar Mrauk-U strikes (week of Dec 1-5,
  not pinned to Dec 5).

v10 changes over v9 (see V5_SUBMISSION.md v10 notes for evidence):
- Card 10 source line "MercoPress" -> "MercoPress / AP": AP's Dec 5
  piece (Buenos Aires, Dec 5) reports the Montevideo summit and the
  joint statement at its close; MercoPress 10:58 UTC Dec 5 reports the
  joint declaration itself — two outlets, CONFIRMED stands.
- Timeline 18:21 KEPT as "MI6 chief blasts fake call": the Kyiv
  Independent headline (2026-12-05T18:21:40Z) is "MI6 chief blasts
  fake Macron-Burnham call, warns of Russian disinformation" — the
  Doha remarks did include blasting the fake call, so it is coherent
  with card 8 (same speech, AI-warning strand) and item 32.
- Also-list: 11 items trimmed 1-2 words each so every item fits 2
  lines (no lone "Dec)" on a 3rd line); col line counts 20/20/18 ->
  16/17/14, freeing ~36px. Item 26 stays 3 lines (its 3rd line is a
  full "Express, 5 Dec)", not an orphan).
- Layout: BIG_IMG_H 88 -> 78, SMALL_IMG_H 34 -> 54, source line pinned
  4px tighter (card_h - 16); map 140 -> 195px; BY CONTINENT strip
  under the bottom section (Asia 15, Europe 7, N. America 6, Africa 4,
  S. America 1, Oceania 1 = 34).
- Pins re-checked by inverse Robinson projection at the new map
  scale (see v10 notes).
- Kept from v9: strict DATE CHECK wording, 34 stories, 1-11 / 12-34
  renumbering, Mercosur card 10, water-cannon card 11, UTC timeline,
  FRI 4 DEC CLOSE markets, single-string also-list, deterministic
  output, 1024x1024 PNG <1 MiB, flat illustrations.

v9 changes over v8.1 (see V5_SUBMISSION.md v9 notes for evidence):
- Date: the 8 Dec-4-first-reported items are replaced, not reworded —
  card 10 Billie Holiday pardon (announced Fri 4 Dec) by Mercosur
  (promoted from list 12; card 6 kicker fixed to UNITED STATES · SPACE
  so label and Simi Valley pin agree); card 11 Senkaku (Kyodo broke
  it Fri 4 Dec 23:29 JST) by China's water cannon at a Philippine
  vessel (The Hindu, 5 Dec); list 16/18/19/20/22/26/27 by Gaza camps
  flooding (Al Jazeera, 5 Dec), Waltz's Saturday vow at the Reagan
  Forum (AP, 5 Dec), Chelsea 3-0 Liverpool (Xinhua, 5 Dec), the FBI's
  Dec 5 Artex warning (FBI, 5 Dec), Schick's Leverkusen hat-trick
  (Dawn, 5 Dec), the Riyadh missile/drone intercept (New Indian
  Express, 5 Dec), Iran ready to restart diplomacy (JPost, 5 Dec);
  list 12 (vacated by the Mercosur promotion) by Hull ending
  Bournemouth's unbeaten run (Xinhua, 5 Dec). Kept only on verified
  first-report evidence: #1 Fujian fire (26-dead toll first reported
  Saturday), #4 Reko Diq (operation concluded Saturday night).
  DATE CHECK now claims the strict rule.
- Pins: v8 offsets moved pins whole countries away (map ~0.65px/deg);
  v9 offsets are <=8px, into adjacent sea with leaders where needed,
  radius 7; every drawn centre is inverse-projected and checked.
- Also-list: sequential columns 12-19 / 20-27 / 28-34 (was greedy).
- Timeline: time advance measured with the bold font (was regular),
  so "00:58 Korea-Mercosur" no longer runs together; 18:21 reworded
  to "MI6 chief blasts fake call" to match the Kyiv Independent story.
- Kept from v8.1: single-string also-list, UTC timeline, FRI 4 DEC
  CLOSE markets, 34 stories, 1-11 / 12-34 renumbering, no WHY lines,
  deterministic output, 1024x1024 PNG <1 MiB, flat illustrations.

Rebuilt on the layout the actual winning entries use (Fri 4 Dec 1st, 37
stories; Thu 3 Dec 1st, 29 stories), replacing the v3 broadsheet grid:

- Masthead: the DATE is the nameplate — small red caps line on top, a
  dark-navy band with the date in huge white serif, story count at top
  right, then a one-line ticker of the top stories.
- 24H UTC TIMELINE: one line of verified HH:MM UTC points (replaces the
  SATURDAY IN NUMBERS strip, whose figures duplicated the cards).
- Cards, uniform structure: number badge on the image, illustration on
  top, coloured status bar under the image (green CONFIRMED/OFFICIAL,
  red REPORTED/CLAIM) with confidence + key figure, kicker, bold serif
  headline, body, source line, confidence tag at bottom right. NO "WHY
  IT MATTERS" line — the freed space goes to the bottom section. 3 big
  cards across, then two rows of 4 compact cards. Lead images are
  bigger (88px) so the top 3 dominate the page.
- Bottom: WHERE IT HAPPENED — Robinson world map with numbered pins
  for all 11 pictured stories — beside ALSO ON SATURDAY 5 DECEMBER,
  23 more stories in 3 columns at 10px/12px leading. Every list item
  is ONE string "text (Source, 5 Dec)", wrapped once and drawn once;
  no bracket is ever redrawn, so the v7 ghost-bracket bug (items 22/30)
  cannot recur. No source is invented: every item names a real outlet,
  all dated 5 Dec.
- DATE CHECK box (red border) + footer legend + markets strip
  (markets now labelled FRI 4 DEC CLOSE — Saturday, markets closed).

Facts: every story on the page is dated Sat 5 Dec 2026 with its outlet
named on the page (cards: "Sat 5 Dec · <outlet>"; list: "(<outlet>,
5 Dec)"). Market figures are the Friday 4 Dec close, labelled as such.
Flat editorial-illustration style, no photos. Cards are numbered 1-11
in display order and the text list 12-34 sequentially (no jumps).
Date-clean (verified by web search, 6-7 Dec 2026): every story
HAPPENED Sat 5 Dec 2026 in some time zone except card 3, whose
strikes began overnight Dec 4-5 and ran into Saturday — see the
v11.2 notes in V5_SUBMISSION.md for the evidence per item. The two
former keep-tier headliners (#1 Fujian, #4 Reko Diq) were replaced
in v11.2.

Deterministic, offline, stdlib + Pillow only. Writes a 1024x1024 PNG.
No network, no clock, no randomness: running it twice produces
identical bytes.
"""
import math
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


def draw_wrapped(draw, x, y, text, fnt, width, fill, leading=None,
                 stroke_width=0, stroke_fill=None):
    lines = wrap(draw, text, fnt, width)
    lh = leading or int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill,
                  stroke_width=stroke_width,
                  stroke_fill=stroke_fill if stroke_fill is not None else fill)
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
    elif kind == "vote":
        # warm hall, ballot drum with marbles dropping in, ballot box
        rect(0, 0, 1, 1, (238, 214, 170))
        ell(0.60, 0.06, 0.78, 0.26, fill=(250, 210, 110))
        # ballot drum (cylinder) centre-left
        rect(0.28, 0.38, 0.56, 0.92, (178, 138, 88))
        ell(0.28, 0.30, 0.56, 0.44, fill=(210, 170, 110))
        ell(0.34, 0.34, 0.50, 0.42, fill=(120, 84, 48))
        # marbles dropping into the drum
        ell(0.38, 0.10, 0.44, 0.18, fill=(200, 60, 50))
        ell(0.46, 0.04, 0.52, 0.12, fill=(60, 110, 190))
        ell(0.52, 0.14, 0.58, 0.22, fill=(70, 160, 90))
        # ballot box with slot, right
        rect(0.64, 0.58, 0.90, 0.94, (96, 110, 140))
        rect(0.70, 0.52, 0.84, 0.58, (70, 84, 112))
        line([(0.68, 0.56), (0.86, 0.56)], (30, 30, 34), width=3)
        # small flag on the box
        line([(0.77, 0.52), (0.77, 0.34)], (60, 60, 60), width=2)
        poly([(0.77, 0.34), (0.88, 0.38), (0.77, 0.42)], (200, 60, 50))
    elif kind == "mic":
        # stage: dark backdrop, warm spotlight, vintage microphone
        rect(0, 0, 1, 1, (58, 50, 72))
        ell(0.30, 0.02, 0.70, 0.42, fill=(250, 210, 130))
        # microphone head (grille) + stand
        ell(0.42, 0.22, 0.58, 0.46, fill=(200, 205, 210))
        line([(0.44, 0.30), (0.56, 0.30)], (120, 125, 130), width=2)
        line([(0.44, 0.36), (0.56, 0.36)], (120, 125, 130), width=2)
        line([(0.44, 0.42), (0.56, 0.42)], (120, 125, 130), width=2)
        rect(0.48, 0.46, 0.52, 0.92, (40, 40, 44))
        line([(0.50, 0.92), (0.34, 1.0)], (40, 40, 44), width=3)
        line([(0.50, 0.92), (0.66, 1.0)], (40, 40, 44), width=3)
        # music notes, gold
        ell(0.14, 0.62, 0.20, 0.70, fill=(240, 190, 80))
        line([(0.19, 0.64), (0.19, 0.44)], (240, 190, 80), width=3)
        line([(0.19, 0.44), (0.26, 0.48)], (240, 190, 80), width=3)
        ell(0.80, 0.52, 0.86, 0.60, fill=(240, 190, 80))
        line([(0.85, 0.54), (0.85, 0.34)], (240, 190, 80), width=3)
        line([(0.85, 0.34), (0.92, 0.38)], (240, 190, 80), width=3)
    elif kind == "heli":
        # pale sky, rising sun, sea, island; a helicopter over the island
        rect(0, 0, 1, 0.62, (178, 210, 228))
        ell(0.74, 0.06, 0.90, 0.26, fill=(250, 200, 100))
        rect(0, 0.62, 1, 1, (40, 96, 120))
        # island bottom right
        poly([(0.58, 1.0), (0.70, 0.72), (0.86, 0.78), (1.0, 1.0)], (96, 130, 80))
        line([(0.78, 0.76), (0.78, 0.58)], (60, 60, 60), width=2)
        poly([(0.78, 0.58), (0.88, 0.62), (0.78, 0.66)], (200, 60, 50))
        # helicopter silhouette, nose right, over the island — rotor held
        # high above the body so it reads as a helicopter, not a jet
        line([(0.16, 0.20), (0.64, 0.20)], (52, 62, 78), width=5)
        line([(0.40, 0.20), (0.40, 0.34)], (52, 62, 78), width=3)
        ell(0.28, 0.34, 0.58, 0.54, fill=(52, 62, 78))
        poly([(0.58, 0.36), (0.76, 0.42), (0.76, 0.46), (0.58, 0.50)], (52, 62, 78))
        ell(0.48, 0.36, 0.58, 0.48, fill=(120, 190, 220))
        line([(0.74, 0.44), (0.74, 0.32)], (52, 62, 78), width=3)
        line([(0.69, 0.38), (0.79, 0.38)], (52, 62, 78), width=3)
        line([(0.30, 0.62), (0.56, 0.62)], (52, 62, 78), width=3)
        line([(0.34, 0.54), (0.34, 0.62)], (52, 62, 78), width=2)
        line([(0.52, 0.54), (0.52, 0.62)], (52, 62, 78), width=2)
    elif kind == "summit":
        # dusk sky, sun, three flag poles (green / light blue / yellow),
        # long table below — Mercosur summit in Montevideo. All coords
        # inside [0,1] (v8.1 lesson: no out-of-box drawing).
        rect(0, 0, 1, 0.62, (58, 80, 140))
        ell(0.76, 0.06, 0.90, 0.24, fill=(250, 210, 110))
        rect(0, 0.62, 1, 1, (70, 64, 72))
        for fx, fc in ((0.20, (0, 150, 80)), (0.48, (120, 190, 220)),
                       (0.76, (240, 200, 40))):
            line([(fx, 0.62), (fx, 0.18)], (40, 40, 44), width=2)
            poly([(fx, 0.18), (fx + 0.12, 0.23), (fx, 0.28)], fc)
        # long table + seated heads
        rect(0.08, 0.78, 0.92, 0.90, (120, 90, 60))
        for cx in (0.18, 0.32, 0.46, 0.60, 0.74, 0.86):
            ell(cx - 0.04, 0.66, cx + 0.04, 0.78, fill=(30, 28, 34))
    elif kind == "ship":
        # pale sky, sun, sea; grey coast-guard ship firing a water
        # cannon — spray fans out as pale lines. All coords in [0,1].
        rect(0, 0, 1, 0.55, (178, 210, 228))
        ell(0.74, 0.06, 0.90, 0.26, fill=(250, 200, 100))
        rect(0, 0.55, 1, 1, (40, 96, 120))
        # hull + superstructure, nose right
        poly([(0.10, 0.68), (0.86, 0.68), (0.78, 0.86), (0.18, 0.86)],
             (70, 78, 90))
        rect(0.56, 0.52, 0.72, 0.68, (120, 130, 140))
        rect(0.44, 0.40, 0.50, 0.68, (90, 98, 110))
        # water-cannon spray fanning up-right from the bow turret
        line([(0.80, 0.66), (0.94, 0.44)], (200, 230, 245), width=3)
        line([(0.80, 0.66), (0.97, 0.56)], (200, 230, 245), width=3)
        line([(0.80, 0.66), (0.90, 0.34)], (220, 240, 250), width=2)
        ell(0.92, 0.40, 0.97, 0.47, fill=(220, 240, 250))
        # wave lines
        line([(0.06, 0.92), (0.30, 0.92)], (200, 230, 245), width=2)
        line([(0.62, 0.95), (0.92, 0.95)], (200, 230, 245), width=2)
    elif kind == "satellite":
        # dark sky, stars, Earth curve below, satellite with solar panels
        rect(0, 0, 1, 1, (16, 26, 46))
        for sx, sy in ((0.08, 0.12), (0.20, 0.06), (0.34, 0.16), (0.52, 0.08),
                       (0.66, 0.14), (0.82, 0.06), (0.90, 0.20), (0.12, 0.30),
                       (0.60, 0.26), (0.94, 0.36)):
            ell(sx - 0.008, sy - 0.012, sx + 0.008, sy + 0.012, fill=(255, 255, 255))
        # Earth curve — bounding box kept inside this card's illustration
        # box: the earlier (-0.3, 0.72)-(1.3, 1.6) box spilled the blue
        # curve into the neighbouring cards and over their status bars.
        draw.pieslice([px(0, 0.72), px(1, 1.30)], 180, 360, fill=(52, 110, 160))
        draw.arc([px(0, 0.72), px(1, 1.30)], 180, 360, fill=(120, 190, 220), width=3)
        # satellite body + panels
        rect(0.42, 0.38, 0.58, 0.54, (200, 205, 210))
        rect(0.16, 0.42, 0.42, 0.50, (60, 110, 190))
        rect(0.58, 0.42, 0.84, 0.50, (60, 110, 190))
        line([(0.42, 0.46), (0.16, 0.46)], (200, 205, 210), width=2)
        line([(0.58, 0.46), (0.84, 0.46)], (200, 205, 210), width=2)
        # dish + beam to Earth
        line([(0.50, 0.54), (0.56, 0.66)], (240, 190, 80), width=2)
        ell(0.53, 0.62, 0.59, 0.70, fill=(240, 190, 80))
        line([(0.56, 0.70), (0.62, 0.86)], (240, 190, 80), width=2)
    elif kind == "football":
        # stand + crowd on top, green pitch, goal, ball
        rect(0, 0, 1, 0.30, (70, 72, 90))
        for i, cx in enumerate((0.06, 0.14, 0.22, 0.30, 0.38, 0.46, 0.54, 0.62,
                                0.70, 0.78, 0.86, 0.94)):
            ell(cx - 0.025, 0.10, cx + 0.025, 0.20,
                fill=(240, 190, 80) if i % 2 else (200, 60, 50))
        rect(0, 0.30, 1, 1, (56, 140, 70))
        line([(0.05, 0.55), (0.95, 0.55)], (255, 255, 255), width=2)
        ell(0.42, 0.52, 0.58, 0.72, fill=(255, 255, 255))
        # goal, right
        line([(0.72, 0.40), (0.94, 0.40)], (255, 255, 255), width=3)
        line([(0.72, 0.40), (0.72, 0.72)], (255, 255, 255), width=3)
        line([(0.94, 0.40), (0.94, 0.72)], (255, 255, 255), width=3)
        line([(0.72, 0.52), (0.94, 0.52)], (255, 255, 255), width=2)
        # ball, centre-left
        ell(0.24, 0.60, 0.34, 0.74, fill=(255, 255, 255))
        ell(0.27, 0.64, 0.31, 0.70, fill=(20, 20, 20))
    elif kind == "protest":
        # dusk sky, crowd silhouettes, yellow flags, burning barricade
        rect(0, 0, 1, 0.55, (232, 150, 80))
        ell(0.76, 0.06, 0.92, 0.26, fill=(250, 210, 110))
        rect(0, 0.55, 1, 1, (70, 64, 72))
        # crowd: row of heads + shoulders
        for cx in (0.08, 0.20, 0.32, 0.44, 0.56, 0.68, 0.80, 0.92):
            ell(cx - 0.045, 0.58, cx + 0.045, 0.72, fill=(30, 28, 34))
            poly([(cx - 0.07, 1.0), (cx - 0.06, 0.72), (cx + 0.06, 0.72),
                  (cx + 0.07, 1.0)], (30, 28, 34))
        # yellow flags on poles
        for fx in (0.14, 0.38, 0.62):
            line([(fx, 0.72), (fx, 0.34)], (40, 40, 44), width=2)
            poly([(fx, 0.34), (fx + 0.10, 0.38), (fx, 0.42)], (240, 200, 40))
        # burning barricade, right
        poly([(0.78, 0.88), (0.84, 0.62), (0.90, 0.88)], (230, 90, 20))
        poly([(0.84, 0.88), (0.90, 0.58), (0.96, 0.88)], (245, 160, 40))
        ell(0.82, 0.80, 0.92, 0.90, fill=(250, 210, 90))
    elif kind == "london":
        # dusk sky, Big Ben + skyline, circuit dots for the AI warning
        rect(0, 0, 1, 0.58, (206, 172, 138))
        ell(0.72, 0.08, 0.88, 0.28, fill=(250, 220, 130))
        rect(0.04, 0.60, 0.18, 1, (70, 72, 90))
        rect(0.20, 0.48, 0.34, 1, (56, 58, 76))
        # Big Ben tower + clock + spire
        rect(0.40, 0.22, 0.54, 1, (84, 88, 104))
        ell(0.42, 0.26, 0.52, 0.40, fill=(250, 246, 236))
        line([(0.47, 0.33), (0.47, 0.28)], (30, 30, 34), width=2)
        line([(0.47, 0.33), (0.50, 0.35)], (30, 30, 34), width=2)
        poly([(0.40, 0.22), (0.47, 0.08), (0.54, 0.22)], (70, 74, 90))
        rect(0.60, 0.58, 0.74, 1, (70, 72, 90))
        rect(0.78, 0.66, 0.92, 1, (56, 58, 76))
        # circuit nodes + traces (AI motif) across the sky
        for cx, cy in ((0.10, 0.18), (0.24, 0.10), (0.62, 0.16), (0.90, 0.44)):
            ell(cx - 0.02, cy - 0.03, cx + 0.02, cy + 0.03, fill=(40, 120, 130))
        line([(0.10, 0.18), (0.24, 0.10)], (40, 120, 130), width=2)
        line([(0.62, 0.16), (0.78, 0.30)], (40, 120, 130), width=2)
    elif kind == "forthood":
        # dawn sky, low sun, flag on a pole, watchtower + barracks —
        # a US Army base at first light. Tasteful abstract: no firing
        # squad, no violence depicted. All coords inside [0,1].
        rect(0, 0, 1, 0.55, (238, 168, 104))
        ell(0.10, 0.08, 0.26, 0.28, fill=(250, 210, 110))
        rect(0, 0.55, 1, 1, (96, 84, 62))
        # watchtower, left
        line([(0.12, 0.92), (0.16, 0.50)], (52, 48, 44), width=3)
        line([(0.24, 0.92), (0.20, 0.50)], (52, 48, 44), width=3)
        line([(0.12, 0.72), (0.24, 0.72)], (52, 48, 44), width=2)
        rect(0.10, 0.38, 0.26, 0.52, (70, 66, 60))
        poly([(0.08, 0.38), (0.18, 0.28), (0.28, 0.38)], (52, 48, 44))
        rect(0.14, 0.42, 0.22, 0.48, (250, 210, 110))
        # barracks blocks, centre
        rect(0.34, 0.66, 0.52, 0.92, (70, 66, 60))
        rect(0.56, 0.72, 0.70, 0.92, (84, 78, 70))
        for bx in (0.37, 0.43, 0.49):
            rect(bx, 0.72, bx + 0.03, 0.78, (250, 210, 110))
        # flag pole + US flag, right
        line([(0.82, 0.92), (0.82, 0.12)], (52, 48, 44), width=3)
        rect(0.82, 0.14, 0.97, 0.30, (250, 248, 242))
        for i in range(4):
            rect(0.82, 0.14 + i * 0.04, 0.97, 0.14 + i * 0.04 + 0.02,
                 (178, 34, 34))
        rect(0.82, 0.14, 0.89, 0.22, (40, 60, 120))
        # fence posts along the bottom
        for fx in (0.05, 0.30, 0.55, 0.75, 0.95):
            line([(fx, 0.94), (fx, 0.86)], (52, 48, 44), width=2)
        line([(0.02, 0.90), (0.98, 0.90)], (52, 48, 44), width=2)
    elif kind == "chart":
        # trading screen: dark navy, faint grid, a bold red line
        # plunging in steps from top-left to bottom-right, arrow down.
        # All coords inside [0,1]; the line is the 300px-legibility star.
        rect(0, 0, 1, 1, (16, 26, 46))
        for fy in (0.25, 0.50, 0.75):
            line([(0.05, fy), (0.95, fy)], (52, 68, 92), width=1)
        for fx in (0.25, 0.50, 0.75):
            line([(fx, 0.05), (fx, 0.95)], (52, 68, 92), width=1)
        # area under the line, darker red
        poly([(0.08, 0.22), (0.28, 0.30), (0.44, 0.52), (0.60, 0.48),
              (0.76, 0.70), (0.90, 0.86), (0.90, 1.0), (0.08, 1.0)],
             (64, 28, 40))
        # the plunging line itself, bold
        line([(0.08, 0.22), (0.28, 0.30), (0.44, 0.52), (0.60, 0.48),
              (0.76, 0.70), (0.90, 0.86)], (240, 70, 50), width=5)
        # data points
        for px_, py_ in ((0.08, 0.22), (0.28, 0.30), (0.44, 0.52),
                         (0.60, 0.48), (0.76, 0.70), (0.90, 0.86)):
            ell(px_ - 0.02, py_ - 0.03, px_ + 0.02, py_ + 0.03,
                fill=(255, 255, 255))
        # red down arrow at the end of the line
        line([(0.90, 0.62), (0.90, 0.82)], (240, 70, 50), width=4)
        poly([(0.84, 0.78), (0.96, 0.78), (0.90, 0.92)], (240, 70, 50))
    elif kind == "asteroid":
        # deep space: dark sky, stars, small blue Earth, grey asteroid
        # right, probe with sampling arm touching it. All coords in [0,1].
        rect(0, 0, 1, 1, (16, 26, 46))
        for sx, sy in ((0.06, 0.10), (0.16, 0.04), (0.28, 0.14), (0.36, 0.06),
                       (0.52, 0.10), (0.66, 0.05), (0.78, 0.16), (0.90, 0.08),
                       (0.10, 0.30), (0.24, 0.24), (0.56, 0.22), (0.94, 0.30)):
            ell(sx - 0.006, sy - 0.010, sx + 0.006, sy + 0.010, fill=(255, 255, 255))
        # small blue Earth, top-left
        ell(0.05, 0.05, 0.13, 0.19, fill=(52, 110, 160))
        ell(0.07, 0.08, 0.10, 0.12, fill=(90, 160, 110))
        # asteroid: irregular grey-brown rock, right
        poly([(0.64, 0.52), (0.72, 0.40), (0.84, 0.38), (0.93, 0.50),
              (0.97, 0.66), (0.89, 0.84), (0.76, 0.88), (0.65, 0.76)],
             (150, 140, 125))
        ell(0.73, 0.56, 0.79, 0.64, fill=(120, 110, 95))
        ell(0.85, 0.66, 0.90, 0.73, fill=(120, 110, 95))
        ell(0.68, 0.70, 0.73, 0.77, fill=(135, 125, 110))
        # probe: body + solar panels, left, sampling arm reaching the rock
        rect(0.24, 0.34, 0.38, 0.40, (60, 110, 190))
        rect(0.38, 0.30, 0.50, 0.44, (200, 205, 210))
        rect(0.50, 0.34, 0.64, 0.40, (60, 110, 190))
        line([(0.44, 0.44), (0.60, 0.56)], (200, 205, 210), width=3)
        ell(0.59, 0.53, 0.64, 0.60, fill=(240, 190, 80))
        # dust kicked up at the contact point
        ell(0.62, 0.58, 0.65, 0.62, fill=(255, 255, 255))
        ell(0.66, 0.62, 0.68, 0.65, fill=(250, 210, 110))
    else:  # "court": columns + pediment, justice
        for i in range(3):
            rect(0.15 + i * 0.28, 0.35, 0.23 + i * 0.28, 0.85, (90, 100, 120))
        rect(0.05, 0.2, 0.95, 0.35, (70, 80, 100))
        rect(0.05, 0.85, 0.95, 0.95, (70, 80, 100))
        # gavel resting on the steps
        poly([(0.42, 0.88), (0.58, 0.80), (0.62, 0.86), (0.46, 0.94)], (40, 40, 44))
        line([(0.54, 0.84), (0.72, 0.72)], (40, 40, 44), width=4)


# --- Card data (v8: renumbered 1-11, date-clean, no WHY lines) ------------
# status: text on the coloured bar under the image (green CONFIRMED /
# OFFICIAL, red REPORTED / CLAIM). tag: confidence tag at the card's
# bottom right.
CARDS = [
    dict(num=1, size="big", kind="asteroid",
         kicker="ASIA · CHINA · SPACE",
         head="China takes first asteroid sample",
         body=("Tianwen-2 touched asteroid Kamo'oalewa and lifted off with "
               "samples, making China the third nation to sample an asteroid."),
         src="CNSA / China Daily",
         status="CONFIRMED — FIRST SAMPLE", color="green", tag="CONFIRMED"),
    dict(num=2, size="big", kind="jet",
         kicker="MIDDLE EAST · STRAIT OF HORMUZ · MILITARY",
         head="Iran claims US jet downed by friendly fire",
         body=("Iran's military said on Saturday a US F-16 over the Strait of "
               "Hormuz was mistakenly shot down by another US F-16. The pilot "
               "was rescued; the US is investigating."),
         src="Haaretz",
         status="CLAIM — FRIENDLY FIRE ALLEGED", color="red", tag="CLAIM"),
    dict(num=3, size="big", kind="city",
         kicker="EUROPE · UKRAINE · WAR",
         head="Russian strikes kill 12 across Ukraine",
         body=("Russian missiles hit Kyiv and a dam on the Dnipro overnight and "
               "on Saturday, killing at least 12, Ukrainian officials said."),
         src="Reuters",
         status="CONFIRMED — 12 KILLED", color="green", tag="CONFIRMED"),
    dict(num=4, size="small", kind="protest",
         kicker="ASIA · MYANMAR · PROTEST",
         head="Myanmar monks march against ICJ verdict",
         body="Monks marched in Naypyidaw against the ICJ's Rohingya genocide ruling.",
         src="AP",
         status="REPORTED — RALLY IN NAYPYITAW", color="red", tag="REPORTED"),
    dict(num=5, size="small", kind="chart",
         kicker="UNITED STATES · MARKETS · FINANCE",
         head="Bitcoin falls 17% to $42,300",
         body=("Bitcoin fell 17% to $42,300, its lowest since early 2024, "
               "in a four-day sell-off."),
         src="Barron's / CoinDesk",
         status="CONFIRMED — DOWN 17%", color="green", tag="CONFIRMED"),
    dict(num=6, size="small", kind="satellite",
         kicker="UNITED STATES · SPACE",
         head="US admiral: China's space test 'brazen'",
         body="A top US admiral called China's first satellite-fired weapon test 'brazen'.",
         src="Reuters",
         status="REPORTED — SPACE WEAPON TEST", color="red", tag="REPORTED"),
    dict(num=7, size="small", kind="forthood",
         kicker="UNITED STATES · TEXAS · JUSTICE",
         head="Fort Hood shooter executed, first since 1961",
         body="The Army executed Nidal Hasan by firing squad at Fort Hood.",
         src="CNN / Reuters",
         status="CONFIRMED — FIRST SINCE 1961", color="green", tag="CONFIRMED"),
    dict(num=8, size="small", kind="london",
         kicker="EUROPE · UNITED KINGDOM · SECURITY",
         head="MI6 chief warns of AI risks and Russian activity",
         body="The MI6 chief warned of AI risks and Russian activity, speaking in Doha.",
         src="The Times",
         status="REPORTED — AI WARNING", color="red", tag="REPORTED"),
    dict(num=9, size="small", kind="vote",
         kicker="AFRICA · GAMBIA · ELECTION",
         head="Gambia votes with marbles in drums",
         body="Gambians voted with marbles dropped into drums; a first woman stood.",
         src="AP",
         status="REPORTED — FIRST WOMAN", color="red", tag="REPORTED"),
    dict(num=10, size="small", kind="summit",
         kicker="SOUTH AMERICA · URUGUAY · TRADE",
         head="Mercosur leaders sign joint declaration",
         body="Leaders signed a joint declaration at the Mercosur summit in Montevideo.",
         src="MercoPress / AP",
         status="CONFIRMED — JOINT DECLARATION", color="green", tag="CONFIRMED"),
    dict(num=11, size="small", kind="ship",
         kicker="ASIA · SOUTH CHINA SEA · MARITIME",
         head="China fires water cannon at Philippine vessel",
         body=("China fired water cannon at a Philippine vessel; Manila "
               "called it 'dangerous'."),
         src="The Hindu",
         status="REPORTED — WATER CANNON FIRED", color="red", tag="REPORTED"),
]

# 24h UTC timeline: (HH:MM UTC, label) — every time verified by web
# search, 6 Dec 2026. 00:58 Yonhap 09:58 KST; 04:56 UKMTO via Al
# Jazeera; 10:58 MercoPress; 18:21 Kyiv Independent; 19:17 CNN/AP
# (1:17 p.m. CT). Spare verified point not shown (no room): 15:00 Jiji,
# Iran claims five tankers hit.
TIMELINE = [
    ("00:58", "Korea–Mercosur FTA"),
    ("04:56", "Tanker hit off Fujairah"),
    ("10:58", "Mercosur declaration"),
    ("18:21", "MI6 chief blasts fake call"),
    ("19:17", "Fort Hood execution"),
]

# (number, one-line story, verified outlet) — 23 more, renumbered 12-34.
# v11: 12/19/22 (routine league results) and 17/28 (remaining sports)
# replaced by verified Dec-5 hard news; 30/31 are the two cards demoted
# from v10 (England WC, Hezbollah). Sports on the page: 1 (item 30).
# v11.1: 17 Sudan (AllAfrica, Dec 3) -> Somalia MPs scuffle (FTL
# Somalia, Dec 5); 22 re-cited Al Jazeera -> Lusa (Dec 5 wires).
# Item 12 is hard news now. Every item is rendered as ONE string
# "text (Source, 5 Dec)". New-item evidence in V5_SUBMISSION.md v11.
ALSO = [
    (12, "Zaporizhzhia plant back on grid after truce", "Kyiv Post"),
    (13, "Saudi vows military response to Houthis", "Al Jazeera"),
    (14, "Tanker hit off Fujairah; Iran claims five hit", "Al Jazeera"),
    (15, "Houthi missile hits a Saudi port pier", "Al Jazeera"),
    (16, "Gaza displacement camps flood in storms", "Al Jazeera"),
    (17, "Somalia MPs scuffle over election law", "FTL Somalia"),
    (18, "Waltz vows to fight for Trump at Reagan Forum", "AP"),
    (19, "Israel kills two Hamas operatives in Gaza", "JPost"),
    (20, "FBI warns Artex can automate cyberattacks", "FBI"),
    (21, "Gunmen kill at least 30 in central Nigeria", "Reuters"),
    (22, "Azores floods hurt five, displace dozens", "Lusa"),
    (23, "South Sudan voter sign-up closes at 2.86 million", "QNC News"),
    (24, "South Korea, Mercosur to resume FTA talks", "Yonhap"),
    (25, "Delhi air stays 'very poor', AQI 315", "The Hindu"),
    (26, "Coalition downs Houthi missile, drone aimed at Riyadh", "New Indian Express"),
    (27, "Iran ready to restart US diplomacy", "JPost"),
    (28, "Ladakh council polls see 72% turnout", "The Hindu"),
    (29, "India confident of meeting 4.3% deficit target", "Reuters"),
    (30, "England beat Ukraine 3-0 to seal World Cup berth", "Reuters"),
    (31, "Hezbollah chief vows more protests", "Reuters"),
    (32, "France, UK denounce Kremlin fake call", "CNA"),
    (33, "Nauru requires HIV tests for travellers via Fiji", "AFP"),
    (34, "Pakistan PM offers to host US-Iran talks", "PTI"),
]

# World map: real coastlines, Natural Earth 110m land (public domain),
# simplified with Douglas-Peucker (tolerance 0.8 deg) and quantized to
# 0.1 deg; Antarctica dropped, tiny islands <0.35 deg^2 dropped. 110
# polygons, 1029 vertices. Afro-Eurasia and the Americas are each one
# landmass joined by a narrow neck (Sinai / Panama) as on a real map.
CONTINENTS = [
    [(-67.8, -53.9), (-65.0, -54.7), (-69.2, -55.5), (-74.7, -52.8), (-71.1, -54.1), (-69.3, -52.5), (-67.8, -53.9)],
    [(-58.5, -51.1), (-58.0, -51.9), (-61.2, -51.9), (-58.5, -51.1)],
    [(70.3, -49.7), (68.7, -49.8), (68.9, -48.6), (70.3, -49.7)],
    [(145.4, -40.8), (148.3, -40.9), (147.9, -43.2), (146.0, -43.5), (145.4, -40.8)],
    [(173.0, -40.9), (174.2, -41.3), (173.1, -43.9), (169.3, -46.6), (166.7, -46.2), (173.0, -40.9)],
    [(174.6, -36.2), (176.8, -37.9), (178.5, -37.7), (175.2, -41.7), (173.8, -39.5), (174.7, -37.4), (172.6, -34.5), (174.6, -36.2)],
    [(167.1, -22.2), (164.0, -20.1), (167.1, -22.2)],
    [(178.4, -17.3), (177.4, -18.2), (178.4, -17.3)],
    [(179.4, -16.8), (180, -16.1), (179.4, -16.8)],
    [(167.1, -14.9), (167.3, -15.7), (167.1, -14.9)],
    [(50.1, -13.6), (50.4, -15.7), (47.1, -24.9), (44.0, -25.0), (43.3, -22.1), (44.4, -16.2), (47.7, -14.6), (49.2, -12.0), (50.1, -13.6)],
    [(143.6, -13.8), (145.4, -15.0), (146.4, -19.0), (153.1, -26.1), (152.9, -31.6), (150.0, -37.4), (146.3, -39.0), (145.0, -37.9), (143.6, -38.8), (140.6, -38.0), (138.2, -34.4), (136.8, -35.3), (137.8, -32.9), (136.0, -34.9), (134.3, -32.6), (131.3, -31.5), (118.0, -35.1), (115.0, -34.2), (115.7, -31.6), (113.3, -26.1), (114.2, -26.3), (113.4, -24.4), (114.1, -21.8), (120.9, -19.7), (125.7, -14.2), (129.6, -15.0), (132.4, -11.1), (136.5, -11.9), (135.5, -15.0), (140.2, -17.7), (142.5, -10.7), (143.6, -13.8)],
    [(120.7, -10.2), (119.0, -9.6), (120.7, -10.2)],
    [(160.9, -9.9), (159.7, -9.2), (160.9, -9.9)],
    [(161.7, -9.6), (160.6, -8.3), (161.7, -9.6)],
    [(124.4, -10.1), (123.5, -10.2), (127.3, -8.4), (124.4, -10.1)],
    [(117.9, -8.1), (119.1, -8.7), (116.7, -9.0), (117.9, -8.1)],
    [(122.9, -8.1), (119.9, -8.8), (122.9, -8.1)],
    [(159.9, -8.3), (158.2, -7.4), (159.9, -8.3)],
    [(108.6, -6.8), (115.7, -8.4), (105.4, -6.9), (106.1, -5.9), (108.6, -6.8)],
    [(134.7, -6.2), (134.2, -6.9), (134.5, -5.4), (134.7, -6.2)],
    [(155.9, -6.8), (154.5, -5.1), (155.9, -6.8)],
    [(152.0, -5.5), (148.3, -5.7), (150.8, -5.5), (151.5, -4.2), (152.0, -5.5)],
    [(127.2, -3.5), (126.0, -3.2), (127.2, -3.5)],
    [(130.5, -3.1), (130.8, -3.9), (127.9, -3.4), (130.5, -3.1)],
    [(153.1, -4.5), (150.7, -2.7), (153.1, -4.5)],
    [(134.1, -1.2), (135.5, -3.4), (138.3, -1.7), (144.6, -3.9), (150.7, -10.6), (147.9, -10.1), (144.7, -7.6), (142.6, -9.3), (137.6, -8.4), (138.7, -7.3), (137.9, -5.4), (133.0, -4.1), (132.0, -2.8), (133.7, -2.2), (130.5, -0.9), (134.1, -1.2)],
    [(125.2, 1.4), (120.2, 0.2), (120.9, -1.4), (123.3, -0.6), (121.5, -1.9), (123.2, -5.3), (121.5, -4.6), (121.0, -2.6), (120.4, -5.5), (119.4, -5.4), (118.8, -2.8), (120.0, 0.6), (125.2, 1.4)],
    [(128.7, 1.1), (128.1, -0.9), (127.9, 2.2), (128.7, 1.1)],
    [(105.8, -5.9), (102.6, -4.2), (95.3, 5.5), (97.5, 5.2), (103.8, 0.1), (103.4, -0.7), (106.1, -3.1), (105.8, -5.9)],
    [(117.9, 1.8), (119.0, 0.9), (117.8, 0.8), (116.1, -4.0), (110.2, -2.9), (109.1, -0.5), (109.7, 2.0), (113.0, 3.1), (116.7, 6.9), (119.2, 5.4), (117.3, 3.2), (117.9, 1.8)],
    [(126.4, 8.4), (125.4, 5.6), (123.6, 7.8), (121.9, 7.2), (125.4, 9.8), (126.4, 8.4)],
    [(81.2, 6.2), (79.9, 6.8), (80.1, 9.8), (81.8, 7.5), (81.2, 6.2)],
    [(-60.9, 10.1), (-62.0, 10.1), (-60.9, 10.1)],
    [(124.0, 10.3), (123.0, 9.0), (122.4, 9.7), (124.1, 11.2), (124.0, 10.3)],
    [(118.5, 9.3), (117.2, 8.4), (119.5, 11.4), (118.5, 9.3)],
    [(121.9, 11.9), (123.1, 11.6), (122.0, 10.4), (121.9, 11.9)],
    [(125.5, 12.2), (124.8, 10.1), (124.3, 12.6), (125.5, 12.2)],
    [(121.5, 13.1), (121.3, 12.2), (120.3, 13.5), (121.5, 13.1)],
    [(121.3, 18.5), (122.5, 17.1), (121.7, 14.3), (124.0, 13.8), (124.1, 12.5), (120.1, 15.0), (121.3, 18.5)],
    [(-65.6, 18.2), (-67.2, 18.4), (-65.6, 18.2)],
    [(-76.9, 17.9), (-78.3, 18.2), (-76.9, 17.9)],
    [(-72.6, 19.9), (-68.3, 18.6), (-71.4, 17.6), (-74.5, 18.3), (-72.3, 18.7), (-73.4, 19.6), (-72.6, 19.9)],
    [(110.3, 18.7), (108.6, 19.4), (110.8, 20.1), (110.3, 18.7)],
    [(-155.5, 19.1), (-155.9, 20.3), (-154.8, 19.5), (-155.5, 19.1)],
    [(-79.7, 22.8), (-74.2, 20.3), (-77.8, 19.9), (-77.1, 20.4), (-78.7, 21.6), (-81.8, 22.6), (-85.0, 21.9), (-82.3, 23.2), (-79.7, 22.8)],
    [(-77.5, 23.8), (-78.2, 25.2), (-77.5, 23.8)],
    [(121.2, 22.8), (120.7, 22.0), (120.1, 23.6), (121.5, 25.3), (121.2, 22.8)],
    [(-77.8, 26.6), (-79.0, 26.8), (-77.8, 26.6)],
    [(134.6, 34.1), (132.4, 33.0), (134.6, 34.1)],
    [(34.6, 35.7), (32.3, 35.1), (34.6, 35.7)],
    [(23.7, 35.7), (26.3, 35.3), (23.7, 35.7)],
    [(15.5, 38.2), (15.1, 36.6), (12.4, 37.6), (15.5, 38.2)],
    [(9.2, 41.2), (9.7, 39.2), (8.8, 38.9), (8.2, 41.0), (9.2, 41.2)],
    [(141.0, 37.1), (140.3, 35.1), (135.8, 33.5), (135.1, 34.6), (131.0, 33.9), (132.0, 33.1), (130.2, 31.4), (129.4, 33.3), (132.6, 35.4), (135.7, 35.5), (136.7, 37.3), (139.4, 38.2), (139.9, 40.6), (141.4, 41.4), (141.0, 37.1)],
    [(9.6, 42.2), (9.2, 41.4), (8.5, 42.3), (9.4, 43.0), (9.6, 42.2)],
    [(143.9, 44.2), (145.3, 44.4), (145.5, 43.3), (140.0, 41.6), (142.0, 45.6), (143.9, 44.2)],
    [(-63.7, 46.6), (-62.0, 46.4), (-63.7, 46.6)],
    [(-61.8, 49.1), (-64.5, 49.9), (-61.8, 49.1)],
    [(-123.5, 48.5), (-128.4, 50.8), (-123.5, 48.5)],
    [(-56.1, 50.7), (-56.8, 49.8), (-53.5, 49.2), (-53.1, 46.7), (-54.2, 47.8), (-55.4, 46.9), (-59.3, 47.6), (-55.4, 51.6), (-56.1, 50.7)],
    [(-132.7, 54.0), (-131.2, 52.2), (-132.7, 54.0)],
    [(143.6, 50.7), (144.7, 49.0), (143.2, 49.3), (143.5, 46.1), (142.1, 46.0), (142.2, 54.2), (143.6, 50.7)],
    [(-6.8, 52.3), (-10.0, 51.8), (-9.7, 53.9), (-6.7, 55.2), (-5.7, 54.6), (-6.8, 52.3)],
    [(12.7, 55.6), (12.1, 54.8), (10.9, 55.8), (12.7, 55.6)],
    [(-153.0, 57.1), (-154.7, 57.5), (-152.1, 57.6), (-153.0, 57.1)],
    [(-3.0, 58.6), (-4.1, 57.6), (-2.0, 57.7), (-3.1, 56.0), (1.7, 52.7), (1.4, 51.3), (-5.2, 50.0), (-3.4, 51.4), (-5.3, 52.0), (-4.2, 52.3), (-4.6, 53.5), (-2.9, 54.0), (-6.1, 56.8), (-5.0, 58.6), (-3.0, 58.6)],
    [(-165.6, 59.9), (-167.5, 60.2), (-165.6, 59.9)],
    [(-79.3, 62.2), (-80.4, 62.0), (-79.3, 62.2)],
    [(-81.9, 62.7), (-84.0, 62.5), (-81.9, 62.7)],
    [(-171.7, 63.8), (-168.7, 63.3), (-171.7, 63.8)],
    [(-85.2, 65.7), (-80.1, 63.7), (-87.2, 63.5), (-85.2, 65.7)],
    [(-14.5, 66.5), (-13.6, 65.1), (-18.7, 63.5), (-22.8, 64.0), (-21.8, 64.4), (-24.0, 64.9), (-22.2, 65.4), (-24.3, 65.6), (-14.5, 66.5)],
    [(-75.9, 67.1), (-77.2, 67.6), (-75.1, 68.0), (-75.9, 67.1)],
    [(-175.0, 66.6), (-169.9, 66.0), (-172.5, 65.4), (-173.0, 64.3), (-178.7, 66.1), (-180, 65.0), (-180, 69.0), (-175.0, 66.6)],
    [(-95.6, 69.1), (-99.8, 69.4), (-98.2, 70.1), (-95.6, 69.1)],
    [(180, 70.8), (178.7, 71.1), (180, 70.8)],
    [(-178.7, 70.9), (-180, 71.5), (-177.6, 71.3), (-178.7, 70.9)],
    [(-90.5, 69.5), (-90.6, 68.5), (-89.2, 69.3), (-87.4, 67.2), (-85.5, 69.9), (-82.6, 69.7), (-81.3, 69.2), (-81.3, 67.6), (-85.8, 66.6), (-93.2, 62.0), (-94.7, 58.9), (-92.3, 57.1), (-82.3, 55.1), (-82.1, 53.3), (-79.9, 51.2), (-78.6, 52.6), (-79.8, 54.7), (-76.5, 56.5), (-78.5, 58.8), (-77.3, 59.9), (-78.1, 62.3), (-73.8, 62.4), (-69.6, 61.1), (-69.3, 59.0), (-67.6, 58.2), (-64.6, 60.3), (-61.8, 56.3), (-57.3, 54.6), (-55.7, 52.1), (-60.0, 50.2), (-66.4, 50.2), (-71.1, 46.8), (-65.1, 49.2), (-64.5, 46.2), (-61.5, 45.9), (-60.5, 47.0), (-59.8, 45.9), (-65.4, 43.5), (-66.2, 44.5), (-64.4, 45.3), (-67.1, 45.1), (-70.7, 43.0), (-70.0, 41.6), (-75.5, 39.5), (-75.9, 37.2), (-76.3, 39.2), (-75.7, 35.6), (-81.3, 31.4), (-80.4, 25.2), (-84.1, 30.1), (-93.8, 29.7), (-96.6, 28.3), (-97.9, 22.4), (-96.3, 19.3), (-94.4, 18.1), (-92.0, 18.7), (-90.3, 21.0), (-87.1, 21.5), (-88.9, 15.9), (-83.4, 15.3), (-83.8, 11.1), (-81.4, 8.8), (-79.6, 9.6), (-76.8, 8.6), (-74.9, 11.1), (-71.8, 12.4), (-71.7, 9.1), (-69.9, 12.2), (-68.2, 10.6), (-61.9, 10.7), (-62.4, 9.9), (-57.1, 6.0), (-51.3, 4.2), (-50.4, -0.1), (-44.9, -1.6), (-44.6, -2.7), (-40.0, -2.9), (-35.6, -5.1), (-34.7, -7.3), (-38.7, -13.1), (-40.9, -21.9), (-47.6, -24.9), (-48.9, -28.7), (-53.8, -34.4), (-58.4, -33.9), (-56.8, -36.9), (-59.2, -38.7), (-62.3, -38.8), (-62.7, -41.0), (-65.1, -41.1), (-63.5, -42.6), (-67.3, -45.6), (-66.0, -48.1), (-69.1, -50.7), (-68.2, -52.3), (-71.0, -53.8), (-74.9, -52.3), (-75.6, -48.7), (-74.1, -46.9), (-75.6, -46.6), (-72.7, -42.4), (-74.3, -43.2), (-73.6, -37.2), (-71.4, -32.4), (-70.2, -19.8), (-71.5, -17.4), (-76.0, -14.6), (-81.2, -6.1), (-79.8, -2.7), (-80.9, -1.1), (-77.1, 3.8), (-78.2, 8.3), (-79.6, 8.9), (-80.9, 7.2), (-85.7, 9.9), (-87.5, 13.3), (-103.5, 18.3), (-105.5, 19.9), (-106.0, 22.8), (-114.8, 31.8), (-109.4, 23.2), (-112.2, 24.7), (-115.1, 27.7), (-114.2, 28.6), (-117.3, 33.0), (-120.6, 34.6), (-124.4, 40.3), (-124.7, 48.2), (-122.6, 47.1), (-122.8, 49.0), (-127.4, 50.8), (-134.1, 58.1), (-147.1, 60.9), (-151.7, 59.2), (-150.6, 61.3), (-158.4, 56.0), (-164.8, 54.4), (-157.7, 57.6), (-157.0, 58.9), (-162.0, 58.7), (-161.9, 59.6), (-166.1, 61.5), (-164.6, 63.1), (-160.8, 63.8), (-160.8, 64.8), (-165.0, 64.4), (-168.1, 65.7), (-161.7, 66.1), (-166.8, 68.4), (-156.6, 71.4), (-136.5, 68.9), (-128.1, 70.5), (-108.9, 67.4), (-108.2, 68.7), (-106.2, 68.8), (-101.5, 67.6), (-97.7, 68.6), (-96.1, 67.3), (-94.2, 69.1), (-96.5, 70.1), (-95.2, 71.9), (-90.5, 69.5)],
    [(-114.2, 73.1), (-109.9, 73.0), (-108.2, 71.7), (-108.4, 73.1), (-106.5, 73.1), (-101.1, 69.6), (-113.3, 68.5), (-117.3, 70.0), (-112.4, 70.4), (-119.4, 71.6), (-114.2, 73.1)],
    [(-104.5, 73.4), (-106.9, 73.5), (-104.5, 73.4)],
    [(-76.3, 73.1), (-80.9, 73.3), (-76.3, 73.1)],
    [(-86.6, 73.2), (-82.3, 73.8), (-80.7, 72.1), (-77.8, 72.7), (-72.2, 71.6), (-67.0, 69.2), (-68.8, 68.7), (-61.9, 66.9), (-63.9, 65.0), (-68.0, 66.3), (-64.7, 63.4), (-68.8, 63.7), (-66.2, 61.9), (-74.8, 64.7), (-77.7, 64.2), (-77.9, 65.3), (-74.0, 65.5), (-72.9, 67.7), (-79.0, 70.2), (-89.9, 71.2), (-89.4, 73.1), (-85.8, 73.8), (-86.6, 73.2)],
    [(-100.4, 73.8), (-97.4, 73.8), (-98.1, 73.0), (-96.7, 71.7), (-102.5, 72.5), (-100.4, 72.7), (-101.5, 73.4), (-100.4, 73.8)],
    [(143.6, 73.2), (139.9, 73.4), (143.6, 73.2)],
    [(-93.2, 72.8), (-95.4, 72.1), (-96.0, 73.4), (-90.5, 73.9), (-93.2, 72.8)],
    [(-120.5, 71.4), (-125.9, 71.9), (-123.9, 73.7), (-124.9, 74.3), (-115.5, 73.5), (-120.5, 71.4)],
    [(150.7, 75.1), (146.1, 75.2), (150.7, 75.1)],
    [(-93.6, 75.0), (-96.8, 74.9), (-93.6, 75.0)],
    [(145.1, 75.6), (137.0, 75.3), (138.8, 76.1), (145.1, 75.6)],
    [(-98.5, 76.7), (-98.2, 75), (-102.5, 75.6), (-98.5, 76.7)],
    [(-108.2, 76.2), (-105.7, 75.5), (-112.2, 74.4), (-113.9, 74.7), (-111.8, 75.2), (-117.7, 75.2), (-115.4, 76.5), (-108.2, 76.2)],
    [(57.5, 70.7), (51.5, 72.0), (55.6, 75.1), (68.9, 76.5), (58.5, 74.3), (55.4, 72.4), (57.5, 70.7)],
    [(-94.7, 77.1), (-79.8, 74.9), (-89.8, 74.5), (-97.1, 76.8), (-94.7, 77.1)],
    [(-116.2, 77.6), (-117.1, 76.5), (-122.9, 76.1), (-116.2, 77.6)],
    [(107.0, 77.0), (114.1, 75.8), (109.4, 74.2), (127.0, 73.6), (131.3, 70.8), (132.3, 71.8), (139.9, 71.5), (139.1, 72.4), (140.5, 72.8), (169.6, 68.7), (170.8, 69.0), (170.5, 70.1), (175.7, 69.9), (180, 69.0), (180, 65.0), (177.4, 64.6), (179.2, 62.3), (173.7, 61.7), (170.3, 59.9), (163.5, 59.9), (162.0, 58.2), (163.2, 57.6), (162.1, 54.9), (156.8, 51.0), (155.9, 56.8), (164.5, 62.6), (160.1, 60.5), (159.3, 61.8), (156.7, 61.4), (154.2, 59.8), (155.0, 59.1), (142.2, 59.0), (135.1, 54.7), (139.9, 54.2), (141.4, 52.2), (138.2, 46.3), (127.5, 39.8), (129.5, 36.8), (129.1, 35.1), (126.5, 34.4), (126.9, 36.9), (124.7, 38.1), (125.3, 39.6), (121.1, 38.9), (121.6, 40.9), (118.0, 39.2), (118.9, 37.4), (122.4, 37.5), (119.2, 34.9), (121.9, 31.7), (121.7, 28.2), (115.9, 22.8), (110.8, 21.4), (110.4, 20.3), (108.5, 21.7), (105.9, 19.8), (109.3, 13.4), (109.2, 11.7), (105.2, 8.6), (105.1, 9.9), (100.1, 13.4), (99.2, 9.2), (103.0, 5.5), (104.2, 1.3), (101.4, 2.8), (100.1, 6.5), (98.3, 7.8), (98.8, 11.4), (97.2, 16.9), (94.2, 16.0), (94.3, 18.2), (91.4, 22.8), (87.0, 21.5), (80.3, 15.9), (79.9, 10.4), (77.5, 8.0), (73.5, 16.0), (72.6, 21.4), (70.5, 20.9), (66.4, 25.4), (57.4, 25.7), (56.5, 27.1), (54.7, 26.5), (51.5, 27.9), (50.1, 30.1), (48.0, 30.0), (51.8, 24.0), (54.0, 24.1), (56.4, 26.4), (56.8, 24.2), (59.8, 22.3), (55.3, 17.2), (43.5, 12.6), (42.6, 16.8), (34.6, 28.1), (34.9, 29.5), (33.9, 27.6), (32.4, 29.9), (36.9, 22.0), (37.5, 18.6), (43.3, 12.4), (42.7, 11.7), (44.6, 10.4), (51.1, 12.0), (51.0, 10.6), (47.7, 4.2), (39.2, -4.7), (40.8, -14.7), (34.8, -19.8), (35.6, -23.7), (32.6, -25.7), (32.2, -28.8), (25.8, -33.9), (18.4, -34.1), (11.8, -18.1), (13.7, -10.7), (11.9, -5.0), (8.8, -1.1), (9.4, 3.7), (8.5, 4.8), (5.9, 4.3), (4.3, 6.3), (-2.0, 4.7), (-9.0, 4.8), (-16.6, 12.2), (-17.6, 14.7), (-16.1, 18.1), (-17.0, 21.9), (-5.9, 35.8), (-2.2, 35.2), (9.5, 37.4), (11.1, 36.9), (10.3, 33.8), (19.1, 30.3), (21.5, 32.8), (28.9, 30.9), (33.8, 31.0), (36.2, 36.7), (27.6, 36.7), (26.2, 39.5), (33.5, 42.0), (38.3, 40.9), (41.7, 42.0), (36.7, 45.2), (39.1, 47.3), (35.0, 46.3), (36.3, 45.1), (33.9, 44.4), (32.5, 45.3), (33.3, 46.1), (30.7, 46.6), (27.7, 42.6), (28.8, 41.1), (22.6, 40.3), (24.0, 37.7), (22.5, 36.4), (19.4, 40.3), (19.5, 41.7), (13.1, 45.7), (12.6, 44.1), (18.5, 40.2), (16.9, 40.4), (16.1, 38.0), (15.4, 40.0), (8.9, 44.4), (3.1, 43.1), (-2.1, 36.7), (-5.4, 35.9), (-8.9, 36.9), (-9.4, 43.0), (-1.4, 44.0), (-1.2, 46.0), (-4.6, 48.7), (-1.6, 48.6), (-1.9, 49.8), (1.3, 50.1), (4.7, 53.1), (8.1, 53.5), (8.5, 57.1), (10.6, 57.7), (9.7, 55.5), (10.9, 54.0), (19.7, 54.4), (21.3, 55.2), (21.6, 57.4), (24.1, 57.0), (23.3, 59.2), (29.1, 60.0), (21.3, 60.7), (21.5, 63.2), (25.4, 65.1), (22.2, 65.7), (17.8, 62.7), (17.1, 61.3), (18.8, 60.1), (15.9, 56.1), (12.9, 55.4), (10.4, 59.5), (5.7, 58.6), (5.0, 62.0), (14.8, 67.8), (24.5, 71.0), (28.2, 71.2), (41.1, 67.5), (38.4, 66.0), (33.2, 66.6), (37.0, 63.8), (37.2, 65.1), (39.6, 64.5), (42.1, 66.5), (43.9, 66.1), (43.5, 68.6), (46.3, 68.3), (46.3, 66.7), (53.7, 68.9), (59.9, 68.3), (61.1, 68.9), (60.6, 69.9), (68.5, 68.1), (69.2, 68.6), (66.9, 69.5), (66.7, 71.0), (69.2, 72.8), (72.6, 72.8), (71.8, 71.4), (73.7, 68.4), (71.3, 66.3), (72.4, 66.2), (75.1, 67.8), (73.1, 71.4), (74.7, 72.8), (76.4, 71.2), (75.9, 71.9), (77.6, 72.3), (81.5, 71.8), (80.5, 73.6), (86.8, 73.9), (86.0, 74.5), (87.2, 75.1), (104.4, 77.7), (107.0, 77.0)],
    [(-93.8, 77.5), (-96.4, 77.8), (-93.8, 77.5)],
    [(-110.2, 77.7), (-113.5, 77.7), (-110.2, 77.7)],
    [(24.7, 77.9), (20.7, 77.7), (24.7, 77.9)],
    [(-109.7, 78.6), (-112.5, 78.4), (-109.7, 78.6)],
    [(-95.8, 78.1), (-98.6, 78.9), (-95.8, 78.1)],
    [(-100.1, 78.3), (-105.2, 78.4), (-104.2, 78.7), (-105.5, 79.3), (-100.1, 78.3)],
    [(105.1, 78.3), (99.4, 77.9), (102.1, 79.3), (105.1, 78.3)],
    [(18.3, 79.7), (21.5, 79.0), (15.9, 76.8), (10.4, 79.7), (18.3, 79.7)],
    [(25.4, 80.4), (27.4, 80.1), (17.4, 80.3), (25.4, 80.4)],
    [(51.1, 80.5), (44.8, 80.6), (51.1, 80.5)],
    [(99.9, 78.9), (91.2, 80.3), (95.9, 81.3), (100.2, 79.8), (99.9, 78.9)],
    [(-87.0, 79.7), (-85.8, 79.3), (-90.8, 78.2), (-96.7, 80.2), (-92.4, 81.3), (-87.0, 79.7)],
    [(-68.5, 83.1), (-61.9, 82.6), (-76.9, 79.3), (-75.4, 78.5), (-80.6, 76.2), (-89.5, 76.5), (-87.8, 77.2), (-88.3, 77.9), (-85.0, 77.5), (-88.0, 78.4), (-85.1, 79.3), (-86.9, 80.3), (-81.8, 80.5), (-91.6, 81.9), (-68.5, 83.1)],
    [(-27.1, 83.5), (-20.8, 82.7), (-31.9, 82.2), (-12.2, 81.3), (-20.0, 80.2), (-17.7, 80.1), (-19.7, 78.8), (-18.5, 77.0), (-21.7, 76.6), (-19.8, 76.1), (-20.7, 75.2), (-19.4, 74.3), (-23.6, 73.3), (-22.3, 72.2), (-24.8, 72.3), (-21.8, 70.7), (-25.5, 71.4), (-26.4, 70.2), (-22.3, 70.1), (-39.8, 65.5), (-42.8, 62.7), (-43.4, 60.1), (-48.3, 60.9), (-51.6, 63.6), (-54.0, 67.2), (-50.9, 69.9), (-54.7, 69.6), (-54.4, 70.8), (-51.4, 70.6), (-55.8, 71.7), (-54.7, 72.6), (-58.6, 75.5), (-68.5, 76.1), (-71.4, 77.0), (-66.8, 77.4), (-73.3, 78.0), (-65.7, 79.4), (-68.0, 80.1), (-62.7, 81.8), (-44.5, 81.7), (-46.8, 82.6), (-27.1, 83.5)],
]

# (card number, lon, lat, pin offset (dx, dy) for legibility, leader?)
# v9: offsets are SMALL (<=10px) because the map is ~0.74px/degree —
# a 14px offset moves a pin ~19 degrees, whole countries away (the
# v8 bug: pins 4/5/8/11 inverse-projected to Xinjiang, Russia, Chad,
# NE China). Where the true spot cannot hold a pin, offset into the
# ADJACENT SEA with a leader, never onto another country's land.
# The Gulf cluster is the tightest on the page: pins 2 (Hormuz),
# 4 (Reko Diq) and 8 (Doha) have true spots ~4px apart, so they get
# radius 6 (others 7) and are spread along the Gulf / Gulf of Oman /
# Arabian Sea with leaders from their true spots. Pin 4's drawn
# centre inverse-projects to (72.5, 26.5) — in Pakistan, per the
# brief's direction; pin 8's to ~(59.5, 12) — Arabian Sea, the
# cluster forces a long leader, but it is adjacent sea, not land.
# v11.2: pins 1 and 4 move with the replaced cards — 1 Fujian ->
# Beijing (Tianwen-2: CNSA announced the sampling from Beijing; the
# sampling itself was in deep space at Kamo'oalewa, so the pin marks
# the earthly anchor, as the Bitcoin pin marks New York), 4 Reko Diq
# -> Naypyidaw. Both true spots are on land with no offset needed.
# Pin 4 leaves the Gulf cluster but keeps radius 6 by number; the
# closest pair is still 2-8 at 12.1px. Leaders are drawn in a separate
# first pass so no leader is ever drawn over a pin circle (thin, width 1).
PINS = [
    (1, 116.4, 39.9, (0, 0), False),  # Beijing (Tianwen-2 / CNSA announcement; sampling in space)
    (2, 56, 26, (-2, -4), True),     # Strait of Hormuz (drawn on the Gulf's north shore)
    (3, 30, 50, (0, 0), False),      # Kyiv
    (4, 96.2, 19.8, (0, 0), False),  # Naypyidaw, Myanmar (ICJ protest rally)
    (5, -74.0, 40.7, (0, 0), False),  # New York (Bitcoin / US markets)
    (6, -118.7, 34.3, (0, 0), False),  # Simi Valley, California (Reagan Forum)
    (7, -97.8, 31.1, (0, 0), False),  # Fort Hood, Texas
    (8, 51.5, 25.3, (5, 7), True),   # Doha, Qatar (drawn on the peninsula's SE coast, leader from Doha)
    (9, -16.6, 13.45, (0, 0), False),  # Banjul, Gambia
    (10, -56.2, -34.9, (0, -4), True),  # Montevideo, Uruguay (Mercosur)
    (11, 108, 8, (0, 2), True),      # South China Sea (approx., water cannon)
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
BIG_IMG_H = 78
SMALL_IMG_H = 54


def draw_card(d, card, cx, cy, w, img_h, pad, f_kick, f_head, f_body,
              f_src, f_tag, f_status, f_badge, head_lead, body_lead,
              status_h, badge_r, card_h):
    """One winner-style card: badge, image, status bar, kicker, headline,
    body, source + tag pinned to the card bottom. (v8: no WHY IT MATTERS
    line — the space goes to the bottom section.)"""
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
    # v11: body in the timeline's compact sans with ink deepened to #111,
    # so it stays readable at 300px. NO stroke: PIL's stroke_width 1 at
    # 10px renders as an unreadable black blob (verified with a test
    # render); bold bodies were also rejected — SERIF_B 10 pushes cards
    # 5/9/11 to 3 lines and SERIF_B 13 pushes card 3 to 4 lines.
    # Sans keeps every body's line count identical to v10, so the card
    # heights — and the whole geometry — are unchanged.
    y = draw_wrapped(d, tx, y, card["body"], f_body, tw, (17, 17, 17),
                     leading=body_lead)
    y += 4
    # source line + confidence tag, pinned to the card bottom
    src_y = cy + card_h - 16
    d.text((tx, src_y), "Sat 5 Dec · " + card["src"], font=f_src, fill=grey)
    tag = card["tag"]
    tag_c = GREEN if card["tag"] in ("CONFIRMED", "OFFICIAL") else RED
    twd = d.textlength(tag, font=f_tag)
    d.text((cx + w - pad - twd, src_y), tag, font=f_tag, fill=tag_c)
    return card_h


def card_content_height(d, card, tw, f_head, f_body, head_lead,
                        body_lead, img_h, status_h):
    """Height of a card's flowing content (kicker..body) for row sizing."""
    h = img_h + status_h + 6
    h += 14  # kicker line
    h += len(wrap(d, card["head"], f_head, tw)) * head_lead + 4
    h += len(wrap(d, card["body"], f_body, tw)) * body_lead + 4
    h += 16  # source line + bottom padding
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
    band_y, band_h = 22, 64
    d.rectangle([M, band_y, M + CW, band_y + band_h], fill=NAVY)
    f_date = font(SERIF_B, 48)
    date_txt = "Saturday 5 December 2026"
    date_w = d.textlength(date_txt, font=f_date)
    d.text((M, band_y + 10), date_txt, font=f_date, fill=paper)
    rx = 800
    d.text((rx, band_y + 6), "34 STORIES", font=font(SANS_B, 18), fill=BRIGHT_RED)
    d.text((rx, band_y + 27), "6 CONTINENTS · 11 PICTURED",
           font=font(SANS, 11), fill=paper)
    d.text((rx, band_y + 43), "TIMES UTC",
           font=font(SANS, 11), fill=paper)
    diag.append(("masthead", 8, band_y + band_h))
    diag.append(("date width px", int(date_w), int(date_w)))

    # --- 24H UTC TIMELINE: one line, verified HH:MM UTC points only -------
    # --- (replaces SATURDAY IN NUMBERS, whose figures duplicated the
    # --- cards; the freed ~24px goes to the bottom section).
    tl_y = band_y + band_h + 6
    d.text((M, tl_y), "24H UTC TIMELINE", font=font(SANS_B, 11), fill=red)
    f_tl = font(SANS, 10)
    f_tl_b = font(SANS_B, 10)
    tl_x = M + d.textlength("24H UTC TIMELINE", font=font(SANS_B, 11)) + 12
    x = tl_x
    for i, (t, lab) in enumerate(TIMELINE):
        if i:
            d.text((x, tl_y + 1), "·", font=f_tl, fill=grey)
            x += d.textlength("·  ", font=f_tl)
        d.text((x, tl_y + 1), t, font=f_tl_b, fill=red)
        x += d.textlength(t + " ", font=f_tl_b)
        d.text((x, tl_y + 1), lab, font=f_tl, fill=ink)
        x += d.textlength(lab + "  ", font=f_tl)
    tl_end = tl_y + 16
    rule(d, M, tl_end, CW, fill=hair, width=1)
    diag.append(("timeline", tl_y, tl_end))

    # --- Big cards: 3 across ---------------------------------------------
    big_y = tl_end + 6
    big_w = 309
    big_x = (M, M + big_w + 16, M + 2 * (big_w + 16))
    f_bkick = font(SANS_B, 11)
    f_bhead = font(SERIF_B, 20)
    f_bbody = font(SANS, 13)  # v11: sans body, thicker stems at 300px
    f_bsrc = font(SANS, 10)
    f_btag = font(SANS_B, 11)
    f_bstatus = font(SANS_B, 12)
    f_bbadge = font(SANS_B, 13)
    big_tw = big_w - 24
    big_h = 0
    for c in CARDS[:3]:
        h = card_content_height(d, c, big_tw, f_bhead, f_bbody,
                                21, 13, BIG_IMG_H, 18)
        big_h = max(big_h, h)
    big_h += 4  # bottom breathing room
    for i, c in enumerate(CARDS[:3]):
        draw_card(d, c, big_x[i], big_y, big_w, BIG_IMG_H, 12,
                  f_bkick, f_bhead, f_bbody, f_bsrc, f_btag,
                  f_bstatus, f_bbadge, 21, 13, 18, 13, big_h)
    big_end = big_y + big_h
    diag.append(("big cards", big_y, big_end))
    diag.append(("big card h", big_h, big_h))

    # --- Small cards: 4 across, compact tier (v7) --------------------------
    # --- Two rows of 4: cards 4-7, then 8-11. Compact fonts keep each
    # --- row ~160px now that the WHY lines are gone.
    small_y = big_end + 5
    small_w = 231
    small_x = (M, M + small_w + 12, M + 2 * (small_w + 12), M + 3 * (small_w + 12))
    f_skick = font(SANS_B, 9)
    f_shead = font(SERIF_B, 14)
    f_sbody = font(SANS, 10)  # v11: sans body, thicker stems at 300px
    f_ssrc = font(SANS, 9)
    f_stag = font(SANS_B, 9)
    f_sstatus = font(SANS_B, 10)
    f_sbadge = font(SANS_B, 11)
    small_tw = small_w - 16
    small_h = 0
    for c in CARDS[3:7]:
        h = card_content_height(d, c, small_tw, f_shead, f_sbody,
                                17, 12, SMALL_IMG_H, 14)
        small_h = max(small_h, h)
    small_h += 4
    for i, c in enumerate(CARDS[3:7]):
        draw_card(d, c, small_x[i], small_y, small_w, SMALL_IMG_H, 8,
                  f_skick, f_shead, f_sbody, f_ssrc, f_stag,
                  f_sstatus, f_sbadge, 17, 12, 14, 11, small_h)
    small_end = small_y + small_h
    diag.append(("small cards", small_y, small_end))
    diag.append(("small card h", small_h, small_h))

    # --- Second row of pictured cards: 8, 9, 10, 11 -----------------------
    new_y = small_end + 5
    new_h = 0
    for c in CARDS[7:11]:
        h = card_content_height(d, c, small_tw, f_shead, f_sbody,
                                17, 12, SMALL_IMG_H, 14)
        new_h = max(new_h, h)
    new_h += 4
    for i, c in enumerate(CARDS[7:11]):
        draw_card(d, c, small_x[i], new_y, small_w, SMALL_IMG_H, 8,
                  f_skick, f_shead, f_sbody, f_ssrc, f_stag,
                  f_sstatus, f_sbadge, 17, 12, 14, 11, new_h)
    new_end = new_y + new_h
    diag.append(("new cards", new_y, new_end))
    diag.append(("new card h", new_h, new_h))

    # --- Bottom: map (left) + also-list (right) ----------------------------
    bot_head_y = new_end + 5
    d.text((M, bot_head_y), "WHERE IT HAPPENED",
           font=font(SANS_B, 14), fill=red)
    also_x = 388
    d.text((also_x, bot_head_y), "ALSO ON SATURDAY 5 DECEMBER",
           font=font(SANS_B, 14), fill=red)
    bot_y = bot_head_y + 20
    # Real-coastline world map, Robinson projection (like the winners':
    # high latitudes compressed, so Greenland is a separate small island
    # and the Arctic band no longer merges into one flat strip), pale-blue
    # ocean, land in warm tan, pins 1-11 placed by real lat/long.
    map_x, map_w, map_h = M, 340, 195
    OCEAN = (206, 224, 235)
    d.rectangle([map_x, bot_y, map_x + map_w, bot_y + map_h],
                fill=OCEAN, outline=ink, width=1)

    # Robinson projection (Snyder 1987): X and Y tabulated every 5 deg of
    # latitude; x = 0.8487 * R * lon(rad) * X, y = 1.3523 * R * Y.
    ROB_X = [1.0000, 0.9986, 0.9954, 0.9900, 0.9822, 0.9730, 0.9600,
             0.9427, 0.9216, 0.8962, 0.8679, 0.8350, 0.7986, 0.7597,
             0.7186, 0.6732, 0.6213, 0.5722, 0.5322]
    ROB_Y = [0.0000, 0.0620, 0.1240, 0.1860, 0.2480, 0.3100, 0.3720,
             0.4340, 0.4958, 0.5571, 0.6176, 0.6769, 0.7346, 0.7903,
             0.8435, 0.8936, 0.9394, 0.9761, 1.0000]

    def _interp(table, alat):
        i = min(int(alat // 5), 17)
        f = (alat - 5 * i) / 5.0
        return table[i] * (1 - f) + table[i + 1] * f

    def rob(lon, lat):
        alat = abs(lat)
        x = 0.8487 * math.radians(lon) * _interp(ROB_X, alat)
        y = 1.3523 * _interp(ROB_Y, alat) * (1 if lat >= 0 else -1)
        return (x, y)

    # Fit the projected coastlines inside the panel with ~14px margins on
    # every side: scale from the actual data extent, centre on the panel.
    _pts = [rob(lon, lat) for poly in CONTINENTS for lon, lat in poly]
    _xs = [p[0] for p in _pts]
    _ys = [p[1] for p in _pts]
    _margin = 14
    _scale = min((map_w - 2 * _margin) / (max(_xs) - min(_xs)),
                 (map_h - 2 * _margin) / (max(_ys) - min(_ys)))
    _cx = (min(_xs) + max(_xs)) / 2
    _cy = (min(_ys) + max(_ys)) / 2
    _px0 = map_x + map_w / 2
    _py0 = bot_y + map_h / 2

    def proj(lon, lat):
        x, y = rob(lon, lat)
        return (_px0 + (x - _cx) * _scale, _py0 - (y - _cy) * _scale)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly],
                  fill=LAND, outline=LAND_EDGE)
    f_pin = font(SANS_B, 10)
    f_pin_s = font(SANS_B, 8)  # Gulf-cluster pins 2/4/8 are radius 6
    # Pass 1: leaders (thin, width 1) — drawn first so no leader ever
    # crosses over a pin circle; circles are drawn on top in pass 2.
    for num, lon, lat, (dx, dy), leader in PINS:
        if leader:
            px, py = proj(lon, lat)
            d.line([(px, py), (px + dx, py + dy)], fill=grey, width=1)
    # Pass 2: circles + numbers.
    for num, lon, lat, (dx, dy), leader in PINS:
        px, py = proj(lon, lat)
        qx, qy = px + dx, py + dy
        r = 6 if num in (2, 4, 8) else 7
        fp = f_pin_s if num in (2, 4, 8) else f_pin
        d.ellipse([qx - r, qy - r, qx + r, qy + r], fill=RED, outline=paper, width=1)
        ns = str(num)
        nw = d.textlength(ns, font=fp)
        d.text((qx - nw / 2, qy - fp.size // 2 - 1), ns, font=fp, fill=paper)
    map_end = bot_y + map_h
    # Also-list: 23 stories in 3 columns, 10px type, 12px leading.
    # v11: the timeline's compact sans (was thin serif) + #111 ink, so the
    # list stays crisp at 300px. NO stroke: PIL's stroke_width 1 at 10px
    # renders as an unreadable black blob (verified with a test render).
    # Wrap re-verified at 177px / SANS 10: columns still 16/17/14 lines,
    # only item 26 at 3 lines (its 3rd line is a full "Express, 5 Dec)",
    # not an orphan).
    # Hanging indent after the bold red number. Each item is ONE string
    # "text (Source, 5 Dec)", wrapped once and drawn once — no bracket
    # is ever redrawn (that was the v7 ghost-bracket bug). Columns are
    # sequential chunks (v9): col 1 = items 12-19, col 2 = 20-27,
    # col 3 = 28-34, so the numbers read in order down each column.
    f_anum = font(SANS_B, 9)
    f_aitem = font(SANS, 10)
    also_col_w = 193
    also_tw = 177
    also_lead = 12
    also_lines = []
    for (n, txt, src) in ALSO:
        full = "%s (%s, 5 Dec)" % (txt, src)
        also_lines.append(wrap(d, full, f_aitem, also_tw))
    col_items = [list(range(0, 8)), list(range(8, 16)), list(range(16, 23))]
    col_lines_n = [sum(len(also_lines[j]) for j in col) for col in col_items]
    for col in range(3):
        x = also_x + col * (also_col_w + 12)
        y = bot_y
        for j in col_items[col]:
            n, txt, src = ALSO[j]
            num = "%d." % n
            nw = d.textlength(num, font=f_anum)
            tx = x + nw + 2
            d.text((x, y), num, font=f_anum, fill=red)
            for k, line in enumerate(also_lines[j]):
                d.text((tx, y + k * also_lead), line, font=f_aitem,
                       fill=(17, 17, 17))
            y += len(also_lines[j]) * also_lead
    items_end = bot_y + max(col_lines_n) * also_lead
    diag.append(("bottom", bot_y, max(map_end, items_end)))
    diag.append(("also cols", col_lines_n[0], max(col_lines_n)))

    # --- BY CONTINENT strip: one compact line under the bottom section,
    # --- above DATE CHECK. 6-continent count (Middle East folded into
    # --- Asia, so the title matches the masthead's "6 CONTINENTS"):
    # --- v11: Asia 17 (cards 1,2,4,11 + list 13,14,15,16,19,24,25,26,27,
    # --- 28,29,31,34), Europe 6 (cards 3,8 + list 12,22,30,32),
    # --- N. America 5 (cards 5,6,7 + list 18,20), Africa 4 (card 9 +
    # --- list 17,21,23), S. America 1 (card 10), Oceania 1 (list 33) = 34.
    # --- Judgement calls, all recorded: list 24 (Korea–Mercosur talks)
    # --- counts as Asia by first-named party / Yonhap dateline; card 5
    # --- (Bitcoin, placeless global market) counts as N. America by USD
    # --- price / Barron's US reporting (pin: New York).
    # --- v11.2: card 1 Fujian -> Tianwen-2 (still Asia/China), card 4
    # --- Reko Diq -> Myanmar rally (still Asia) — counts unchanged.
    strip_y = max(map_end, items_end) + 8
    d.text((M, strip_y), "BY CONTINENT — ", font=font(SANS_B, 11), fill=red)
    strip_txt = ("ASIA 17 · EUROPE 6 · N. AMERICA 5 · AFRICA 4 · "
                 "S. AMERICA 1 · OCEANIA 1 · TOTAL 34")
    sx = M + d.textlength("BY CONTINENT — ", font=font(SANS_B, 11))
    d.text((sx, strip_y), strip_txt, font=font(SANS, 11), fill=ink)
    diag.append(("continent strip", strip_y, strip_y + 13))

    # --- DATE CHECK box (red border) ---------------------------------------
    dc_y = strip_y + 13 + 8
    dc_h = 20
    d.rectangle([M, dc_y, M + CW, dc_y + dc_h], outline=RED, width=2)
    d.text((M + 12, dc_y + 5),
           "DATE CHECK: Every story happened or was first reported Sat 5 Dec "
           "2026 (UTC/local) — each names its outlet and date.",
           font=font(SERIF, 11), fill=ink)
    diag.append(("date check", dc_y, dc_y + dc_h))

    # --- Footer: markets strip + HOW SURE legend ----------------------------
    foot_y = dc_y + dc_h + 4
    d.text((M, foot_y),
           "MARKETS — FRI 4 DEC CLOSE:  S&P 500  7,297.07  −1.47%   ·   "
           "Nasdaq  −2.37%   ·   Nikkei 225  −2.70%   ·   Gold  $3,783.30  +0.33%",
           font=font(SANS_B, 12), fill=ink)
    d.text((M, foot_y + 14),
           "HOW SURE: OFFICIAL — an authority's own word · CONFIRMED — two or "
           "more outlets · REPORTED — one outlet · CLAIM — one side, "
           "unverified. Pictures are drawings, not photos.",
           font=font(SANS, 10), fill=grey)
    diag.append(("footer", foot_y, foot_y + 24))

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
