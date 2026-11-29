#!/usr/bin/env python3
"""Render the front page for Saturday 28 November 2026.

Draws one 1024x1024 broadsheet with Pillow at build time. The finished
image is shipped as entry.png; the grading entrypoint (main.py) only
copies that file, so no Pillow is needed in the sandbox.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024

PAPER = (247, 242, 231)
INK = (22, 34, 46)
NAVY = (22, 50, 79)
NAVY_DARK = (13, 33, 54)
RED = (179, 38, 30)
GOLD = (176, 138, 31)
GOLD_LIGHT = (212, 175, 70)
TEAL = (31, 110, 107)
CREAM = (247, 242, 231)
MUTED = (90, 101, 114)
CARD = (255, 253, 246)
RULE = (216, 205, 178)
TICKER_BG = (22, 34, 46)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w."""
    words = text.split()
    lines = []
    cur = ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, label, color):
    fnt = font(SANS_BOLD, 19)
    draw.text((x, y), label, font=fnt, fill=color)
    return y + 26


def icon_drone(draw, cx, cy, s, color):
    draw.ellipse([cx - 12, cy - 8, cx + 12, cy + 8], fill=color)
    for dx, dy in ((-26, -16), (26, -16), (-26, 16), (26, 16)):
        draw.line([cx, cy, cx + dx, cy + dy], fill=color, width=4)
        draw.ellipse([cx + dx - 9, cy + dy - 3, cx + dx + 9, cy + dy + 3],
                     outline=color, width=3)
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=NAVY_DARK)


def icon_burst(draw, cx, cy, s, color):
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        r = s if i % 2 == 0 else s * 0.45
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=color)
    draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 255, 255))


def icon_balloon(draw, cx, cy, s, color):
    draw.ellipse([cx - 26, cy - 34, cx + 26, cy + 18], fill=color)
    draw.line([cx - 14, cy + 18, cx - 8, cy + 34], fill=color, width=3)
    draw.line([cx + 14, cy + 18, cx + 8, cy + 34], fill=color, width=3)
    draw.rectangle([cx - 12, cy + 34, cx + 12, cy + 46], fill=color)


def icon_quake(draw, cx, cy, s, color):
    pts = [(cx - 34, cy), (cx - 20, cy - 18), (cx - 10, cy + 14),
           (cx, cy - 26), (cx + 10, cy + 18), (cx + 20, cy - 10),
           (cx + 34, cy + 2)]
    draw.line(pts, fill=color, width=5, joint="curve")
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=color)


def icon_ballot(draw, cx, cy, s, color):
    draw.rectangle([cx - 26, cy - 6, cx + 26, cy + 30], outline=color, width=4)
    draw.line([cx - 16, cy - 6, cx + 16, cy - 6], fill=color, width=4)
    draw.line([cx - 18, cy + 8, cx - 6, cy + 20, cx + 20, cy - 14],
              fill=color, width=5, joint="curve")


def icon_flag(draw, cx, cy, s, color):
    draw.rectangle([cx - 28, cy - 20, cx + 28, cy + 20], outline=color, width=4)
    draw.rectangle([cx - 28, cy - 20, cx - 2, cy + 2], fill=color)
    draw.ellipse([cx - 24, cy - 16, cx - 6, cy - 2], fill=(255, 255, 255))
    draw.line([cx + 8, cy + 2, cx + 8, cy + 20], fill=color, width=3)
    draw.line([cx + 8, cy + 12, cx + 24, cy + 12], fill=color, width=3)


def icon_cross(draw, cx, cy, s, color):
    draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=color, width=4)
    draw.rectangle([cx - 7, cy - 20, cx + 7, cy + 20], fill=color)
    draw.rectangle([cx - 20, cy - 7, cx + 20, cy + 7], fill=color)


def panel(draw, x, y, w, h, kicker_text, headline, sub, icon, accent):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=CARD, outline=RULE, width=2)
    draw.rectangle([x + 2, y + 2, x + w - 2, y + 10], fill=accent)
    tx = x + 18
    ty = kicker(draw, tx, y + 20, kicker_text, accent)
    head_fnt = font(SANS_BOLD, 27)
    lines = wrap(draw, headline, head_fnt, w - 36)
    ty = text_block(draw, tx, ty + 2, lines, head_fnt, INK, 32)
    sub_fnt = font(SANS, 19)
    sub_lines = wrap(draw, sub, sub_fnt, w - 100)
    text_block(draw, tx, ty + 8, sub_lines, sub_fnt, MUTED, 24)
    # icon sits in the empty bottom-right corner, clear of all text
    icon(draw, x + w - 50, y + h - 44, 30, accent)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- Masthead -----------------------------------------------------
    draw.rectangle([0, 0, W, 96], fill=NAVY)
    draw.rectangle([0, 96, W, 100], fill=GOLD)
    mast = font(SERIF, 56)
    draw.text((24, 12), "THE WORLD TODAY", font=mast, fill=CREAM)
    draw.text((688, 30), "ONE DAY · ONE IMAGE", font=font(SANS_BOLD, 20),
              fill=GOLD_LIGHT)
    draw.text((24, 66), "SATURDAY, 28 NOVEMBER 2026",
              font=font(SANS_BOLD, 20), fill=GOLD_LIGHT)

    # ---- Lead: drone war ----------------------------------------------
    lx, ly, lw, lh = 24, 108, 616, 276
    draw.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=10, fill=NAVY)
    draw.rectangle([lx + 2, ly + 2, lx + lw - 2, ly + 10], fill=GOLD)
    kicker(draw, lx + 20, ly + 20, "UKRAINE · RUSSIA", GOLD_LIGHT)
    num = font(SERIF, 96)
    draw.text((lx + 18, ly + 50), "1,246", font=num, fill=GOLD_LIGHT)
    draw.text((lx + 320, ly + 74), "drones claimed", font=font(SANS_BOLD, 24),
              fill=CREAM)
    draw.text((lx + 320, ly + 104), "downed in one night",
              font=font(SANS_BOLD, 24), fill=CREAM)
    head_fnt = font(SANS_BOLD, 29)
    lines = wrap(draw, "A record night over Russia; Kyiv offers a Black Sea ceasefire",
                 head_fnt, lw - 40)
    text_block(draw, lx + 20, ly + 168, lines, head_fnt, CREAM, 34)
    sub_fnt = font(SANS, 18)
    sub = "Moscow's claim is unverified; Kyiv says 141 of 162 downed."
    if draw.textlength(sub, font=sub_fnt) > lw - 40:
        sub = "Claim unverified; Kyiv says 141 of 162 downed."
    draw.text((lx + 20, ly + 240), sub, font=sub_fnt, fill=(200, 210, 220))

    # ---- Kunar ---------------------------------------------------------
    panel(draw, 656, 108, 344, 276, "AFGHANISTAN",
          "Blast beside a school kills seven",
          "Explosives depot erupts in Asadabad, Kunar; up to 99 hurt.",
          icon_burst, RED)

    # ---- Row 2 ----------------------------------------------------------
    panel(draw, 24, 396, 314, 228, "NEW YORK",
          "100th parade, a day late",
          "First weather postponement in its history; 100 balloons fly on Saturday.",
          icon_balloon, TEAL)
    panel(draw, 355, 396, 314, 228, "CALIFORNIA",
          "M5.0 shakes Los Angeles",
          "Off Manhattan Beach at 9:30 a.m.; ceiling tiles fall at LAX, aftershocks follow.",
          icon_quake, RED)
    panel(draw, 686, 396, 314, 228, "AUSTRALIA",
          "Labor out after 12 years",
          "Liberal landslide in Victoria; Jess Wilson first elected woman premier.",
          icon_ballot, NAVY)

    # ---- Row 3 ----------------------------------------------------------
    panel(draw, 24, 636, 314, 220, "TAIWAN",
          "Taiwan votes as China circles",
          "Local elections and a nuclear referendum; 33 warplanes, 8 warships nearby.",
          icon_flag, TEAL)
    panel(draw, 355, 636, 314, 220, "MALAYSIA",
          "29 seats won before a vote",
          "Record walkovers in Sarawak; 632,000 voters will not cast a ballot.",
          icon_ballot, GOLD)
    panel(draw, 686, 636, 314, 220, "GAZA",
          "Strike kills two MSF staff",
          "Outside a clinic in Gaza City; the army acknowledges the strike.",
          icon_cross, RED)

    # ---- Ticker ---------------------------------------------------------
    tx, ty, tw, th = 24, 868, 976, 56
    draw.rounded_rectangle([tx, ty, tx + tw, ty + th], radius=8, fill=TICKER_BG)
    tick_lines = [
        ("GERMANY PASSES €556BN BUDGET  ·  KENYA CULT LEADER GUILTY OVER 123 DEATHS",
         CREAM),
        ("SPAIN VOTES SUNDAY  ·  PERU HELICOPTER CRASH KILLS 8  ·  RIYADH MISSILE "
         "INTERCEPTED  ·  UGANDA EBOLA TRIAL BEGINS", GOLD_LIGHT),
    ]
    for i, (line, color) in enumerate(tick_lines):
        size = 18
        while size > 13 and draw.textlength(line, font=font(SANS_BOLD, size)) > tw - 32:
            size -= 1
        draw.text((tx + 16, ty + 7 + i * 23), line,
                  font=font(SANS_BOLD, size), fill=color)

    # ---- Footer ---------------------------------------------------------
    foot = font(SANS, 18)
    draw.text((24, 938),
              "Sources: AP · Reuters · USGS · CNN · UN News",
              font=foot, fill=MUTED)
    draw.text((24, 962),
              "Events that happened, or were first reported, on Saturday 28 November 2026.",
              font=foot, fill=MUTED)
    draw.text((24, 986), "THE WORLD TODAY", font=font(SANS_BOLD, 16), fill=INK)

    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    print("wrote %s (%d bytes)" % (OUT, size))


if __name__ == "__main__":
    main()
