#!/usr/bin/env python3
"""Draw the front page for news-image-20261204 (Pillow, DejaVu fonts).

Layout (1024x1024): navy masthead, lead story (Kim Jong Un's state
visit to China), two rows of three news panels, wire ticker at the
bottom. All text is drawn from the day's reported news of Friday
4 December 2026; nothing is invented beyond the reported facts.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (20, 20, 20)
NAVY = (18, 33, 61)
NAVY2 = (28, 48, 88)
RED = (178, 34, 34)
GOLD = (198, 154, 52)
GREY = (90, 86, 76)
PANEL = (255, 253, 246)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)         # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)     # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)           # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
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


def rule(draw, x0, x1, y, w=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead -------------------------------------------------------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((W // 2, 16), "THE WORLD IN ONE DAY", font=SERIF_B(54),
       fill=(255, 255, 255), anchor="ma")
d.text((W // 2, 82), "FRIDAY, 4 DECEMBER 2026",
       font=SANS_B(24), fill=GOLD, anchor="ma")
rule(d, 0, W, 118, 4, GOLD)

# ---- Lead story: Kim in Beijing -------------------------------------
LX, LY, LW = 28, 138, 968
# illustration: armoured train crossing a bridge under a red sun
IX, IY, IW, IH = LX, LY + 8, 430, 300
d.rectangle([IX, IY, IX + IW, IY + IH], fill=(226, 232, 240))
d.ellipse([IX + 300, IY + 18, IX + 390, IY + 108], fill=(214, 74, 52))
# skyline
for bx, bw, bh in [(20, 46, 90), (80, 40, 130), (134, 52, 70),
                   (200, 44, 150), (258, 48, 100), (320, 44, 130)]:
    d.rectangle([IX + bx, IY + IH - 96 - bh, IX + bx + bw,
                 IY + IH - 96], fill=NAVY2)
d.rectangle([IX, IY + IH - 96, IX + IW, IY + IH - 88], fill=(120, 96, 60))
# train
ty = IY + IH - 86
d.rectangle([IX + 30, ty, IX + IW - 30, ty + 52], fill=(178, 34, 34))
d.rectangle([IX + 30, ty, IX + IW - 30, ty + 12], fill=(120, 20, 20))
for wx in range(IX + 50, IX + IW - 50, 44):
    d.rectangle([wx, ty + 20, wx + 26, ty + 40], fill=(255, 240, 200))
for cx in (IX + 70, IX + 200, IX + 330):
    d.ellipse([cx, ty + 52, cx + 18, ty + 70], fill=INK)
d.line([(IX, ty + 70), (IX + IW, ty + 70)], fill=INK, width=4)

TX = LX + IW + 26
d.text((TX, LY), "CHINA  ·  STATE VISIT", font=SANS_B(20), fill=RED)
d.text((TX, LY + 30), "KIM IN", font=SERIF_B(66), fill=INK)
d.text((TX, LY + 104), "BEIJING", font=SERIF_B(66), fill=INK)
sub = ("Kim Jong Un arrives by armoured train for his first state "
       "visit to China and meets President Xi Jinping in Beijing.")
y = text_block(d, TX, LY + 192, wrap(d, sub, SANS(23), 512),
               SANS(23), INK, 30)
d.text((TX, LY + 292), "A rare state visit, in person.",
       font=SERIF(19), fill=GREY)
rule(d, LX, LX + LW, 478, 2)

# ---- Panel rows ------------------------------------------------------
def panel(x, y, w, h, kicker, headline, body, draw_icon):
    d.rectangle([x, y, x + w, y + h], fill=PANEL, outline=(200, 192, 170),
                width=2)
    d.text((x + 14, y + 10), kicker, font=SANS_B(16), fill=RED)
    draw_icon(x + w - 42, y + 8)
    hl = wrap(d, headline, SERIF_B(25), w - 28)
    yy = text_block(d, x + 14, y + 36, hl, SERIF_B(25), INK, 30)
    by = y + h - 78
    text_block(d, x + 14, by, wrap(d, body, SANS(17), w - 28),
               SANS(17), INK, 22)


def icon_kyiv(ix, iy):
    d.polygon([(ix + 13, iy + 26), (ix + 13, iy + 10),
               (ix + 20, iy + 2), (ix + 27, iy + 10),
               (ix + 27, iy + 26)], fill=(240, 90, 30))
    d.rectangle([ix + 8, iy + 26, ix + 32, iy + 30], fill=(240, 90, 30))


def icon_nino(ix, iy):
    d.ellipse([ix + 6, iy + 6, ix + 26, iy + 26], fill=(240, 160, 40))
    for ang in range(0, 360, 45):
        import math
        r1, r2 = 16, 21
        cx, cy = ix + 16, iy + 16
        x1 = cx + r1 * math.cos(math.radians(ang))
        y1 = cy + r1 * math.sin(math.radians(ang))
        x2 = cx + r2 * math.cos(math.radians(ang))
        y2 = cy + r2 * math.sin(math.radians(ang))
        d.line([(x1, y1), (x2, y2)], fill=(240, 160, 40), width=3)


def icon_maths(ix, iy):
    d.text((ix + 16, iy - 2), "ζ", font=SERIF_B(34), fill=NAVY, anchor="ma")


def icon_india(ix, iy):
    d.pieslice([ix + 2, iy + 2, ix + 30, iy + 30], 180, 360, fill=NAVY2)
    d.rectangle([ix + 2, iy + 16, ix + 30, iy + 20], fill=NAVY2)


def icon_sudan(ix, iy):
    d.ellipse([ix + 4, iy + 2, ix + 20, iy + 18], fill=(240, 190, 80))
    d.arc([ix + 2, iy + 12, ix + 30, iy + 30], 200, 340,
          fill=(198, 154, 52), width=4)


def icon_gaza(ix, iy):
    d.ellipse([ix + 2, iy + 4, ix + 20, iy + 18], fill=(120, 135, 160))
    d.ellipse([ix + 14, iy + 2, ix + 30, iy + 16], fill=(150, 160, 180))
    for rx in (10, 20):
        d.line([(ix + rx, iy + 22), (ix + rx - 3, iy + 30)],
               fill=(60, 110, 190), width=3)


COLS = [28, 358, 688]
CW = 308
panel(COLS[0], 490, CW, 200, "UKRAINE  ·  WAR", "KYIV HIT AGAIN",
      "Russia strikes Ukraine for a third straight day; an opera house "
      "is damaged, at least 10 civilians killed.", icon_kyiv)
panel(COLS[1], 490, CW, 200, "CLIMATE  ·  RECORD", "STRONGEST EL NIÑO EVER",
      "The UN says the strongest El Niño ever recorded is set to peak "
      "in December–January.", icon_nino)
panel(COLS[2], 490, CW, 200, "SCIENCE  ·  AI", "A MACHINE PROVES RIEMANN?",
      "An AI-assisted proof of the Riemann Hypothesis has the Clay "
      "Institute weighing its $1M prize.", icon_maths)

panel(COLS[0], 706, CW, 180, "INDIA  ·  PARLIAMENT", "WOMEN'S BILL PASSES",
      "India's Parliament clears the women's reservation and "
      "delimitation bills.", icon_india)
panel(COLS[1], 706, CW, 180, "SUDAN  ·  DIPLOMACY", "UAE QUITS SUDAN QUAD",
      "The Emirates leaves the international group working on the "
      "Sudan conflict.", icon_sudan)
panel(COLS[2], 706, CW, 180, "GAZA  ·  WINTER", "RAINS FLOOD GAZA CAMPS",
      "Heavy winter rain floods displacement camps and damages "
      "shelters in Gaza.", icon_gaza)

# ---- Ticker -----------------------------------------------------------
d.rectangle([0, 906, W, H], fill=NAVY)
d.text((28, 922), "ALSO TODAY", font=SANS_B(20), fill=GOLD)
tick = ("Chess: Gukesh draws Game 7 vs Sindarov  ·  Turkey quake M5.5 "
        "in Çorum  ·  Nvidia chief Jensen Huang grilled by the US Senate  ·  "
        "Nepal flood toll reaches 5,366  ·  Mexico quake M6.8 felt in the capital")
lines = wrap(d, tick, SANS(19), W - 56)
text_block(d, 28, 950, lines, SANS(19), (255, 255, 255), 24)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "assets", "entry.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out, "PNG", optimize=True)
print(f"wrote {out}: {os.path.getsize(out)} bytes")
