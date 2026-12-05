#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page (1024x1024 PNG).

Drawn with Pillow here, at build time. The submitted entrypoint (main.py)
is a stdlib-only copier: it never imports Pillow and never runs this file.
"""
import os

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

W, H = 1024, 1024
MX = 14                      # side margin
CW = W - 2 * MX              # content width (996)

PAPER = (247, 243, 234)
INK = (28, 28, 28)
MUTED = (90, 86, 78)
NAVY = (20, 38, 74)
NAVY_DARK = (13, 26, 52)
GOLD = (216, 164, 65)
GOLD_LIGHT = (232, 196, 110)
RULE = (196, 188, 172)
WHITE = (255, 255, 255)

REGION_COLORS = {
    "MIDDLE EAST": (140, 29, 24),
    "US": (29, 78, 137),
    "EUROPE": (44, 110, 49),
    "ASIA": (150, 105, 10),
    "AFRICA": (109, 58, 134),
    "LATIN AMERICA": (13, 110, 99),
    "SCIENCE": (61, 61, 61),
    "TECH": (61, 61, 61),
    "SPORT": (13, 110, 99),
    "4 DEC": (96, 92, 86),
}


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = font("DejaVuSerif-Bold.ttf", 46)
F_DATE = font("DejaVuSans-Bold.ttf", 19)
F_TAG = font("DejaVuSans-Bold.ttf", 9)
F_HERO_H = font("DejaVuSans-Bold.ttf", 15)
F_HERO_S = font("DejaVuSans.ttf", 11)
F_GRID_H = font("DejaVuSans-Bold.ttf", 11)
F_GRID_S = font("DejaVuSans.ttf", 10)
F_CAP = font("DejaVuSans-Bold.ttf", 9)
F_NUM = font("DejaVuSans-Bold.ttf", 23)
F_NUM_L = font("DejaVuSans.ttf", 9)
F_SEC = font("DejaVuSans-Bold.ttf", 11)
F_FLOW_L = font("DejaVuSans-Bold.ttf", 10)
F_FLOW = font("DejaVuSans.ttf", 10)
F_BOX_T = font("DejaVuSans-Bold.ttf", 10)
F_BOX = font("DejaVuSans.ttf", 9)
F_SCENE_CAP = font("DejaVuSans-Bold.ttf", 8)


def wrap_text(text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def grad(d, x, y, w, h, c1, c2):
    """Vertical gradient band."""
    steps = max(1, h)
    for i in range(steps):
        t = i / steps
        c = tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)


def starburst(d, cx, cy, r, color, n=10):
    for i in range(n):
        ang = 3.14159 * 2 * i / n
        x2 = cx + int(r * 0.9 * __import__("math").cos(ang))
        y2 = cy + int(r * 0.9 * __import__("math").sin(ang))
        d.line([(cx, cy), (x2, y2)], fill=color, width=2)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=color)


# ---------------------------------------------------------------- scenes
def scene_hero1(d, x, y, w, h):
    """Pre-dawn Riyadh: interceptor meets incoming missile; drone boat below."""
    grad(d, x, y, w, h, (24, 30, 58), (74, 58, 94))
    for sx, sy in [(20, 12), (60, 22), (120, 8), (200, 16), (280, 10), (305, 26),
                   (90, 30), (240, 30), (160, 14)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(230, 230, 240))
    d.ellipse([x + w - 52, y + 8, x + w - 32, y + 28], fill=(235, 228, 200))
    # skyline
    base = y + h - 20
    for bx, bw, bh in [(0, 26, 26), (28, 18, 38), (48, 22, 20), (72, 16, 44),
                       (90, 30, 30), (122, 20, 48), (144, 24, 26), (170, 18, 40),
                       (190, 26, 24), (218, 20, 46), (240, 24, 28), (266, 20, 36),
                       (288, 22, 22), (312, 14, 30)]:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(16, 20, 38))
    # incoming missile trail (top right -> centre burst)
    pts = []
    for i in range(13):
        t = i / 12
        px = x + w - 14 - int(t * (w - 170))
        py = y + 8 + int(t * t * 34)
        pts.append((px, py))
    d.line(pts, fill=(255, 214, 120), width=2)
    d.ellipse([x + w - 18, y + 4, x + w - 10, y + 12], fill=(255, 220, 140))
    # interceptor rising (bottom left -> centre burst)
    pts = []
    for i in range(11):
        t = i / 10
        px = x + 30 + int(t * 130)
        py = base - 4 - int(t * t * 46)
        pts.append((px, py))
    d.line(pts, fill=(255, 255, 255), width=2)
    starburst(d, x + 162, y + 40, 13, (255, 214, 110))
    # sea + drone boat
    d.rectangle([x, base, x + w, y + h - 12], fill=(22, 50, 74))
    d.line([(x, base + 6), (x + w, base + 6)], fill=(60, 110, 150), width=1)
    d.rectangle([x + 34, base + 7, x + 62, base + 13], fill=(220, 220, 220))
    d.line([(x + 48, base + 7), (x + 48, base - 2)], fill=(200, 200, 200), width=2)
    d.ellipse([x + 66, base + 5, x + 71, base + 10], fill=(255, 140, 60))
    # caption strip for the Dec 4 rescue shown in the foreground
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(10, 14, 26))
    d.text((x + 6, y + h - 11), "DRONE BOAT RESCUES F-16 PILOT  —  4 DEC",
           font=F_SCENE_CAP, fill=(232, 196, 110))


def scene_hero2(d, x, y, w, h):
    """Balochistan hills, fenced mining camp, armoured vehicles in dust."""
    grad(d, x, y, w, h, (217, 195, 154), (185, 141, 95))
    d.ellipse([x + w - 46, y + 8, x + w - 22, y + 32], fill=(245, 220, 160))
    # hills
    d.polygon([(x, y + h), (x + 90, y + 26), (x + 190, y + h)], fill=(138, 107, 69))
    d.polygon([(x + 130, y + h), (x + 250, y + 18), (x + w, y + h)], fill=(110, 82, 51))
    d.polygon([(x + 220, y + h), (x + 300, y + 40), (x + w, y + h)], fill=(138, 107, 69))
    # camp trailers
    base = y + h - 16
    for tx in (30, 78, 126):
        d.rectangle([x + tx, base - 22, x + tx + 40, base], fill=(196, 178, 140))
        d.rectangle([x + tx + 4, base - 18, x + tx + 12, base - 10], fill=(90, 90, 90))
        d.rectangle([x + tx + 26, base - 18, x + tx + 34, base - 10], fill=(90, 90, 90))
    # fence
    for fx in range(20, w, 22):
        d.line([(x + fx, base - 30), (x + fx, base)], fill=(70, 70, 70), width=1)
    d.line([(x + 18, base - 30), (x + w - 14, base - 30)], fill=(70, 70, 70), width=1)
    d.line([(x + 18, base - 22), (x + w - 14, base - 22)], fill=(70, 70, 70), width=1)
    # armoured vehicles + dust
    for vx in (196, 252):
        d.rectangle([x + vx, base - 14, x + vx + 46, base - 2], fill=(74, 84, 60))
        d.rectangle([x + vx + 8, base - 22, x + vx + 30, base - 14], fill=(74, 84, 60))
        for wx in (vx + 6, vx + 20, vx + 34):
            d.ellipse([x + wx, base - 4, x + wx + 8, base + 4], fill=(30, 30, 30))
    d.ellipse([x + 180, base - 8, x + 210, base + 6], fill=(205, 180, 140))
    d.ellipse([x + 250, base - 6, x + 286, base + 8], fill=(205, 180, 140))


def scene_hero3(d, x, y, w, h):
    """Dawn in Kyiv: sheared building, firefighters, two jets banking."""
    grad(d, x, y, w, h, (44, 62, 85), (214, 138, 78))
    d.ellipse([x + 30, y + 10, x + 62, y + 42], fill=(245, 205, 140))
    # jets with contrails
    for jx, jy in [(220, 16), (258, 30)]:
        d.line([(x + jx - 34, y + jy + 10), (x + jx, y + jy)], fill=(240, 240, 240), width=1)
        d.polygon([(x + jx, y + jy), (x + jx + 18, y + jy + 4),
                   (x + jx + 4, y + jy + 8)], fill=(40, 44, 52))
    # sheared residential building
    base = y + h
    bx, bw = x + 24, 92
    d.polygon([(bx, base), (bx, y + 34), (bx + 30, y + 22), (bx + 52, y + 36),
               (bx + bw, y + 30), (bx + bw, base)], fill=(120, 118, 112))
    for wy in (y + 48, y + 62, y + 76):
        for wx in (bx + 8, bx + 34, bx + 60):
            d.rectangle([wx, wy, wx + 12, wy + 8], fill=(52, 50, 46))
    # smoke
    for sx, sy, sr in [(bx + 60, y + 18, 10), (bx + 78, y + 8, 13), (bx + 96, y + 20, 9)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(150, 148, 142))
    # rubble
    for rx, rw in [(bx + 96, 18), (bx + 118, 24), (bx + 146, 14)]:
        d.polygon([(x + rx, base), (x + rx + rw // 2, base - 10),
                   (x + rx + rw, base)], fill=(96, 94, 88))
    # firefighters with headlamps + hose
    for fx in (196, 232):
        d.rectangle([x + fx, base - 26, x + fx + 12, base - 8], fill=(200, 60, 30))
        d.ellipse([x + fx + 2, base - 34, x + fx + 10, base - 26], fill=(240, 200, 140))
        d.ellipse([x + fx + 4, base - 32, x + fx + 8, base - 28], fill=(255, 240, 120))
        d.rectangle([x + fx + 2, base - 8, x + fx + 5, base], fill=(40, 40, 40))
        d.rectangle([x + fx + 7, base - 8, x + fx + 10, base], fill=(40, 40, 40))
    d.line([(x + 202, base - 12), (x + 170, base - 2), (x + 130, base - 2)],
           fill=(210, 210, 210), width=2)


def scene_tunnel(d, x, y, w, h):
    grad(d, x, y, w, h, (70, 70, 78), (40, 40, 46))
    d.rectangle([x + 52, y + 8, x + w - 52, y + h], fill=(12, 12, 14))
    d.arc([x + 52, y + 8, x + w - 52, y + h + 30], 180, 360, fill=(255, 150, 50), width=3)
    for sx, sy, sr in [(x + 70, y + 16, 9), (x + 92, y + 8, 11), (x + 116, y + 18, 8)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(110, 110, 112))
    d.rectangle([x + 12, y + h - 16, x + 62, y + h - 4], fill=(200, 40, 30))
    d.rectangle([x + 48, y + h - 22, x + 62, y + h - 16], fill=(200, 40, 30))
    for wx in (18, 44):
        d.ellipse([x + wx, y + h - 5, x + wx + 9, y + h + 3], fill=(20, 20, 20))
    d.polygon([(x + w - 44, y + h), (x + w - 20, y + 26), (x + w - 8, y + h)],
              fill=(255, 170, 60))


def scene_gambia(d, x, y, w, h):
    grad(d, x, y, w, h, (120, 190, 180), (60, 130, 120))
    # candidate drum
    dx = x + 88
    d.rectangle([dx, y + 22, dx + 56, y + h - 4], fill=(150, 60, 40))
    d.ellipse([dx, y + 16, dx + 56, y + 28], fill=(200, 90, 60))
    d.ellipse([dx + 18, y + 20, dx + 38, y + 26], fill=(30, 30, 30))
    d.rectangle([dx + 4, y + 34, dx + 52, y + 40], fill=(240, 220, 120))
    # falling marble + motion lines
    d.ellipse([dx + 22, y + 2, dx + 34, y + 14], fill=(220, 235, 255))
    d.line([(dx + 14, y + 4), (dx + 14, y + 12)], fill=(255, 255, 255), width=1)
    d.line([(dx + 42, y + 4), (dx + 42, y + 12)], fill=(255, 255, 255), width=1)
    # bell
    bx = x + 22
    d.polygon([(bx, y + 30), (bx + 8, y + 14), (bx + 16, y + 30)], fill=(232, 196, 80))
    d.rectangle([bx - 2, y + 30, bx + 18, y + 34], fill=(200, 160, 50))
    d.ellipse([bx + 5, y + 34, bx + 11, y + 40], fill=(232, 196, 80))
    # voter hand hint: simple sleeve + hand
    d.rectangle([x + 150, y + 2, x + 178, y + 16], fill=(240, 200, 140))
    d.ellipse([x + 148, y + 12, x + 164, y + 26], fill=(240, 200, 140))


def scene_forthood(d, x, y, w, h):
    # split frame: barricaded gate (left) / podium (right)
    d.rectangle([x, y, x + w // 2, y + h], fill=(150, 150, 148))
    d.rectangle([x + 8, y + 10, x + w // 2 - 8, y + h - 8], fill=(90, 90, 90))
    for i in range(5):
        yy = y + 14 + i * 7
        d.line([(x + 8, yy), (x + w // 2 - 8, yy - 6)], fill=(232, 196, 60), width=3)
    d.rectangle([x + w // 2, y, x + w, y + h], fill=(36, 58, 96))
    d.rectangle([x + w // 2 + 34, y + 30, x + w - 34, y + h - 6], fill=(90, 70, 50))
    d.ellipse([x + w // 2 + 42, y + 10, x + w - 42, y + 32], fill=(240, 200, 140))
    d.rectangle([x + w // 2 + 38, y + 30, x + w - 38, y + 40], fill=(30, 30, 34))
    d.rectangle([x + w // 2 + 44, y + 36, x + w - 44, y + 44], fill=(255, 255, 255))


def scene_gaza(d, x, y, w, h):
    grad(d, x, y, w, h, (200, 205, 200), (150, 160, 150))
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(90, 110, 130))
    d.line([(x, y + h - 20), (x + w, y + h - 20)], fill=(120, 140, 160), width=1)
    # half-submerged white tents
    for tx, tw in [(18, 56), (86, 64), (158, 46)]:
        d.polygon([(x + tx, y + h - 18), (x + tx + tw // 2, y + 10),
                   (x + tx + tw, y + h - 18)], fill=(240, 240, 235))
        d.line([(x + tx + tw // 2, y + 10), (x + tx + tw // 2, y + h - 18)],
               fill=(200, 200, 190), width=1)
    # family bailing water
    for fx in (44, 120):
        d.ellipse([x + fx, y + h - 26, x + fx + 9, y + h - 17], fill=(240, 200, 140))
        d.rectangle([x + fx - 1, y + h - 17, x + fx + 10, y + h - 6], fill=(60, 90, 140))
        d.line([(x + fx + 10, y + h - 12), (x + fx + 20, y + h - 18)],
               fill=(120, 90, 60), width=2)


def scene_eu_port(d, x, y, w, h):
    grad(d, x, y, w, h, (170, 205, 230), (210, 220, 225))
    # gantry crane
    d.rectangle([x + 14, y + 6, x + 20, y + h], fill=(60, 70, 80))
    d.rectangle([x + 120, y + 6, x + 126, y + h], fill=(60, 70, 80))
    d.rectangle([x + 10, y + 6, x + 150, y + 12], fill=(60, 70, 80))
    d.line([(x + 80, y + 12), (x + 80, y + 26)], fill=(40, 40, 40), width=1)
    d.rectangle([x + 72, y + 26, x + 88, y + 34], fill=(200, 60, 40))
    # containers
    d.rectangle([x + 26, y + h - 14, x + 66, y + h - 2], fill=(40, 90, 160))
    d.rectangle([x + 70, y + h - 14, x + 110, y + h - 2], fill=(200, 150, 40))
    d.rectangle([x + 46, y + h - 26, x + 86, y + h - 14], fill=(180, 60, 50))
    # EU-starred gate (right)
    d.rectangle([x + 152, y + 8, x + w - 6, y + h - 2], fill=(30, 60, 130))
    for sx, sy in [(168, 16), (180, 12), (168, 28), (180, 24)]:
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill=(255, 220, 80))
    d.line([(x + 152, y + h - 2), (x + w - 6, y + h - 2)], fill=(255, 220, 80), width=2)


def scene_hackers(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 40))
    # shields
    for sx in (24, 78):
        d.polygon([(x + sx, y + 8), (x + sx + 30, y + 8), (x + sx + 30, y + 26),
                   (x + sx + 15, y + 40), (x + sx, y + 26)], outline=(120, 180, 255),
                  fill=(30, 50, 90))
        d.text((x + sx + 9, y + 15), "CIA" if sx == 24 else "FBI",
               font=font("DejaVuSans-Bold.ttf", 8), fill=(180, 210, 255))
    # tendrils piercing shields
    for tx, ty in [(30, 2), (60, 0), (96, 4), (120, 0)]:
        d.line([(x + tx, y + ty), (x + tx + 8, y + 26), (x + tx - 4, y + 44)],
               fill=(80, 220, 120), width=2)
    # GPU chip on a desk
    d.rectangle([x + 128, y + 26, x + w - 10, y + h - 6], fill=(20, 120, 60))
    d.rectangle([x + 136, y + 32, x + w - 18, y + h - 12], fill=(30, 150, 80))
    for px in range(132, w - 12, 10):
        d.line([(x + px, y + h - 6), (x + px, y + h - 2)], fill=(232, 196, 80), width=2)


def scene_somalia(d, x, y, w, h):
    grad(d, x, y, w, h, (225, 205, 170), (200, 150, 100))
    # drone
    dx, dy = x + w // 2, y + 12
    d.line([(dx - 22, dy), (dx + 22, dy)], fill=(40, 40, 44), width=3)
    d.line([(dx, dy - 8), (dx, dy + 8)], fill=(40, 40, 44), width=3)
    d.ellipse([dx - 14, dy - 3, dx - 6, dy + 3], fill=(60, 60, 64))
    d.ellipse([dx + 6, dy - 3, dx + 14, dy + 3], fill=(60, 60, 64))
    # red-dust ground + convoy
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(150, 70, 40))
    for tx in (16, 70, 124):
        d.rectangle([x + tx, y + h - 30, x + tx + 42, y + h - 16], fill=(90, 70, 50))
        d.rectangle([x + tx + 28, y + h - 38, x + tx + 42, y + h - 30], fill=(90, 70, 50))
        d.ellipse([x + tx + 6, y + h - 18, x + tx + 13, y + h - 11], fill=(30, 30, 30))
        d.ellipse([x + tx + 28, y + h - 18, x + tx + 35, y + h - 11], fill=(30, 30, 30))
    d.ellipse([x + 8, y + h - 24, x + 40, y + h - 12], fill=(210, 170, 130))


def scene_quake(d, x, y, w, h):
    # left: dark sea with seismic ripples; right: parched sugarcane
    d.rectangle([x, y, x + w // 2, y + h], fill=(14, 40, 70))
    for r in (8, 16, 24):
        d.arc([x + w // 4 - r, y + h // 2 - r, x + w // 4 + r, y + h // 2 + r],
              200, 340, fill=(120, 190, 240), width=2)
    d.polygon([(x + 6, y + h), (x + w // 4, y + h - 14), (x + w // 2 - 6, y + h)],
              fill=(30, 60, 90))
    d.rectangle([x + w // 2, y, x + w, y + h], fill=(210, 180, 110))
    for sx in range(w // 2 + 10, w - 8, 14):
        d.line([(x + sx, y + h), (x + sx + 4, y + 12)], fill=(170, 130, 40), width=2)
        d.line([(x + sx + 4, y + 22), (x + sx - 2, y + 30)], fill=(150, 110, 30), width=1)
    d.line([(x + w // 2 + 6, y + h - 8), (x + w - 10, y + h - 4)],
           fill=(140, 100, 50), width=1)


def scene_sport(d, x, y, w, h):
    # three mini-panels: F1 twilight / UFC octagon / UNESCO scroll
    pw = w // 3
    grad(d, x, y, pw, h, (70, 50, 110), (200, 110, 90))
    d.arc([x - 20, y + h - 26, x + pw + 30, y + h + 30], 200, 340,
          fill=(240, 240, 240), width=2)
    for cx in (x + 14, x + pw - 30):
        d.rectangle([cx, y + h - 14, cx + 18, y + h - 8], fill=(220, 40, 40))
        d.ellipse([cx + 2, y + h - 8, cx + 7, y + h - 3], fill=(20, 20, 20))
        d.ellipse([cx + 11, y + h - 8, cx + 16, y + h - 3], fill=(20, 20, 20))
    d.rectangle([x + pw, y, x + 2 * pw, y + h], fill=(30, 30, 34))
    cx0, cy0, r = x + pw + pw // 2, y + h // 2, 18
    oct_pts = []
    for i in range(8):
        ang = 3.14159 * i / 4 + 3.14159 / 8
        oct_pts.append((cx0 + int(r * __import__("math").cos(ang)),
                        cy0 + int(r * __import__("math").sin(ang))))
    d.polygon(oct_pts, outline=(220, 220, 220))
    for fx in (cx0 - 9, cx0 + 3):
        d.ellipse([fx, cy0 - 12, fx + 6, cy0 - 6], fill=(240, 200, 140))
        d.rectangle([fx, cy0 - 6, fx + 6, cy0 + 8], fill=(180, 60, 40))
    d.rectangle([x + 2 * pw, y, x + w, y + h], fill=(235, 225, 200))
    d.rectangle([x + 2 * pw + 8, y + 8, x + w - 8, y + h - 8], fill=(250, 244, 220))
    for ly in range(y + 16, y + h - 10, 8):
        d.line([(x + 2 * pw + 14, ly), (x + w - 14, ly)], fill=(150, 130, 100), width=1)
    d.ellipse([x + 2 * pw + 22, y + 10, x + 2 * pw + 42, y + 24],
              outline=(150, 110, 40), width=2)


def scene_tunisia(d, x, y, w, h):
    grad(d, x, y, w, h, (60, 110, 160), (20, 60, 110))
    for wy in (y + 14, y + 26, y + 38):
        for wx in range(0, w, 34):
            d.arc([x + wx, wy, x + wx + 30, wy + 12], 180, 360,
                  fill=(180, 220, 245), width=2)
    # overturned boat
    d.pieslice([x + 60, y + 8, x + 150, y + 44], 180, 360, fill=(120, 80, 40))
    d.rectangle([x + 60, y + 22, x + 150, y + 28], fill=(90, 60, 30))
    # coastguard boat
    d.rectangle([x + 12, y + h - 14, x + 56, y + h - 4], fill=(240, 110, 30))
    d.rectangle([x + 22, y + h - 22, x + 44, y + h - 14], fill=(255, 255, 255))
    # survivors in the water
    for sx in (120, 152, 172):
        d.ellipse([x + sx, y + h - 18, x + sx + 9, y + h - 9], fill=(240, 200, 140))
        d.line([(x + sx + 4, y + h - 18), (x + sx + 4, y + h - 26)],
               fill=(240, 200, 140), width=2)


# ---------------------------------------------------------------- content
HEROES = [
    ("MIDDLE EAST",
     "Riyadh intercepts Houthi missile, third straight night",
     "Saudi defences down a ballistic missile aimed at the capital; "
     "a Houthi drone is also intercepted.",
     scene_hero1),
    ("ASIA",
     "Militants seize foreign hostages at Pakistan mine",
     "Separatists raid Barrick's Reko Diq copper-gold camp in Balochistan; "
     "a rescue operation is under way.",
     scene_hero2),
    ("EUROPE",
     "Russian missiles strike Kyiv homes overnight",
     "Ballistic missiles and drones hit Dniprovskyi district; 2 killed, "
     "17 injured; Poland scrambles jets twice.",
     scene_hero3),
]

# (tag, headline, summary)
GRID_COLS = [
    [  # column 1: Middle East + US
        ("MIDDLE EAST", "Iran FM lands in Doha",
         "Araghchi in Qatar as US-Iran talks stall."),
        ("MIDDLE EAST", "ECO summit wraps in Tehran",
         "Unity call at first ECO summit in 17 years."),
        ("MIDDLE EAST", "Gaza force could enter soon",
         "Envoy: Egyptian police training starts soon."),
        ("MIDDLE EAST", "Floods swamp Gaza tent camps",
         "Rain submerges shelters of 1.4m displaced."),
        ("US", "Trump warns US can 'finish' Iran",
         "Threat at Reagan Forum; Vance meets Gulf envoys."),
        ("US", "Waltz named press secretary",
         "UN ambassador tapped; starts Jan 1."),
        ("US", "Fort Hood readies execution",
         "Base restricts access for Hasan firing squad."),
        ("US", "China-linked hackers hit US agencies",
         "AI tool used to breach CIA, FBI databases."),
        ("US", "House faults Nvidia's Huang",
         "'Willful blindness' over China chip diversion."),
    ],
    [  # column 2: Europe + Asia
        ("EUROPE", "EU plans scrap-metal curbs",
         "Brussels targets exports to cut China reliance."),
        ("EUROPE", "Ukraine tallies 2,667 losses",
         "Dec 5 count: 2,667 personnel, 659 drones."),
        ("ASIA", "Fujian tunnel fire kills 26",
         "Late-Friday blaze; toll first reported Saturday."),
        ("ASIA", "SpiceJet halts flights",
         "Schedules suspended through Dec 10."),
        ("ASIA", "India sets Winter Session",
         "Parliament to sit Dec 21-30, 10 days."),
        ("ASIA", "India-Bangladesh border plan",
         "2026-28 pillar roadmap agreed."),
        ("ASIA", "Delhi smog hits 308 AQI",
         "Capital sinks into 'very poor' air."),
        ("ASIA", "UNESCO session closes in Xiamen",
         "Heritage committee concludes Saturday."),
    ],
    [  # column 3: Africa + Latin America + part of Science/Tech/Sport
        ("AFRICA", "Gambia votes with marbles",
         "1.15m pick a president from seven candidates."),
        ("AFRICA", "US Somalia strikes pass 100",
         "AFRICOM hits al-Shabaab; 2026 tally crosses 100."),
        ("AFRICA", "UAE arms RSF via Ethiopia",
         "Report: trucks transited Berbera port."),
        ("AFRICA", "SA water strain from cloud boom",
         "Data centres drain water; residents queue."),
        ("LATIN AMERICA", "Argentina women beat Uruguay 2-1",
         "Regional football friendly."),
        ("SCIENCE", "6.1 quake hits East Pacific Rise",
         "Shallow subsea tremor; no tsunami warning."),
        ("TECH", "El Nino flips sugar to deficit",
         "Drought creates a 0.7 Mt shortfall."),
        ("TECH", "OpenAI denies quantum rumor",
         "P=BQP claim refuted; CISA sees no break."),
        ("SPORT", "F1 Abu Dhabi finale set",
         "Season-finale grid decided at Yas Marina."),
    ],
    [  # column 4: rest of Science/Tech/Sport + carryovers (4 DEC)
        ("SPORT", "UFC Riyadh: Adesanya vs Kopylov",
         "Headliner tops the Riyadh fight card."),
        ("SPORT", "UN marks Volunteer, Soil Days",
         "Volunteer Day and World Soil Day observed."),
        ("SPORT", "Chess rest day in Geneva",
         "Sindarov leads Gukesh 5.5-3.5."),
        ("4 DEC", "F-16 down near Hormuz",
         "Jet lost Dec 4; pilot rescued by drone boat."),
        ("4 DEC", "Bolton jailed 6 months",
         "Ex-adviser sentenced for classified material."),
        ("4 DEC", "Papua unrest toll 62-64",
         "11,111 displaced; Wamena worst hit, 39 dead."),
        ("4 DEC", "India's RBI hikes rate to 6%",
         "+50 bps Friday; inflation at 6.09%."),
        ("4 DEC", "Tunisia boat sinks, 23 dead",
         "Four children among the dead offshore."),
    ],
]

VIGNETTES = [
    (scene_tunnel, "Fujian tunnel fire — 26 killed"),
    (scene_gambia, "Gambia votes with glass marbles"),
    (scene_forthood, "Fort Hood lockdown; Waltz named"),
    (scene_gaza, "Gaza tent camps flood"),
    (scene_eu_port, "EU moves to curb scrap exports"),
    (scene_hackers, "AI-tool breach at CIA, FBI"),
    (scene_somalia, "US Somalia strikes pass 100"),
    (scene_quake, "6.1 quake; sugar flips to deficit"),
    (scene_sport, "F1 finale; UFC Riyadh; UNESCO"),
    (scene_tunisia, "Tunisia boat sinks — 23 dead (4 DEC)"),
]

NUMBERS = [
    ("26", "killed in Fujian tunnel fire"),
    ("2 / 17", "killed / wounded in Kyiv strikes"),
    ("1.15M", "voters in Gambia's marble ballot"),
    ("1.4M", "displaced in flooded Gaza camps"),
    ("100+", "US airstrikes in Somalia in 2026"),
    ("6.1", "magnitude, East Pacific quake"),
]

DAYFLOW = [
    ("MIDDLE EAST",
     "Riyadh intercept, third straight night; Hormuz rescue confirmed; "
     "Araghchi lands in Doha; ECO summit wraps; Gaza police training "
     "outlined; tent camps flood."),
    ("US",
     "Waltz named press secretary; Trump warns Iran at Reagan Forum; "
     "Fort Hood locks down for Hasan execution; Artex breaches and "
     "Nvidia transcript digested."),
    ("EUROPE",
     "Kyiv wakes from overnight barrage, 2 dead, 17 hurt, Polish jets "
     "twice; EU presses Moscow for a talks date; Brussels pushes "
     "scrap-metal curbs."),
    ("ASIA",
     "Fujian toll 26 confirmed; Barrick hostages seized; SpiceJet halts "
     "flights; Delhi smog 308 AQI; Parliament session set; border plan "
     "agreed; UNESCO Xiamen closes."),
    ("AFRICA",
     "Gambia votes with marbles (1.15M); Somalia airstrikes pass 100; "
     "UAE-to-RSF arms transit alleged; Gauteng water strain."),
    ("STILL LEADING (4 DEC)",
     "Tunisia boat 23 dead; Papua toll 62-64; F-16 pilot rescued; "
     "Bolton jailed 6 months; RBI hikes rate to 6%."),
    ("TECH / SCIENCE / SPORT",
     "6.1 East Pacific quake; El Nino sugar deficit 0.7 Mt; OpenAI and "
     "CISA dismiss P=BQP rumor; F1 Abu Dhabi qualifying; UFC "
     "Adesanya-Kopylov; chess rest day 5.5-3.5; UN Volunteer and Soil Days."),
]


# ---------------------------------------------------------------- layout
def draw_masthead(d):
    d.rectangle([0, 0, W, 80], fill=NAVY)
    d.rectangle([0, 80, W, 82], fill=GOLD)
    d.text((MX, 6), "WORLD NEWS", font=F_SERIF_B, fill=WHITE)
    d.text((MX, 58), "SATURDAY 5 DECEMBER 2026", font=F_DATE, fill=GOLD_LIGHT)
    # DATE CHECK box, right side
    bx0, bx1 = 692, W - MX
    d.rectangle([bx0, 10, bx1, 70], outline=GOLD, width=2)
    d.text((bx0 + 10, 14), "DATE CHECK", font=F_BOX_T, fill=GOLD_LIGHT)
    box_text = ("Every story on this page happened or was first reported on "
                "5 Dec 2026. Stories marked 4 DEC happened Dec 4 and are "
                "still leading the news.")
    lines = wrap_text(box_text, F_BOX, bx1 - bx0 - 20)
    yy = 30
    for ln in lines:
        d.text((bx0 + 10, yy), ln, font=F_BOX, fill=WHITE)
        yy += 12
    return 82


def draw_heroes(d, y0):
    col_w = (CW - 2 * 9) // 3
    xs = [MX, MX + col_w + 9, MX + 2 * (col_w + 9)]
    scene_h = 96
    max_h = 0
    for (tag, headline, summary, scene_fn), x in zip(HEROES, xs):
        y = y0
        scene_fn(d, x, y, col_w, scene_h)
        y += scene_h + 4
        d.text((x, y), tag, font=F_TAG, fill=REGION_COLORS[tag])
        y += 12
        for ln in wrap_text(headline, F_HERO_H, col_w):
            d.text((x, y), ln, font=F_HERO_H, fill=INK)
            y += 18
        y += 2
        for ln in wrap_text(summary, F_HERO_S, col_w):
            d.text((x, y), ln, font=F_HERO_S, fill=(60, 58, 52))
            y += 14
        max_h = max(max_h, y - y0)
    return y0 + max_h


def draw_vignettes(d, y0):
    d.text((MX, y0), "IN PICTURES — TEN SCENES FROM THE DAY",
           font=F_SEC, fill=INK)
    d.line([(MX, y0 + 15), (W - MX, y0 + 15)], fill=RULE, width=1)
    y = y0 + 20
    tile_w = (CW - 4 * 6) // 5
    scene_h = 50
    row_h = scene_h + 3 + 12
    for row in range(2):
        for col in range(5):
            idx = row * 5 + col
            scene_fn, caption = VIGNETTES[idx]
            x = MX + col * (tile_w + 6)
            scene_fn(d, x, y, tile_w, scene_h)
            cap = wrap_text(caption, F_CAP, tile_w)
            cy = y + scene_h + 3
            for ln in cap[:1]:
                d.text((x, cy), ln, font=F_CAP, fill=INK)
                cy += 12
        y += row_h + 4
    return y - 4


def draw_numbers(d, y0):
    tile_w = (CW - 5 * 8) // 6
    h = 48
    for i, (num, label) in enumerate(NUMBERS):
        x = MX + i * (tile_w + 8)
        d.rectangle([x, y0, x + tile_w, y0 + h], fill=(233, 228, 214),
                    outline=RULE, width=1)
        nw = F_NUM.getlength(num)
        d.text((x + (tile_w - nw) / 2, y0 + 4), num, font=F_NUM, fill=NAVY)
        for j, ln in enumerate(wrap_text(label, F_NUM_L, tile_w - 10)):
            lw = F_NUM_L.getlength(ln)
            d.text((x + (tile_w - lw) / 2, y0 + 29 + j * 11), ln,
                   font=F_NUM_L, fill=MUTED)
    return y0 + h


def grid_col_height(stories, col_w):
    total = 0
    for tag, headline, summary in stories:
        total += 11  # tag
        total += 14 * len(wrap_text(headline, F_GRID_H, col_w))
        total += 13 * len(wrap_text(summary, F_GRID_S, col_w))
        total += 4   # gap
    return total - 4


def draw_grid(d, y0):
    col_w = (CW - 3 * 10) // 4
    xs = [MX + i * (col_w + 10) for i in range(4)]
    heights = [grid_col_height(col, col_w) for col in GRID_COLS]
    for col, x in zip(GRID_COLS, xs):
        y = y0
        for tag, headline, summary in col:
            d.text((x, y), tag, font=F_TAG, fill=REGION_COLORS[tag])
            y += 11
            for ln in wrap_text(headline, F_GRID_H, col_w):
                d.text((x, y), ln, font=F_GRID_H, fill=INK)
                y += 14
            for ln in wrap_text(summary, F_GRID_S, col_w):
                d.text((x, y), ln, font=F_GRID_S, fill=(60, 58, 52))
                y += 13
            y += 4
    return y0 + max(heights), heights


def draw_dayflow(d, y0):
    d.text((MX, y0), "THE DAY, REGION BY REGION",
           font=F_SEC, fill=INK)
    d.line([(MX, y0 + 15), (W - MX, y0 + 15)], fill=RULE, width=1)
    y = y0 + 20
    for label, text in DAYFLOW:
        prefix = label + ": "
        pw = F_FLOW_L.getlength(prefix)
        lines = wrap_text(text, F_FLOW, CW - pw)
        d.text((MX, y), prefix, font=F_FLOW_L,
               fill=REGION_COLORS.get(label, INK))
        for ln in lines:
            d.text((MX + pw, y), ln, font=F_FLOW, fill=INK)
            y += 13
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = draw_masthead(d)
    print("masthead ends", y)
    y += 8
    y = draw_heroes(d, y)
    print("heroes end", y)
    y += 8
    y = draw_vignettes(d, y)
    print("vignettes end", y)
    y += 8
    y = draw_numbers(d, y)
    print("numbers end", y)
    y += 8
    y, col_heights = draw_grid(d, y)
    print("grid ends", y, "col heights", col_heights)
    y += 8
    y = draw_dayflow(d, y)
    print("dayflow ends", y, "of", H)
    img.save(OUT, format="PNG", optimize=True)
    size = os.path.getsize(OUT)
    print("saved", OUT, size, "bytes")
    return size


if __name__ == "__main__":
    main()
