#!/usr/bin/env python3
"""Draw the front page summing up world news for Thursday 3 December 2026.

Output: entry.png, 1024x1024, newspaper layout with a masthead and six
panels (2 columns x 3 rows). Every picture is drawn with Pillow shapes;
no generated imagery, no text inside the illustrations.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (251, 247, 238)      # newsprint cream
PANEL = (255, 255, 255)
INK = (18, 18, 18)
GREY = (110, 108, 100)
RULE = (150, 146, 136)
ACCENT = (168, 32, 26)      # masthead red

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines, shrink_to=14):
    """Wrap text, shrinking the font until it fits max_lines (floor size)."""
    size = fnt.size
    while size > shrink_to:
        f = font(fnt.path, size)
        lines = wrap(draw, text, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
        size -= 1
    f = font(fnt.path, shrink_to)
    return f, wrap(draw, text, f, max_w)[:max_lines]


def star_points(cx, cy, r_out, r_in, points=5, rot=-90):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180.0 / points)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


# ---------------------------------------------------------------- pictures

def pic_ukraine(d, x, y, w, h):
    """Night skyline under drone and missile attack."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 36, 64))
    for sx, sy in [(0.12, 0.18), (0.3, 0.1), (0.52, 0.22), (0.85, 0.12),
                   (0.68, 0.08), (0.42, 0.3)]:
        d.ellipse([x + w * sx - 1, y + h * sy - 1, x + w * sx + 1, y + h * sy + 1],
                  fill=(220, 220, 200))
    # blast
    bx, by = x + w * 0.68, y + h * 0.34
    d.polygon(star_points(bx, by, 34, 13, 8), fill=(255, 176, 32))
    d.polygon(star_points(bx, by, 20, 8, 8), fill=(255, 222, 89))
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(255, 244, 200))
    # smoke
    for sx, sy, r in [(0.58, 0.22, 12), (0.62, 0.16, 9), (0.55, 0.28, 8)]:
        d.ellipse([x + w * sx - r, y + h * sy - r, x + w * sx + r, y + h * sy + r],
                  fill=(120, 120, 128))
    # skyline
    base = y + h
    for bx0, bw, bh in [(0.02, 0.16, 0.42), (0.2, 0.14, 0.55), (0.36, 0.18, 0.38),
                        (0.56, 0.15, 0.48), (0.73, 0.12, 0.6), (0.87, 0.12, 0.44)]:
        d.rectangle([x + w * bx0, base - h * bh, x + w * (bx0 + bw), base],
                    fill=(12, 18, 34))
        for wy in range(3):
            for wx in range(2):
                d.rectangle([x + w * (bx0 + 0.03 + wx * 0.06),
                             base - h * bh + 8 + wy * 14,
                             x + w * (bx0 + 0.03 + wx * 0.06) + 5,
                             base - h * bh + 8 + wy * 14 + 6],
                            fill=(255, 214, 90))
    # drone silhouette
    dx, dy = x + w * 0.22, y + h * 0.22
    d.ellipse([dx - 8, dy - 4, dx + 8, dy + 4], fill=(8, 8, 10))
    for ox, oy in [(-12, -8), (12, -8), (-12, 8), (12, 8)]:
        d.ellipse([dx + ox - 4, dy + oy - 2, dx + ox + 4, dy + oy + 2],
                  fill=(60, 60, 70))
    d.rectangle([x, base - 3, x + w, base], fill=(8, 10, 18))


def pic_senate(d, x, y, w, h):
    """US Capitol dome and flag."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    # flag pole + US flag
    px = x + w * 0.82
    d.rectangle([px, y + 8, px + 3, y + h * 0.52], fill=(90, 90, 90))
    fx, fy, fw, fh = px + 3, y + 8, 52, 30
    for i in range(7):
        d.rectangle([fx, fy + i * fh // 7, fx + fw, fy + (i + 1) * fh // 7],
                    fill=(178, 34, 52) if i % 2 == 0 else (255, 255, 255))
    d.rectangle([fx, fy, fx + 22, fy + 16], fill=(60, 59, 110))
    for sy in range(2):
        for sx in range(3):
            d.ellipse([fx + 4 + sx * 6, fy + 4 + sy * 6, fx + 7 + sx * 6, fy + 7 + sy * 6],
                      fill=(255, 255, 255))
    # capitol building
    base = y + h
    d.rectangle([x + w * 0.08, base - h * 0.34, x + w * 0.92, base - h * 0.06],
                fill=(226, 232, 238), outline=(160, 168, 178))
    d.rectangle([x + w * 0.06, base - h * 0.06, x + w * 0.94, base],
                fill=(200, 206, 214))
    cx = x + w * 0.5
    # dome
    d.pieslice([cx - 52, base - h * 0.86, cx + 52, base - h * 0.3],
               180, 360, fill=(255, 255, 255), outline=(140, 146, 154))
    d.rectangle([cx - 52, base - h * 0.58, cx + 52, base - h * 0.34],
                fill=(255, 255, 255), outline=(140, 146, 154))
    d.rectangle([cx - 3, base - h * 0.98, cx + 3, base - h * 0.86], fill=(120, 118, 110))
    d.ellipse([cx - 5, base - h * 1.0, cx + 5, base - h * 0.95], fill=(120, 118, 110))
    # columns
    for i in range(6):
        colx = x + w * (0.16 + i * 0.136)
        d.rectangle([colx, base - h * 0.3, colx + 12, base - h * 0.06],
                    fill=(255, 255, 255), outline=(140, 146, 154), width=2)
    # steps
    d.rectangle([x + w * 0.06, base - 6, x + w * 0.94, base], fill=(200, 198, 190))


def pic_nvidia(d, x, y, w, h):
    """A green AI chip with circuit traces."""
    d.rectangle([x, y, x + w, y + h], fill=(13, 32, 16))
    # circuit traces
    for ty in (0.2, 0.5, 0.8):
        d.line([x + 8, y + h * ty, x + w * 0.3, y + h * ty], fill=(46, 125, 50), width=3)
        d.line([x + w * 0.7, y + h * ty, x + w - 8, y + h * ty], fill=(46, 125, 50), width=3)
        d.ellipse([x + 4, y + h * ty - 4, x + 12, y + h * ty + 4], fill=(76, 175, 80))
        d.ellipse([x + w - 12, y + h * ty - 4, x + w - 4, y + h * ty + 4], fill=(76, 175, 80))
    cx, cy = x + w * 0.5, y + h * 0.5
    # pins
    for i in range(5):
        off = -28 + i * 14
        d.rectangle([cx - 52, cy + off - 3, cx - 38, cy + off + 3], fill=(212, 175, 55))
        d.rectangle([cx + 38, cy + off - 3, cx + 52, cy + off + 3], fill=(212, 175, 55))
        d.rectangle([cx + off - 3, cy - 52, cx + off + 3, cy - 38], fill=(212, 175, 55))
        d.rectangle([cx + off - 3, cy + 38, cx + off + 3, cy + 52], fill=(212, 175, 55))
    # chip body
    d.rounded_rectangle([cx - 38, cy - 38, cx + 38, cy + 38], radius=8,
                        fill=(27, 94, 32), outline=(76, 175, 80), width=2)
    d.rectangle([cx - 20, cy - 20, cx + 20, cy + 20], fill=(46, 125, 50))
    d.rectangle([cx - 12, cy - 12, cx + 12, cy + 12], fill=(129, 199, 132))
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(27, 94, 32))


def pic_kim(d, x, y, w, h):
    """Chinese and North Korean flags flying side by side."""
    d.rectangle([x, y, x + w, y + h], fill=(207, 228, 247))
    # sun
    d.ellipse([x + w * 0.78, y + 8, x + w * 0.78 + 34, y + 42], fill=(255, 213, 74))
    # ground
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(126, 180, 110))
    # two poles
    p1, p2 = x + w * 0.2, x + w * 0.62
    d.rectangle([p1, y + 14, p1 + 4, y + h * 0.82], fill=(90, 90, 90))
    d.rectangle([p2, y + 14, p2 + 4, y + h * 0.82], fill=(90, 90, 90))
    # Chinese flag (red, five yellow stars)
    fx, fy, fw, fh = p1 + 4, y + 14, 108, 66
    d.rectangle([fx, fy, fx + fw, fy + fh], fill=(222, 41, 16))
    d.polygon(star_points(fx + 16, fy + 15, 11, 4.5), fill=(255, 222, 0))
    for sx, sy in [(34, 8), (42, 15), (42, 25), (34, 31)]:
        d.polygon(star_points(fx + sx, fy + sy, 4, 1.7), fill=(255, 222, 0))
    # North Korean flag (blue/white/red/white/blue, star in circle)
    gx, gy, gw, gh = p2 + 4, y + 14, 108, 66
    d.rectangle([gx, gy, gx + gw, gy + gh], fill=(2, 80, 161))
    d.rectangle([gx, gy + 9, gx + gw, gy + 15], fill=(255, 255, 255))
    d.rectangle([gx, gy + 15, gx + gw, gy + 51], fill=(237, 28, 36))
    d.rectangle([gx, gy + 51, gx + gw, gy + 57], fill=(255, 255, 255))
    d.ellipse([gx + 12, gy + 18, gx + 42, gy + 48], fill=(255, 255, 255))
    d.polygon(star_points(gx + 27, gy + 33, 12, 5), fill=(237, 28, 36))


def pic_korea(d, x, y, w, h):
    """Courthouse with scales of justice and the South Korean flag."""
    d.rectangle([x, y, x + w, y + h], fill=(242, 237, 228))
    # Korean flag on a pole, right side
    px = x + w * 0.84
    d.rectangle([px, y + 10, px + 3, y + h * 0.6], fill=(90, 90, 90))
    fx, fy, fw, fh = px + 3, y + 10, 46, 30
    d.rectangle([fx, fy, fx + fw, fy + fh], fill=(255, 255, 255),
                outline=(200, 200, 200))
    tcx, tcy = fx + 14, fy + 15
    d.pieslice([tcx - 9, tcy - 9, tcx + 9, tcy + 9], 90, 270, fill=(205, 46, 58))
    d.pieslice([tcx - 9, tcy - 9, tcx + 9, tcy + 9], 270, 90, fill=(0, 71, 160))
    d.ellipse([tcx - 4.5, tcy - 9, tcx + 4.5, tcy], fill=(0, 71, 160))
    d.ellipse([tcx - 4.5, tcy, tcx + 4.5, tcy + 9], fill=(205, 46, 58))
    for tx in (fx + 30, fx + 38):
        d.rectangle([tx, fy + 4, tx + 3, fy + 12], fill=(20, 20, 20))
        d.rectangle([tx, fy + 18, tx + 3, fy + 26], fill=(20, 20, 20))
    # courthouse
    base = y + h
    cx = x + w * 0.42
    d.rectangle([cx - 110, base - h * 0.42, cx + 110, base - h * 0.06],
                fill=(235, 228, 214), outline=(170, 160, 140))
    d.polygon([(cx - 110, base - h * 0.42), (cx + 110, base - h * 0.42),
               (cx, base - h * 0.66)], fill=(190, 172, 140),
              outline=(150, 132, 104))
    d.rectangle([cx - 110, base - h * 0.42, cx + 110, base - h * 0.36],
                fill=(214, 200, 178))
    for i in range(4):
        colx = cx - 92 + i * 52
        d.rectangle([colx, base - h * 0.36, colx + 16, base - h * 0.06],
                    fill=(255, 255, 255), outline=(140, 128, 108), width=2)
    d.rectangle([cx - 14, base - h * 0.3, cx + 14, base - h * 0.06],
                fill=(96, 84, 66))
    d.rectangle([cx - 120, base - h * 0.06, cx + 120, base], fill=(190, 180, 162))
    # scales of justice in front
    sx, sy = cx, base - h * 0.56
    d.rectangle([sx - 2, sy, sx + 2, sy + 48], fill=(120, 96, 50))
    d.line([sx - 38, sy + 4, sx + 38, sy + 4], fill=(120, 96, 50), width=3)
    for sgn in (-1, 1):
        lx = sx + sgn * 38
        d.line([lx, sy + 4, lx - 11, sy + 26], fill=(120, 96, 50), width=2)
        d.line([lx, sy + 4, lx + 11, sy + 26], fill=(120, 96, 50), width=2)
        d.pieslice([lx - 12, sy + 22, lx + 12, sy + 38], 0, 180, fill=(212, 175, 55))
    d.ellipse([sx - 4, sy - 5, sx + 4, sy + 3], fill=(212, 175, 55))


def pic_mauritania(d, x, y, w, h):
    """A sinking boat on a rough sea, with a life ring."""
    d.rectangle([x, y, x + w, y + h], fill=(140, 190, 220))
    # sky band
    d.rectangle([x, y, x + w, y + h * 0.3], fill=(196, 222, 238))
    d.ellipse([x + w * 0.72, y + 10, x + w * 0.72 + 30, y + 40], fill=(255, 236, 160))
    # sea
    d.rectangle([x, y + h * 0.3, x + w, y + h], fill=(38, 110, 160))
    for wy, ww in [(0.38, 0.9), (0.55, 1.0), (0.72, 0.9), (0.88, 1.0)]:
        d.arc([x - 20, y + h * wy, x + w * ww, y + h * wy + 26], 180, 360,
              fill=(255, 255, 255), width=3)
    # tilted boat
    bx, by = x + w * 0.42, y + h * 0.52
    d.polygon([(bx - 70, by - 6), (bx + 66, by - 26), (bx + 48, by + 14),
               (bx - 48, by + 26)], fill=(139, 90, 43))
    d.rectangle([bx - 8, by - 58, bx - 4, by - 8], fill=(90, 60, 30))
    d.polygon([(bx - 4, by - 56), (bx + 34, by - 12), (bx - 4, by - 12)],
              fill=(240, 240, 235))
    # life ring
    rx, ry = x + w * 0.78, y + h * 0.68
    d.ellipse([rx - 20, ry - 20, rx + 20, ry + 20], fill=(255, 111, 0))
    d.ellipse([rx - 10, ry - 10, rx + 10, ry + 10], fill=(38, 110, 160))
    for ang in (45, 135, 225, 315):
        a = math.radians(ang)
        d.pieslice([rx - 20, ry - 20, rx + 20, ry + 20], ang - 22, ang + 22,
                   fill=(255, 255, 255))


# ---------------------------------------------------------------- stories

STORIES = [
    dict(kicker="UKRAINE", accent=(168, 32, 26),
         headline="Russian strikes kill 25 in Ukraine; German embassy hit",
         caption=("overnight Russian drone and missile attacks killed at least 25 people "
                  "across Ukraine and damaged the German embassy in Kyiv; a strike on a "
                  "Kharkiv bus station killed six."),
         pic=pic_ukraine),
    dict(kicker="UNITED STATES", accent=(31, 78, 121),
         headline="Senate passes Epstein files bill unanimously",
         caption=("the US Senate unanimously approved the Epstein Files Transparency "
                  "Act II, a day after the House passed it 419\u20134; the bill now goes "
                  "to President Trump."),
         pic=pic_senate),
    dict(kicker="TECHNOLOGY", accent=(46, 125, 50),
         headline="Nvidia chief faces Senate over chips reaching China",
         caption=("Nvidia CEO Jensen Huang faced a public Senate Banking hearing on "
                  "chips reaching China, after closed-door testimony in which lawmakers "
                  "say his top lawyer contradicted him."),
         pic=pic_nvidia),
    dict(kicker="CHINA / NORTH KOREA", accent=(142, 36, 170),
         headline="Kim makes first state visit to China in a decade",
         caption=("North Korean leader Kim Jong Un made his first state visit to China "
                  "in over a decade, meeting Xi Jinping and signalling a deepening "
                  "Beijing\u2013Pyongyang alliance."),
         pic=pic_kim),
    dict(kicker="SOUTH KOREA", accent=(0, 96, 128),
         headline="South Korea upholds ex-first lady's 5-year term",
         caption=("South Korea's Supreme Court upheld a five-year prison sentence for "
                  "former first lady Kim Keon Hee for accepting luxury gifts in "
                  "exchange for political favours."),
         pic=pic_korea),
    dict(kicker="MAURITANIA", accent=(176, 106, 0),
         headline="Migrant boat sinks off Mauritania; 100 feared dead",
         caption=("more than 100 people are feared dead after a migrant boat sank off "
                  "the coast of Mauritania."),
         pic=pic_mauritania),
]


def draw_panel(d, px, py, pw, ph, story):
    d.rectangle([px, py, px + pw, py + ph], fill=PANEL, outline=(205, 200, 190),
                width=1)
    d.rectangle([px, py, px + pw, py + 4], fill=story["accent"])
    pad = 12
    ix, iy = px + pad, py + 10
    iw, ih = pw - 2 * pad, 92
    story["pic"](d, ix, iy, iw, ih)
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=(210, 205, 195), width=1)
    tx = px + pad
    tw = pw - 2 * pad
    y = iy + ih + 8
    fk = font(F_BOLD, 15)
    d.text((tx, y), story["kicker"], font=fk, fill=story["accent"])
    y += 20
    fh, lines = fit_lines(d, story["headline"], font(F_BOLD, 23), tw, 2)
    for ln in lines:
        d.text((tx, y), ln, font=fh, fill=INK)
        y += fh.size + 4
    y += 2
    fc, clines = fit_lines(d, story["caption"], font(F_REG, 16), tw, 4)
    for ln in clines:
        d.text((tx, y), ln, font=fc, fill=(52, 52, 52))
        y += fc.size + 4


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    f_date = font(F_BOLD, 46)
    f_sub = font(F_BOLD, 30)
    d.text((W // 2, 26), "THURSDAY 3 DECEMBER 2026", font=f_date, fill=INK,
           anchor="ma")
    d.text((W // 2, 92), "WORLD NEWS IN ONE IMAGE", font=f_sub, fill=ACCENT,
           anchor="ma")
    d.line([24, 140, W - 24, 140], fill=RULE, width=2)
    d.line([24, 145, W - 24, 145], fill=RULE, width=1)

    # grid: 2 columns x 3 rows
    gx, gy = 24, 162
    gw = (W - 2 * gx - 16) // 2
    gh = (1006 - gy - 2 * 14) // 3
    for i, story in enumerate(STORIES):
        col, row = i % 2, i // 2
        draw_panel(d, gx + col * (gw + 16), gy + row * (gh + 14), gw, gh, story)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
