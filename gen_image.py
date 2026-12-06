#!/usr/bin/env python3
"""Draw entry.png for 'Daily Globe - 6 December 2026'.

Deterministic: no randomness, no network, no timestamps. Only PIL
and the DejaVu fonts shipped with the system. Run:
    python3 gen_image.py
which writes entry.png next to this file (1024x1024, PNG).
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = "/usr/share/fonts/truetype/dejavu"

NAVY = (16, 38, 68)
NAVY2 = (24, 52, 88)
PAPER = (250, 247, 238)
CREAM = (238, 232, 216)
INK = (20, 20, 20)
MUTE = (96, 92, 84)
GOLD = (176, 132, 32)
SKY = (126, 178, 214)
SEA = (38, 96, 140)
TEAL = (14, 110, 110)


def F(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def lines(d, text, fnt, width):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def block(d, x, y, text, fnt, width, fill=INK, gap=None):
    step = gap if gap else int(fnt.size * 1.28)
    for ln in lines(d, text, fnt, width):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += step
    return y


def hline(d, x0, y, x1, colour=INK, w=2):
    d.line([(x0, y), (x1, y)], fill=colour, width=w)


def draw_sea_rescue(d, x, y, w, h):
    """Sky, sea, a jet banking away and a small unmanned rescue boat."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 70, y + 18, x + w - 18, y + 70], fill=(250, 226, 140))
    for cx, cy, cw in [(x + 30, y + 26, 90), (x + 150, y + 52, 110), (x + 260, y + 20, 80)]:
        d.ellipse([cx, cy, cx + cw, cy + 22], fill=(240, 244, 248))
        d.ellipse([cx + 20, cy - 10, cx + cw - 20, cy + 14], fill=(240, 244, 248))
    # sea
    d.rectangle([x, y + h * 2 // 3, x + w, y + h], fill=SEA)
    for wy in (y + h * 2 // 3 + 14, y + h * 2 // 3 + 34, y + h - 22):
        for wx in range(x + 8, x + w - 30, 46):
            d.arc([wx, wy, wx + 34, wy + 12], 200, 340, fill=(180, 215, 235), width=3)
    # jet: fuselage + swept wings, banking
    jx, jy = x + w // 2 - 10, y + 66
    d.polygon([(jx - 78, jy + 26), (jx + 60, jy - 6), (jx + 108, jy - 2),
               (jx + 62, jy + 12), (jx + 30, jy + 30), (jx - 30, jy + 44)],
              fill=(52, 62, 74))
    d.polygon([(jx - 20, jy + 8), (jx + 6, jy + 34), (jx - 6, jy + 40)],
              fill=(52, 62, 74))
    d.polygon([(jx + 52, jy - 4), (jx + 76, jy - 26), (jx + 82, jy - 4)],
              fill=(52, 62, 74))
    d.ellipse([jx + 58, jy - 2, jx + 86, jy + 8], fill=(150, 200, 230))
    # parachute + pilot below the jet
    px, py = jx - 96, jy + 66
    d.pieslice([px - 30, py - 26, px + 30, py + 6], 180, 360, fill=(210, 60, 40))
    d.line([(px - 28, py), (px, py + 30)], fill=(90, 40, 30), width=2)
    d.line([(px + 28, py), (px, py + 30)], fill=(90, 40, 30), width=2)
    d.ellipse([px - 7, py + 30, px + 7, py + 44], fill=(40, 40, 40))
    # unmanned rescue boat
    bx, by = x + w - 150, y + h - 52
    d.polygon([(bx, by), (bx + 110, by), (bx + 96, by + 26), (bx + 14, by + 26)],
              fill=(200, 70, 40))
    d.rectangle([bx + 42, by - 18, bx + 66, by], fill=(230, 230, 230))
    d.line([(bx + 54, by - 18), (bx + 54, by - 40)], fill=(60, 60, 60), width=3)
    d.ellipse([bx + 48, by - 46, bx + 60, by - 34], fill=(250, 200, 40))


def small_pic(d, kind, x, y, s):
    """Flat pictogram in a square of side s."""
    if kind == "flame":
        d.polygon([(x + 6, y + s - 6), (x + s // 2 - 8, y + 8),
                   (x + s // 2 + 2, y + s // 2), (x + s // 2 + 12, y + 4),
                   (x + s - 6, y + s - 6)], fill=(224, 96, 20))
        d.polygon([(x + 14, y + s - 6), (x + s // 2, y + s // 2 + 4),
                   (x + s - 14, y + s - 6)], fill=(250, 196, 40))
    elif kind == "mount":
        d.polygon([(x, y + s), (x + s // 2, y + 6), (x + s, y + s)], fill=(122, 102, 78))
        d.polygon([(x + s // 4, y + s), (x + s // 2, y + s // 2),
                   (x + 3 * s // 4, y + s)], fill=(88, 72, 56))
        d.line([(x + s // 2, y + 2), (x + s // 2, y + s // 2)], fill=(70, 58, 44), width=3)
    elif kind == "scales":
        d.line([(x + s // 2, y + 4), (x + s // 2, y + s - 8)], fill=(90, 70, 30), width=4)
        d.line([(x + 4, y + 12), (x + s - 4, y + 12)], fill=(90, 70, 30), width=3)
        d.polygon([(x + 2, y + 12), (x + 20, y + 12), (x + 11, y + 30)], fill=(176, 132, 32))
        d.polygon([(x + s - 20, y + 12), (x + s - 2, y + 12), (x + s - 11, y + 30)],
                  fill=(176, 132, 32))
        d.rectangle([x + 8, y + s - 8, x + s - 8, y + s - 2], fill=(90, 70, 30))
    elif kind == "mic":
        d.polygon([(x + 12, y + s - 4), (x + s - 12, y + s - 4),
                   (x + s - 18, y + 22), (x + 18, y + 22)], fill=NAVY2)
        d.line([(x + s // 2 + 8, y + 18), (x + s // 2 + 14, y + 4)],
               fill=(40, 40, 40), width=3)
        d.ellipse([x + s // 2 + 8, y, x + s // 2 + 20, y + 12], fill=(40, 40, 40))
    elif kind == "coin":
        d.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], fill=(204, 154, 32),
                  outline=(140, 100, 10), width=3)
        d.text((x + s // 2 - 9, y + s // 2 - 15), "B", font=F("DejaVuSans-Bold.ttf", 28),
               fill=(96, 64, 0))
    elif kind == "shield":
        d.polygon([(x + s // 2, y + 2), (x + s - 4, y + 10), (x + s - 4, y + s // 2),
                   (x + s // 2, y + s - 2), (x + 4, y + s // 2), (x + 4, y + 10)],
                  fill=TEAL)
        d.text((x + s // 2 - 11, y + s // 2 - 13), "600k", font=F("DejaVuSans-Bold.ttf", 15),
               fill=(255, 255, 255))
    elif kind == "burst":
        for ang in range(0, 360, 45):
            import math
            r1, r2 = 8, s // 2 - 2
            cx, cy = x + s // 2, y + s // 2
            a = math.radians(ang)
            d.line([(cx + int(r1 * math.cos(a)), cy + int(r1 * math.sin(a))),
                    (cx + int(r2 * math.cos(a)), cy + int(r2 * math.sin(a)))],
                   fill=(200, 60, 30), width=4)
        d.ellipse([x + s // 2 - 9, y + s // 2 - 9, x + s // 2 + 9, y + s // 2 + 9],
                  fill=(200, 60, 30))


def wide_tile(d, x, y, w, h, tag, head, body, pic):
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=(170, 162, 144), width=1)
    small_pic(d, pic, x + 14, y + 14, 46)
    tx, tw = x + 74, w - 88
    d.text((tx, y + 12), tag.upper(), font=F("DejaVuSans-Bold.ttf", 15), fill=TEAL)
    yy = block(d, tx, y + 36, head, F("DejaVuSans-Bold.ttf", 21), tw, gap=24)
    block(d, tx, yy + 2, body, F("DejaVuSans.ttf", 15), tw, fill=(52, 50, 46), gap=19)


def mini_tile(d, x, y, w, h, tag, head, body, pic):
    d.rectangle([x, y, x + w, y + h], outline=(170, 162, 144), width=1)
    small_pic(d, pic, x + 12, y + 12, 40)
    tx, tw = x + 62, w - 74
    d.text((tx, y + 10), tag.upper(), font=F("DejaVuSans-Bold.ttf", 14), fill=TEAL)
    yy = block(d, tx, y + 32, head, F("DejaVuSans-Bold.ttf", 18), tw, gap=21)
    block(d, tx, yy + 2, body, F("DejaVuSans.ttf", 14), tw, fill=(52, 50, 46), gap=18)


def build():
    W, H = 1024, 1024
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 34

    # --- navy masthead band ---
    d.rectangle([0, 0, W, 128], fill=NAVY)
    d.text((W // 2, 16), "DAILY GLOBE", font=F("DejaVuSerif-Bold.ttf", 72),
           fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 96), "SUNDAY, 6 DECEMBER 2026  •  THE WORLD IN ONE PAGE",
           font=F("DejaVuSans-Bold.ttf", 19), fill=(226, 196, 110), anchor="ma")
    d.text((M, 140), "No. 340  •  Price: free to read", font=F("DejaVuSans.ttf", 15), fill=MUTE)
    d.text((W - M, 140), "LONDON  •  NEW YORK  •  SINGAPORE",
           font=F("DejaVuSans.ttf", 15), fill=MUTE, anchor="ra")
    hline(d, M, 166, W - M, NAVY, 3)

    # --- lead story: text left, picture right ---
    ly, lh = 182, 252
    tx, tw = M, 520
    d.text((tx, ly), "STRAIT OF HORMUZ", font=F("DejaVuSans-Bold.ttf", 18), fill=TEAL)
    yy = block(d, tx, ly + 28, "US F-16 shot down near Hormuz; pilot rescued",
               F("DejaVuSans-Bold.ttf", 40), tw, gap=46)
    block(d, tx, yy + 6,
          "A US F-16 is downed near the Strait of Hormuz. Its pilot "
          "ejects and is rescued by an unmanned boat.",
          F("DejaVuSans.ttf", 19), tw, fill=(52, 50, 46), gap=25)
    d.text((tx, ly + lh - 26), "LEAD STORY  •  US NAVY CONFIRMS RESCUE",
           font=F("DejaVuSans-Bold.ttf", 15), fill=GOLD)
    px = M + tw + 22
    draw_sea_rescue(d, px, ly, W - M - px, lh)

    # --- two wide tiles side by side ---
    ty = ly + lh + 14
    tw2 = (W - 2 * M - 14) // 2
    th = 150
    wide_tile(d, M, ty, tw2, th, "China — Fujian",
              "Tunnel fire kills 26 on expressway",
              "A blaze in the Jikeng tunnel on the Shenyang\u2013Haikou "
              "expressway traps vehicles in smoke; 26 people are dead.",
              "flame")
    wide_tile(d, M + tw2 + 14, ty, tw2, th, "Pakistan — Balochistan",
              "Gold mine attack kills 8, hostages seized",
              "Gunmen storm a Barrick gold mine; an Australian and a "
              "South African are among the dead.",
              "mount")
    ty += th + 10
    wide_tile(d, M, ty, tw2, th, "United States",
              "Fort Hood gunman executed",
              "Nidal Hasan is executed by firing squad for the 2009 "
              "shooting at Fort Hood, Texas.",
              "scales")
    wide_tile(d, M + tw2 + 14, ty, tw2, th, "White House",
              "Waltz named press secretary",
              "Trump names Mike Waltz as White House press secretary; "
              "he takes up the post on 1 January 2027.",
              "mic")

    # --- bottom row: three mini tiles ---
    by = ty + th + 10
    bw = (W - 2 * M - 2 * 12) // 3
    bh = 132
    mini_tile(d, M, by, bw, bh, "Markets",
              "Bitcoin below $41,000",
              "The price has halved in a month as the sell-off deepens.",
              "coin")
    mini_tile(d, M + bw + 12, by, bw, bh, "Ukraine war",
              "600,000 Russian troops killed",
              "The UK spy chief puts Russian dead in Ukraine above "
              "600,000.",
              "shield")
    mini_tile(d, M + 2 * (bw + 12), by, bw, bh, "Yemen",
              "Coalition strikes Houthis",
              "Saudi-led jets strike Houthi targets; the Houthis "
              "threaten Riyadh and Jeddah.",
              "burst")

    # --- footer ---
    fy = by + bh + 10
    hline(d, M, fy, W - M, NAVY, 3)
    d.text((M, fy + 10), "ALSO ON 6 DECEMBER 2026",
           font=F("DejaVuSans-Bold.ttf", 16), fill=TEAL)
    block(d, M, fy + 36,
          "Henna is recognised by UNESCO as Intangible Cultural Heritage  •  "
          "Indonesia lines up a $194B investment pipeline in Bali  •  "
          "Gukesh draws his eighth game against Sindarov.",
          F("DejaVuSans.ttf", 15), W - 2 * M, fill=(52, 50, 46), gap=20)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
