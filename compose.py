#!/usr/bin/env python3
"""Front page renderer for the news-image-20261206 entry.

Builds a 1024x1024 broadsheet for Sunday 6 December 2026 with flat PIL
artwork: a tracked masthead, a lead story on the Fort Hood firing-squad
execution with a flag-at-dawn illustration, a 2x2 grid of illustrated
stories (Reko Diq mine attack, Saudi-Houthi escalation, Fujian tunnel
fire, MI6's 600,000 Russian dead), and an ALSO footer strip (Gaza winter
storms, China satellite-intercept test).

Every headline is a fact checked against Reuters / AP / CNN / WSJ / Xinhua
on 6 Dec 2026 (~09:40 WIB); research notes live in research.md beside
this file.

Usage:  python3 compose.py   ->   writes entry.png beside this file.
"""

import math

from PIL import Image, ImageDraw, ImageFont

# --- canvas -----------------------------------------------------------------
SIZE = (1024, 1024)
BG = (250, 246, 238)
PAPER = (252, 250, 244)
INK = (18, 18, 18)
CRIMSON = (178, 34, 28)
NAVY = (22, 34, 62)
STONE = (96, 96, 96)
RULE = (60, 60, 60)
EDGE = 36

FONTS = {
    "serif_b": "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "serif": "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    "serif_i": "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
    "sans_b": "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
}
FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(key, size):
    try:
        return ImageFont.truetype(FONTS[key], size)
    except OSError:
        return ImageFont.truetype(FALLBACK, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to lines that fit inside width pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def tracked(draw, cx, y, text, fnt, fill, gap=5):
    """Draw text centred on cx with gap px between letters."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + gap * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + gap
    return total


def shrink_to_fit(draw, text, key, size, width):
    """Largest font size <= size whose text fits width."""
    while size > 10:
        fnt = font(key, size)
        if draw.textlength(text, font=fnt) <= width:
            return fnt
        size -= 2
    return font(key, 10)


# --- illustration painters (each draws on its own tile) -----------------------

def paint_forthood(d, w, h):
    """US flag at half-mast over a base silhouette at dawn."""
    sky = (232, 196, 158)
    d.rectangle([0, 0, w, h], fill=sky)
    # low sun on the LEFT, clear of the flag
    d.ellipse([w * 0.05, h * 0.10, w * 0.19, h * 0.36], fill=(198, 74, 52))
    # base buildings silhouette
    d.rectangle([0, h * 0.66, w, h], fill=(52, 56, 62))
    d.rectangle([w * 0.06, h * 0.52, w * 0.20, h * 0.66], fill=(44, 48, 54))
    d.rectangle([w * 0.78, h * 0.56, w * 0.94, h * 0.66], fill=(44, 48, 54))
    # flagpole + flag at half-mast
    px = w * 0.46
    d.rectangle([px, h * 0.10, px + 5, h * 0.66], fill=(30, 30, 30))
    d.ellipse([px - 4, h * 0.07, px + 9, h * 0.12], fill=(214, 178, 60))
    fx0, fy0 = px + 5, h * 0.16
    fw, fh = w * 0.30, h * 0.20
    # stripes
    for i in range(7):
        col = (178, 34, 28) if i % 2 == 0 else (240, 240, 232)
        d.rectangle([fx0, fy0 + i * fh / 7, fx0 + fw, fy0 + (i + 1) * fh / 7],
                    fill=col)
    # canton
    d.rectangle([fx0, fy0, fx0 + fw * 0.42, fy0 + fh * 4 / 7], fill=(22, 34, 62))
    for r in range(3):
        for c in range(4):
            sx = fx0 + 8 + c * (fw * 0.42 - 12) / 3
            sy = fy0 + 6 + r * (fh * 4 / 7 - 10) / 2
            d.ellipse([sx, sy, sx + 3, sy + 3], fill=(240, 240, 232))
    # ground line
    d.rectangle([0, h * 0.94, w, h], fill=(38, 40, 44))


def paint_reko(d, w, h):
    """Desert mountains, mine headframe, harsh sun."""
    d.rectangle([0, 0, w, h], fill=(238, 214, 170))
    d.ellipse([w * 0.74, h * 0.06, w * 0.90, h * 0.30], fill=(240, 200, 90))
    d.polygon([(0, h * 0.58), (w * 0.24, h * 0.26), (w * 0.46, h * 0.58)],
              fill=(150, 104, 66))
    d.polygon([(w * 0.34, h * 0.58), (w * 0.60, h * 0.20), (w * 0.88, h * 0.58)],
              fill=(120, 80, 52))
    d.rectangle([0, h * 0.58, w, h], fill=(96, 66, 44))
    # headframe tower
    tx = w * 0.62
    d.polygon([(tx, h * 0.30), (tx + 46, h * 0.30), (tx + 34, h * 0.58),
               (tx + 12, h * 0.58)], fill=(52, 52, 52))
    d.ellipse([tx + 14, h * 0.30, tx + 32, h * 0.40], fill=(52, 52, 52))
    d.rectangle([tx + 21, h * 0.40, tx + 25, h * 0.58], fill=(52, 52, 52))
    # conveyor line
    d.line([(tx, h * 0.58), (w * 0.06, h * 0.78)], fill=(52, 52, 52), width=6)
    # small trucks
    for bx in (w * 0.10, w * 0.30):
        d.rectangle([bx, h * 0.78, bx + 44, h * 0.88], fill=(214, 178, 60))
        d.rectangle([bx + 30, h * 0.70, bx + 44, h * 0.78], fill=(214, 178, 60))


def paint_houthi(d, w, h):
    """Night sky, missile trail arcing over a city skyline, interceptor burst."""
    d.rectangle([0, 0, w, h], fill=(14, 20, 38))
    for sx, sy in ((24, 18), (80, 30), (150, 14), (220, 26), (290, 16),
                   (360, 28), (420, 18), (60, 52), (330, 48)):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(240, 240, 220))
    # city skyline
    for i, (bx, bw, bh) in enumerate(((0.02, 0.14, 0.30), (0.18, 0.10, 0.42),
                                      (0.30, 0.16, 0.24), (0.48, 0.12, 0.48),
                                      (0.62, 0.14, 0.34), (0.78, 0.10, 0.40),
                                      (0.90, 0.10, 0.26))):
        x0 = w * bx
        d.rectangle([x0, h * (0.98 - bh), x0 + w * bw, h * 0.98],
                    fill=(40, 48, 72))
        for wy in range(3):
            d.rectangle([x0 + 6, h * (0.98 - bh) + 8 + wy * 16,
                         x0 + 16, h * (0.98 - bh) + 18 + wy * 16],
                        fill=(240, 214, 120))
    # tall tower (Riyadh landmark silhouette)
    d.rectangle([w * 0.48, h * 0.34, w * 0.60, h * 0.98], fill=(52, 60, 88))
    d.polygon([(w * 0.48, h * 0.34), (w * 0.54, h * 0.22),
               (w * 0.60, h * 0.34)], fill=(52, 60, 88))
    # missile arc + burst
    d.arc([w * 0.05, -h * 0.55, w * 0.95, h * 0.75], 200, 340,
          fill=(244, 176, 44), width=5)
    cx, cy = w * 0.80, h * 0.30
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        r = 34 if i % 2 == 0 else 14
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=(244, 176, 44))
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(255, 236, 160))


def paint_tunnel(d, w, h):
    """Tunnel mouth at night, smoke plume rising from the bore."""
    d.rectangle([0, 0, w, h], fill=(28, 28, 34))
    # tunnel bore: dark arch with a visible rim
    d.pieslice([w * 0.08, h * 0.10, w * 0.92, h * 1.05], 180, 360,
               fill=(58, 58, 66))
    d.pieslice([w * 0.16, h * 0.20, w * 0.84, h * 0.95], 180, 360,
               fill=(12, 12, 16))
    d.arc([w * 0.16, h * 0.20, w * 0.84, h * 0.95], 180, 360,
          fill=(150, 150, 158), width=4)
    # smoke plume rising from the bore mouth, small overlapping puffs
    for cx, cy, r in ((w * 0.50, h * 0.52, 14), (w * 0.44, h * 0.40, 18),
                      (w * 0.56, h * 0.38, 16), (w * 0.50, h * 0.24, 20),
                      (w * 0.40, h * 0.26, 13), (w * 0.60, h * 0.22, 13)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(140, 138, 132))
    # road + vehicles at the bore mouth
    d.rectangle([0, h * 0.78, w, h], fill=(44, 44, 50))
    d.rectangle([w * 0.12, h * 0.80, w * 0.30, h * 0.90], fill=(120, 40, 32))
    d.rectangle([w * 0.30, h * 0.82, w * 0.36, h * 0.90], fill=(90, 30, 26))
    d.rectangle([w * 0.60, h * 0.82, w * 0.84, h * 0.91], fill=(90, 100, 120))
    # headlights
    for hx in (w * 0.62, w * 0.80):
        d.ellipse([hx, h * 0.87, hx + 8, h * 0.91], fill=(255, 240, 170))
    # warning triangle
    d.polygon([(w * 0.45, h * 0.78), (w * 0.51, h * 0.90),
               (w * 0.39, h * 0.90)], fill=(244, 176, 44))


def paint_mi6(d, w, h):
    """Dark panel: huge 600,000 on top, small rising chart below, clear gap."""
    d.rectangle([0, 0, w, h], fill=(22, 34, 62))
    num = "600,000"
    nf = shrink_to_fit(d, num, "sans_b", 40, w - 24)
    d.text(((w - d.textlength(num, font=nf)) // 2, 2), num,
           font=nf, fill=(255, 236, 160))
    # chart kept in the bottom strip so the line never touches the number
    base = h * 0.95
    for i, bh in enumerate((8, 12, 10, 17, 15, 24)):
        x0 = w * (0.07 + i * 0.15)
        d.rectangle([x0, base - bh, x0 + 40, base], fill=(120, 140, 180))
    d.line([(w * 0.05, base - 6), (w * 0.28, base - 15),
            (w * 0.50, base - 13), (w * 0.74, base - 26), (w * 0.93, base - 30)],
           fill=(244, 176, 44), width=4)
    d.polygon([(w * 0.93, base - 30), (w * 0.89, base - 22),
               (w * 0.98, base - 23)], fill=(244, 176, 44))


def framed(painter, w, h):
    img = Image.new("RGB", (w, h))
    dr = ImageDraw.Draw(img)
    painter(dr, w, h)
    dr.rectangle([0, 0, w - 1, h - 1], outline=INK, width=2)
    return img


# --- page -------------------------------------------------------------------

def build():
    img = Image.new("RGB", SIZE, BG)
    d = ImageDraw.Draw(img)

    # masthead
    tracked(d, SIZE[0] // 2, 16, "THE WORLD IN ONE DAY",
            font("serif_b", 56), INK, gap=4)
    d.line([(EDGE, 94), (SIZE[0] - EDGE, 94)], fill=INK, width=3)
    d.line([(EDGE, 100), (SIZE[0] - EDGE, 100)], fill=INK, width=1)
    date_f = font("sans_b", 25)
    d.text((EDGE, 108), "SUNDAY", font=date_f, fill=INK)
    d.text((SIZE[0] - EDGE - d.textlength("6 DECEMBER 2026", font=date_f), 108),
           "6 DECEMBER 2026", font=date_f, fill=CRIMSON)
    d.text((SIZE[0] // 2 - d.textlength("PRICE: ONE DAY'S NEWS", font("sans", 19)) // 2,
            110), "PRICE: ONE DAY'S NEWS", font=font("sans", 19), fill=STONE)
    d.line([(EDGE, 144), (SIZE[0] - EDGE, 144)], fill=INK, width=3)

    # ---- lead: Fort Hood ---------------------------------------------------
    y = 156
    lead_w = SIZE[0] - 2 * EDGE
    lead_img_h = 180
    img.paste(framed(paint_forthood, lead_w, lead_img_h), (EDGE, y))
    y += lead_img_h + 10
    kicker = font("sans_b", 21)
    d.text((EDGE, y), "UNITED STATES  •  FIRST MILITARY EXECUTION IN 65 YEARS",
           font=kicker, fill=CRIMSON)
    y += 28
    head_f = shrink_to_fit(d, "EXECUTED BY FIRING SQUAD",
                           "serif_b", 52, lead_w)
    d.text((EDGE, y), "EXECUTED BY FIRING SQUAD", font=head_f, fill=INK)
    y += 58
    deck_f = font("serif", 25)
    deck = ("Nidal Hasan, who killed 13 people in the 2009 Fort Hood attack, "
            "was shot by a 14-soldier firing squad on Saturday and pronounced "
            "dead at 1:17 p.m. — the first U.S. firing squad since 1945.")
    for line in wrap(d, deck, deck_f, lead_w):
        d.text((EDGE, y), line, font=deck_f, fill=INK)
        y += 30
    y += 4
    d.text((EDGE, y), "Trump approved the sentence in October. — WSJ / CNN / AP",
           font=font("serif_i", 20), fill=STONE)
    y += 28
    d.line([(EDGE, y), (SIZE[0] - EDGE, y)], fill=RULE, width=2)
    y += 10

    # ---- 2x2 grid ----------------------------------------------------------
    cell_w = (SIZE[0] - 2 * EDGE - 20) // 2
    cell_h = 178
    img_h = 84
    stories = [
        (paint_reko, "PAKISTAN", "8 HOSTAGES KILLED AT REKO DIQ MINE",
         "Militants seized the Barrick copper-gold camp; 950 were rescued "
         "and all seven gunmen were killed."),
        (paint_houthi, "MIDDLE EAST", "SAUDIS HIT BACK AS HOUTHIS THREATEN RIYADH",
         "Coalition launches a 'decisive response' after a missile hit a "
         "Red Sea port; Riyadh attacks intercepted."),
        (paint_tunnel, "CHINA", "26 DEAD IN TUNNEL FIRE HORROR",
         "A truck tyre caught fire in Fujian's Jikeng Tunnel, trapping "
         "58 vehicles in thick smoke. Five detained."),
        (paint_mi6, "UKRAINE WAR", "MI6: 600,000 RUSSIAN TROOPS KILLED",
         "Spy chief says Russia has suffered 1.6 million casualties, "
         "50,000 a month, in nearly five years of war."),
    ]
    for idx, (painter, tag, head, deck_txt) in enumerate(stories):
        cx = EDGE + (idx % 2) * (cell_w + 20)
        cy = y + (idx // 2) * (cell_h + 12)
        img.paste(framed(painter, cell_w, img_h), (cx, cy))
        ty = cy + img_h + 6
        d.text((cx, ty), tag, font=font("sans_b", 16), fill=CRIMSON)
        ty += 20
        hf = shrink_to_fit(d, head, "serif_b", 24, cell_w)
        d.text((cx, ty), head, font=hf, fill=INK)
        ty += 28
        df = font("serif", 18)
        for line in wrap(d, deck_txt, df, cell_w)[:2]:
            d.text((cx, ty), line, font=df, fill=INK)
            ty += 21
    y += 2 * cell_h + 12 + 8

    # ---- footer ------------------------------------------------------------
    d.line([(EDGE, y), (SIZE[0] - EDGE, y)], fill=INK, width=3)
    y += 8
    d.text((EDGE, y), "ALSO:", font=font("sans_b", 19), fill=CRIMSON)
    also_f = font("serif", 20)
    also = ("Gaza: 103,630 tents flooded in winter storms, 220,000 people "
            "affected, officials say  •  China tests satellite-based missile "
            "interception, Reuters reports")
    for line in wrap(d, also, also_f, lead_w - 70):
        d.text((EDGE + 68, y), line, font=also_f, fill=INK)
        y += 25
    y += 2
    d.line([(EDGE, y), (SIZE[0] - EDGE, y)], fill=INK, width=1)
    y += 7
    foot = "WORLD NEWS  •  EVENTS REPORTED ON SUNDAY 6 DECEMBER 2026"
    d.text((SIZE[0] // 2 - d.textlength(foot, font=font("sans_b", 17)) // 2, y),
           foot, font=font("sans_b", 17), fill=STONE)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    build()
