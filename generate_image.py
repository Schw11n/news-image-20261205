#!/usr/bin/env python3
"""Sum up 5 December 2026 world news in one image.

Deterministic, offline, stdlib + Pillow only. Writes a 1024x1024 PNG
newspaper front page to /output/entry.png (and a copy to entry.png
beside this file for local inspection). No network, no clock, no
randomness: running it twice produces identical bytes.
"""
import os
import textwrap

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
    colour per story: orange fire, teal sea, gold dome, ochre pit,
    red warning. Every scene is drawn to be read at a glance: a truck
    in a burning tunnel, a jet over the sea with a rescue raft, a
    Kyiv skyline under a missile streak, a terraced open-pit mine,
    nuclear cooling towers under an atom sign.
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
    else:  # "court"
        for i in range(3):
            rect(0.15 + i * 0.28, 0.35, 0.23 + i * 0.28, 0.85, (90, 100, 120))
        rect(0.05, 0.2, 0.95, 0.35, (70, 80, 100))
        rect(0.05, 0.85, 0.95, 0.95, (70, 80, 100))


STORIES = [
    # (kicker, headline, body, source, illustration)
    ("UNITED STATES", "F-16 down over Hormuz; pilot rescued",
     "A US F-16 crashed in the Strait of Hormuz on Friday. The pilot was rescued at sea.",
     "BBC News / AP - 5 Dec 2026", "jet"),
    ("UKRAINE", "Russian missile hits Kyiv mall; four killed",
     "A Russian missile struck the Oasis shopping centre in Kyiv, killing at least four and wounding 12.",
     "One Turn / Horizon - 5 Dec 2026", "city"),
    ("PAKISTAN", "Five killed, hostages taken at Reko Diq",
     "Militants attacked the Reko Diq mine in Balochistan, killing five and taking hostages.",
     "BBC News - 5 Dec 2026", "mine"),
    ("RUSSIA", "Blast at Sarov nuclear centre kills five",
     "Five people died in an explosion at the Russian nuclear research centre in Sarov.",
     "AFP - 5 Dec 2026", "atom"),
]

LEAD_BODY = ("A truck fire in a highway tunnel in China's Fujian province killed "
              "26 people, state media reported. The fire broke out in the tunnel "
              "and trapped vehicles inside, in one of the deadliest road accidents "
              "in China this year.")


def build():
    img = Image.new("RGB", (W, H), (250, 248, 242))
    d = ImageDraw.Draw(img)
    ink = (20, 20, 20)
    grey = (90, 88, 84)
    red = (165, 30, 25)

    # Masthead
    d.text((32, 22), "THE WORLD", font=font(SERIF_B, 72), fill=ink)
    d.text((32, 102), "SATURDAY, 5 DECEMBER 2026  |  ONE DAY, ONE PAGE",
           font=font(SANS_B, 20), fill=red)
    rule(d, 32, 140, 960, width=4)
    rule(d, 32, 148, 960, width=1)

    # Lead story
    d.text((32, 168), "CHINA  -  LEAD STORY", font=font(SANS_B, 19), fill=red)
    y = draw_wrapped(d, 32, 196, "Tunnel truck fire kills 26 in Fujian",
                     font(SERIF_B, 46), 600, ink, leading=54)
    y = draw_wrapped(d, 32, y + 10, LEAD_BODY, font(SERIF, 20), 600, ink, leading=27)
    d.text((32, y + 8), "Source: China state media / Horizon - 5 Dec 2026",
           font=font(SANS, 16), fill=grey)
    illustration(d, (668, 168, 992, 400), "tunnel")
    d.text((668, 408), "Illustration: a highway tunnel in Fujian, China.",
           font=font(SANS, 14), fill=grey)
    rule(d, 32, 456, 960, width=2)

    # Grid of four stories: two columns, two rows
    cols_x = (32, 512)
    col_w = 448
    rows_y = (472, 662)
    for i, (kicker, head, body, src, kind) in enumerate(STORIES[:4]):
        cx = cols_x[i % 2]
        cy = rows_y[i // 2]
        d.text((cx, cy), kicker, font=font(SANS_B, 16), fill=red)
        y2 = draw_wrapped(d, cx, cy + 24, head, font(SERIF_B, 21), col_w - 160, ink, leading=26)
        y2 = draw_wrapped(d, cx, y2 + 6, body, font(SERIF, 15), col_w - 160, ink, leading=20)
        illustration(d, (cx + col_w - 140, cy + 24, cx + col_w, cy + 24 + 84), kind)
        d.text((cx, y2 + 8), "Source: " + src, font=font(SANS, 13), fill=grey)
        if i < 2:
            rule(d, cx, cy + 178, col_w, fill=(180, 178, 172), width=1)

    # Also today strip
    rule(d, 32, 856, 960, width=2)
    d.text((32, 866), "ALSO TODAY", font=font(SANS_B, 16), fill=red)

    draw_wrapped(d, 32, 890,
                 "Bolton sentenced to six months in prison (Japan Times / AP)  |  "
                 "Armed men kill at least 30 in villages in central Nigeria (mins.news / AFP)  |  "
                 "At least 23 migrants dead off Tunisia (Horizon)",
                 font(SERIF, 16), 960, ink, leading=21)
    # Markets strip
    rule(d, 32, 940, 960, width=2)
    d.text((32, 952), "MARKETS - CLOSE, 5 DEC 2026",
           font=font(SANS_B, 17), fill=red)
    draw_wrapped(d, 32, 978,
                 "S&P 500  7,297.07  -1.47%    Nasdaq  -2.37%    "
                 "Nikkei 225  -2.70%    Gold  $3,783.30  +0.33%",
                 font(SANS_B, 19), 960, ink, leading=24)
    rule(d, 32, 1010, 960, width=2)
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
