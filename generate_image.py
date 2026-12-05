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
    """Small flat drawn scene per story, scaled to fit its box."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0

    def px(fx, fy):
        return (x0 + fx * w, y0 + fy * h)

    def poly(points, fill):
        draw.polygon([px(a, b) for a, b in points], fill=fill)

    def rect(fx0, fy0, fx1, fy1, fill):
        draw.rectangle([px(fx0, fy0), px(fx1, fy1)], fill=fill)

    draw.rectangle(box, fill=(232, 234, 238), outline=(120, 120, 120), width=2)
    if kind == "tunnel":
        rect(0, 0.45, 1, 1, (60, 60, 66))
        draw.pieslice([px(0.2, 0.05), px(0.8, 1.05)], 180, 360, fill=(90, 90, 96))
        poly([(0.35, 1), (0.45, 0.35), (0.55, 1)], (214, 90, 30))
        poly([(0.55, 1), (0.68, 0.25), (0.8, 1)], (230, 140, 40))
        rect(0.1, 0.85, 0.9, 0.92, (240, 200, 60))
    elif kind == "jet":
        poly([(0.05, 0.65), (0.5, 0.45), (0.95, 0.55), (0.5, 0.7)], (70, 90, 130))
        poly([(0.42, 0.45), (0.52, 0.15), (0.58, 0.45)], (70, 90, 130))
        draw.ellipse([px(0.82, 0.5), px(0.9, 0.6)], fill=(200, 220, 240))
        for i, fx in enumerate((0.1, 0.4, 0.65)):
            draw.ellipse([px(fx, 0.15 + i * 0.07), px(fx + 0.18, 0.3 + i * 0.07)],
                         outline=(150, 170, 200), width=3)
    elif kind == "city":
        for bx, bh in ((0.05, 0.55), (0.28, 0.75), (0.5, 0.4), (0.68, 0.65), (0.85, 0.5)):
            rect(bx, 1 - bh, bx + 0.14, 1, (90, 100, 120))
        poly([(0.45, 0.2), (0.58, 0.45), (0.32, 0.45)], (214, 90, 30))
        draw.ellipse([px(0.78, 0.12), px(0.92, 0.32)], fill=(230, 140, 40))
    elif kind == "mine":
        poly([(0.05, 1), (0.35, 0.2), (0.65, 1)], (150, 120, 80))
        poly([(0.4, 1), (0.62, 0.35), (0.9, 1)], (120, 95, 60))
        rect(0.3, 0.45, 0.42, 0.65, (60, 60, 66))
    elif kind == "atom":
        cx, cy = 0.5, 0.5
        draw.ellipse([px(cx - 0.07, cy - 0.12), px(cx + 0.07, cy + 0.12)], fill=(214, 90, 30))
        for ang in (0, 60, 120):
            draw.arc([px(cx - 0.38, cy - 0.28), px(cx + 0.38, cy + 0.28)],
                     ang, ang + 180, fill=(70, 90, 130), width=4)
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
    d.text((668, 408), "A highway tunnel in Fujian, China.",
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
