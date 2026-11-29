#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261128 (account b20, numbers variant). All artwork is drawn with PIL shapes; no external images are used. 43 stories, 11 regions, 1024x1024."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1024, 1024
PLUM = (74, 29, 74); PLUM_D = (50, 17, 50); GOLD = (201, 162, 39); GOLD_L = (238, 214, 130)
CREAM = (251, 246, 236); CREAM_D = (242, 233, 212); INK = (28, 28, 34); GREY = (96, 90, 96)
RED = (178, 34, 34); GREEN = (31, 110, 66); BLUE = (36, 78, 140); AMBER = (166, 104, 0)
SKY = (178, 210, 228); SKY_N = (40, 54, 88); SEA = (66, 130, 166); SAND = (226, 205, 160)
FD = "/usr/share/fonts/truetype/dejavu/"

def F(name, size):
    try:
        return ImageFont.truetype(FD + name, size)
    except Exception:
        return ImageFont.load_default()

def serif_b(s): return F("DejaVuSerif-Bold.ttf", s)
def serif(s): return F("DejaVuSerif.ttf", s)
def serif_i(s): return F("DejaVuSerif.ttf", s)
def sans(s): return F("DejaVuSans.ttf", s)
def sans_b(s): return F("DejaVuSans-Bold.ttf", s)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def pill(d, x, y, text, font, fg, bg):
    tw = d.textlength(text, font=font); pad = 5; h = font.size + 6
    w = tw + pad * 2
    d.rounded_rectangle([x, y, x + w, y + h], radius=min(h // 2, int((w - 2) // 2)), fill=bg)
    d.text((x + pad, y + 3), text, font=font, fill=fg)
    return w + 4

CONF = {"OFFICIAL": (BLUE, (255, 255, 255)), "CONFIRMED": (GREEN, (255, 255, 255)), "REPORTED": (AMBER, (255, 255, 255)), "CLAIM": (RED, (255, 255, 255))}

def conf_pill(d, x, y, level):
    bg, fg = CONF[level]
    return pill(d, x, y, level, sans_b(8), fg, bg)

def skyband(d, x, y, w, h, top, bot, night=False):
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)
    if night:
        rnd = random.Random(7)
        for _ in range(26):
            sx, sy = x + rnd.randint(2, w - 3), y + rnd.randint(2, h // 2)
            d.ellipse([sx, sy, sx + 1, sy + 1], fill=(240, 240, 210))

def building(d, x, y, w, h, col, win=(250, 230, 140)):
    d.rectangle([x, y, x + w, y + h], fill=col, outline=PLUM_D)
    for wy in range(y + 4, y + h - 4, 8):
        for wx in range(x + 3, x + w - 3, 7):
            d.rectangle([wx, wy, wx + 2, wy + 3], fill=win)

def crowd(d, x, y, w, h, n, cols):
    rnd = random.Random(11)
    for i in range(n):
        cx, cy = x + rnd.randint(1, w - 3), y + rnd.randint(1, h - 3)
        d.ellipse([cx, cy, cx + 3, cy + 3], fill=cols[i % len(cols)])

def scene(d, kind, x, y, w, h):
    """One small illustrated mini-scene inside box (x, y, w, h)."""
    d.rectangle([x, y, x + w, y + h], outline=PLUM_D)
    if kind == "taiwan":
        skyband(d, x, y, w, h, (198, 226, 240), (240, 232, 200))
        d.ellipse([x + w - 26, y + 4, x + w - 12, y + 18], fill=(240, 190, 60))
        d.polygon([(x + 8, y + h), (x + 30, y + h - 26), (x + 52, y + h)], fill=(120, 140, 110))
        d.polygon([(x + w - 52, y + h), (x + w - 30, y + h - 20), (x + w - 8, y + h)], fill=(120, 140, 110))
        cx = x + w // 2 - 14
        for i, tw in enumerate([26, 22, 18, 14, 10, 7]):
            ty = y + 12 + i * 9
            d.rectangle([cx + (28 - tw) // 2, ty, cx + (28 - tw) // 2 + tw, ty + 8], fill=(74, 29, 74), outline=(40, 14, 40))
        d.rectangle([cx - 4, y + h - 12, cx + 32, y + h], fill=(96, 60, 96))
        building(d, x + 6, y + h - 22, 16, 22, (150, 120, 130))
        building(d, x + w - 24, y + h - 18, 16, 18, (140, 130, 150))
        d.rectangle([x + w - 52, y + h - 14, x + w - 34, y + h - 2], fill=(201, 162, 39), outline=PLUM_D)
        d.rectangle([x + w - 48, y + h - 14, x + w - 38, y + h - 8], fill=(255, 255, 255))
        crowd(d, x + 4, y + h - 10, w - 8, 8, 22, [RED, BLUE, GREEN, PLUM, GOLD])
    elif kind == "kunar":
        skyband(d, x, y, w, h, (226, 214, 190), (240, 228, 205))
        d.polygon([(x, y + h), (x + 40, y + 8), (x + 90, y + h)], fill=(140, 120, 95))
        d.polygon([(x + 70, y + h), (x + 130, y + 2), (x + 200, y + h)], fill=(110, 95, 78))
        d.polygon([(x + 120, y + 14), (x + 130, y + 2), (x + 140, y + 14)], fill=(250, 250, 245))
        d.rectangle([x + w - 92, y + h - 30, x + w - 18, y + h], fill=(196, 160, 120), outline=PLUM_D)
        d.polygon([(x + w - 96, y + h - 30), (x + w - 55, y + h - 44), (x + w - 14, y + h - 30)], fill=(178, 34, 34))
        for wx in range(x + w - 86, x + w - 22, 12):
            d.rectangle([wx, y + h - 22, wx + 6, y + h - 14], fill=(60, 50, 40))
        d.rectangle([x + 10, y + h - 20, x + 52, y + h - 6], fill=(255, 255, 255), outline=RED)
        d.rectangle([x + 28, y + h - 17, x + 34, y + h - 9], fill=RED)
        d.rectangle([x + 24, y + h - 15, x + 38, y + h - 11], fill=RED)
        d.ellipse([x + 14, y + h - 5, x + 19, y + h], fill=INK); d.ellipse([x + 42, y + h - 5, x + 47, y + h], fill=INK)
        rnd = random.Random(5)
        for _ in range(14):
            dx, dy = x + rnd.randint(4, w - 10), y + rnd.randint(4, h - 26)
            d.ellipse([dx, dy, dx + 3, dy + 3], fill=(190, 170, 130))
    elif kind == "russia":
        skyband(d, x, y, w, h, (30, 38, 70), (74, 29, 74), night=True)
        d.ellipse([x + w - 34, y + 5, x + w - 16, y + 23], fill=(238, 228, 180))
        building(d, x + 6, y + h - 34, 20, 34, (30, 30, 48))
        building(d, x + 30, y + h - 26, 16, 26, (38, 34, 56))
        building(d, x + w - 60, y + h - 30, 18, 30, (30, 30, 48))
        building(d, x + w - 38, y + h - 22, 18, 22, (38, 34, 56))
        rnd = random.Random(9)
        for _ in range(9):
            dx, dy = x + rnd.randint(10, w - 14), y + rnd.randint(6, h // 2)
            d.line([(dx, dy), (dx + 8, dy + 5)], fill=(255, 220, 120), width=1)
            d.ellipse([dx + 3, dy, dx + 6, dy + 3], fill=(255, 220, 120))
        for bx in (x + 60, x + w // 2, x + w - 100):
            d.polygon([(bx, y + h), (bx + 26, y + 10), (bx + 52, y + h)], fill=(250, 240, 190))
        d.rectangle([x, y + h - 8, x + w, y + h], fill=(24, 24, 34))
    elif kind == "victoria":
        skyband(d, x, y, w, h, (200, 224, 238), (245, 238, 214))
        d.rectangle([x + w // 2 - 16, y + 6, x + w // 2 + 16, y + h - 6], fill=(120, 110, 130), outline=PLUM_D)
        d.ellipse([x + w // 2 - 12, y + 2, x + w // 2 + 12, y + 14], fill=GOLD, outline=PLUM_D)
        building(d, x + 6, y + h - 20, 18, 20, (150, 130, 140))
        building(d, x + w - 26, y + h - 16, 18, 16, (140, 140, 150))
        d.rectangle([x + w // 2 - 2, y + 2, x + w // 2 + 2, y + 8], fill=PLUM)
        d.polygon([(x + w // 2 + 2, y + 2), (x + w // 2 + 14, y + 5), (x + w // 2 + 2, y + 8)], fill=RED)
        crowd(d, x + 4, y + h - 8, w - 8, 6, 18, [BLUE, RED, GREEN, PLUM])
    elif kind == "myanmar":
        skyband(d, x, y, w, h, (240, 220, 190), (250, 240, 220))
        d.rectangle([x + 14, y + 8, x + w - 14, y + h - 6], fill=(196, 150, 110), outline=PLUM_D)
        d.polygon([(x + 10, y + 10), (x + w // 2, y - 2), (x + w - 10, y + 10)], fill=(178, 34, 34))
        for wx in range(x + 22, x + w - 22, 14):
            d.rectangle([wx, y + 14, wx + 7, y + 22], fill=(250, 230, 150))
        rnd = random.Random(3)
        for _ in range(10):
            fx, fy = x + rnd.randint(6, w - 10), y + rnd.randint(2, 10)
            d.ellipse([fx, fy, fx + 4, fy + 4], fill=[(230, 120, 160), GOLD, (255, 255, 255)][_ % 3])
        d.rectangle([x, y + h - 6, x + w, y + h], fill=(120, 100, 80))
    elif kind == "kamchatka":
        skyband(d, x, y, w, h, (190, 205, 220), (235, 228, 210))
        d.polygon([(x + 10, y + h), (x + w // 2 - 8, y + 4), (x + w - 10, y + h)], fill=(90, 80, 85))
        d.polygon([(x + w // 2 - 18, y + 12), (x + w // 2 - 8, y + 4), (x + w // 2 + 2, y + 12)], fill=(245, 245, 240))
        for i in range(4):
            sx, sy = x + w // 2 - 14 + i * 8, y + 2 - i * 2
            d.ellipse([sx, sy, sx + 12, sy + 8], fill=(210, 205, 195))
        d.polygon([(x + 4, y + h), (x + 26, y + h - 12), (x + 48, y + h)], fill=(110, 125, 105))
        d.rectangle([x, y + h - 4, x + w, y + h], fill=(70, 90, 70))
    elif kind == "la":
        skyband(d, x, y, w, h, (210, 200, 180), (245, 230, 200))
        building(d, x + 8, y + h - 26, 16, 26, (120, 115, 130))
        building(d, x + 28, y + h - 20, 14, 20, (140, 130, 120))
        building(d, x + w - 30, y + h - 24, 16, 24, (130, 120, 135))
        d.line([(x + w // 2, y + 2), (x + w // 2 + 6, y + 10), (x + w // 2 - 2, y + 16), (x + w // 2 + 4, y + h - 8)], fill=RED, width=2)
        d.ellipse([x + w - 24, y + 4, x + w - 10, y + 18], fill=(240, 190, 60))
        d.rectangle([x, y + h - 4, x + w, y + h], fill=(90, 85, 75))
    elif kind == "falklands":
        skyband(d, x, y, w, h, (185, 215, 230), (225, 235, 240))
        d.rectangle([x, y + h - 10, x + w, y + h], fill=SEA)
        for wy in range(y + h - 9, y + h, 3):
            d.line([(x, wy), (x + w, wy)], fill=(200, 225, 240))
        d.rectangle([x + w // 2 - 22, y + h - 16, x + w // 2 + 22, y + h - 10], fill=(90, 80, 70), outline=PLUM_D)
        d.line([(x + w // 2 - 10, y + h - 16), (x + w // 2 - 4, y + 4)], fill=INK, width=2)
        d.line([(x + w // 2 + 6, y + h - 16), (x + w // 2 + 12, y + 6)], fill=INK, width=2)
        d.rectangle([x + w // 2 - 16, y + 8, x + w // 2 + 16, y + 14], fill=(60, 60, 70))
        d.ellipse([x + 10, y + 4, x + 26, y + 18], fill=(240, 190, 60))
    elif kind == "netanyahu":
        skyband(d, x, y, w, h, (205, 220, 235), (245, 238, 215))
        d.rectangle([x + w // 2 - 34, y + 10, x + w // 2 + 34, y + h - 4], fill=(210, 200, 170), outline=PLUM_D)
        d.polygon([(x + w // 2 - 38, y + 10), (x + w // 2, y - 2), (x + w // 2 + 38, y + 10)], fill=(150, 130, 110))
        for cx in range(x + w // 2 - 28, x + w // 2 + 28, 12):
            d.rectangle([cx, y + 14, cx + 5, y + h - 8], fill=(245, 240, 225), outline=PLUM_D)
        d.rectangle([x + w // 2 - 6, y + h - 8, x + w // 2 + 6, y + h - 4], fill=PLUM_D)
    elif kind == "marsa":
        skyband(d, x, y, w, h, (190, 215, 230), (235, 240, 242))
        d.rectangle([x, y + h - 12, x + w, y + h], fill=SEA)
        d.rectangle([x + 12, y + h - 22, x + w - 60, y + h - 12], fill=(150, 60, 50), outline=PLUM_D)
        for cx in range(x + 18, x + w - 64, 10):
            d.rectangle([cx, y + h - 20, cx + 5, y + h - 16], fill=(250, 240, 220))
        d.rectangle([x + w - 56, y + h - 16, x + w - 8, y + h - 10], fill=(60, 60, 70), outline=PLUM_D)
        d.line([(x + w - 40, y + h - 16), (x + w - 40, y + 6)], fill=INK, width=1)
        d.polygon([(x + w - 40, y + 6), (x + w - 28, y + 12), (x + w - 40, y + 12)], fill=RED)
    elif kind == "tirana":
        skyband(d, x, y, w, h, (215, 205, 190), (245, 235, 215))
        building(d, x + 8, y + h - 24, 18, 24, (150, 130, 120))
        building(d, x + w - 28, y + h - 18, 18, 18, (140, 135, 145))
        crowd(d, x + 30, y + h - 12, w - 60, 10, 26, [RED, PLUM, INK, GOLD, BLUE])
        d.ellipse([x + w // 2 - 8, y + 2, x + w // 2 + 8, y + 12], fill=(200, 200, 195))
        d.ellipse([x + w // 2 - 4, y + 6, x + w // 2 + 12, y + 16], fill=(215, 210, 200))
    elif kind == "macys":
        skyband(d, x, y, w, h, (190, 220, 240), (250, 240, 210))
        building(d, x + 6, y + h - 18, 14, 18, (150, 130, 140))
        building(d, x + w - 22, y + h - 22, 14, 22, (140, 140, 150))
        for i, (bx, bc) in enumerate([(x + 40, RED), (x + w // 2 - 8, GOLD), (x + w - 58, BLUE)]):
            d.ellipse([bx, y + 2, bx + 16, y + 12], fill=bc, outline=PLUM_D)
            d.line([(bx + 8, y + 12), (bx + 8, y + h - 6)], fill=INK, width=1)
        d.rectangle([x, y + h - 6, x + w, y + h], fill=(110, 105, 100))
    elif kind == "crete":
        skyband(d, x, y, w, h, (185, 215, 232), (235, 240, 244))
        d.rectangle([x, y + h - 12, x + w, y + h], fill=SEA)
        for wy in range(y + h - 11, y + h, 3):
            d.line([(x, wy), (x + w, wy)], fill=(205, 228, 242))
        d.polygon([(x + w // 2 - 26, y + h - 12), (x + w // 2 + 26, y + h - 12), (x + w // 2 + 14, y + h - 4), (x + w // 2 - 14, y + h - 4)], fill=(255, 255, 255), outline=PLUM_D)
        d.line([(x + w // 2, y + h - 12), (x + w // 2, y + 2)], fill=INK, width=1)
        d.polygon([(x + w // 2, y + 2), (x + w // 2 + 12, y + 8), (x + w // 2, y + 8)], fill=RED)
        d.ellipse([x + 12, y + 4, x + 24, y + 16], fill=(255, 255, 255), outline=RED, width=2)
        d.ellipse([x + 16, y + 8, x + 20, y + 12], fill=RED)
    elif kind == "saudi":
        skyband(d, x, y, w, h, (42, 56, 90), (74, 29, 74), night=True)
        building(d, x + 8, y + h - 22, 16, 22, (35, 35, 55))
        building(d, x + w - 26, y + h - 18, 16, 18, (40, 38, 60))
        mx, my = x + w // 2, y + 8
        for k in range(8):
            ang = k * 3.14159 / 4
            d.line([(mx, my), (mx + 13 * math.cos(ang), my + 13 * math.sin(ang))], fill=GOLD_L, width=2)
        d.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=GOLD_L)
        d.line([(x + 20, y + h - 4), (mx, my)], fill=(200, 200, 220), width=1)
        d.line([(x + w - 20, y + h - 4), (mx, my)], fill=(200, 200, 220), width=1)
    elif kind == "algeria":
        skyband(d, x, y, w, h, (240, 225, 195), (250, 242, 220))
        d.ellipse([x + w - 24, y + 4, x + w - 10, y + 18], fill=(240, 190, 60))
        d.rectangle([x + w // 2 - 12, y + h - 18, x + w // 2 + 12, y + h - 2], fill=(201, 162, 39), outline=PLUM_D)
        d.rectangle([x + w // 2 - 8, y + h - 18, x + w // 2 + 2, y + h - 12], fill=(255, 255, 255))
        d.rectangle([x + 10, y + h - 14, x + 30, y + h - 2], fill=(220, 210, 190), outline=PLUM_D)
        d.rectangle([x + w - 40, y + h - 14, x + w - 20, y + h - 2], fill=(210, 200, 180), outline=PLUM_D)
        crowd(d, x + 40, y + h - 10, w - 80, 8, 16, [GREEN, RED, PLUM, INK])
    else:
        skyband(d, x, y, w, h, SKY, CREAM_D)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 6], fill=GOLD)
d.rectangle([0, 6, W, 7], fill=PLUM)

# ---- Masthead ----
t = "THE WORLD IN ONE DAY"
f = serif_b(40)
d.text(((W - d.textlength(t, font=f)) / 2, 10), t, font=f, fill=PLUM)
sub = "Saturday 28 November 2026  \u2022  43 STORIES  \u2022  11 REGIONS  \u2022  ALL TIMES UTC"
f2 = sans_b(13)
d.text(((W - d.textlength(sub, font=f2)) / 2, 58), sub, font=f2, fill=PLUM)
d.rectangle([10, 80, W - 10, 82], fill=GOLD)

# ---- Stat strip: 6 big numbers, full width ----
STATS = [("10", "DEAD IN KUNAR"), ("110", "HURT IN KUNAR"), ("781.312", "VOTES FOR CHIANG"), ("53,7%", "CHIANG IN TAIPEI"), ("1.246", "DRONES CLAIMED"), ("18\u20133", "ITLOS: ARGENTINA LOSES")]
d.rectangle([10, 86, W - 10, 138], fill=PLUM)
for i, (num, lab) in enumerate(STATS):
    cx = 10 + i * 167 + 83
    fn, fl = serif_b(26), sans_b(8)
    d.text((cx - d.textlength(num, font=fn) / 2, 90), num, font=fn, fill=GOLD_L)
    d.text((cx - d.textlength(lab, font=fl) / 2, 122), lab, font=fl, fill=(235, 225, 235))
    if i: d.line([(10 + i * 167, 92), (10 + i * 167, 132)], fill=(120, 80, 120))

# ---- Deck: 3 canon stories ----
deck = "Kunar school blast kills 10  \u2022  Taiwan votes KMT 11, DPP 10  \u2022  Russia claims 1,246 drones down"
fd = serif_i(13)
d.text(((W - d.textlength(deck, font=fd)) / 2, 143), deck, font=fd, fill=RED)
d.line([(10, 162), (W - 10, 162)], fill=PLUM, width=1)

# ---- Hero trio ----
HEROES = [
    ("1", "taiwan", "TAIWAN VOTES: KMT 11, DPP 10, IND 1", "53,7%", "Chiang re-elected Taipei mayor, 781,312 votes. Nuclear Yes 7,434,677 = 61,99%; turnout 62,79%.", "WHY: DPP doubles its seats despite losing Taipei.", "CNA / Focus Taiwan", "CONFIRMED"),
    ("2", "kunar", "SCHOOL BLAST KILLS 10 IN KUNAR", "10 DEAD", "Blast at a school in Andar Ser, Asadabad, ~05:30 UTC; 110 hurt, most of them children.", "WHY: Most of those wounded were children.", "AP / CNN", "CONFIRMED"),
    ("3", "russia", "RUSSIA CLAIMS 1,246 DRONES DOWN", "1,246", "Moscow claims a near-record nightly toll. Kyiv: 162 Russian drones, 141 downed; at least 10 killed.", "WHY: Ukraine reports civilian deaths as strikes intensify.", "AP / Reuters", "CLAIM"),
]
HY, HH, HW = 166, 168, 329
for i, (num, kind, head, big, body, why, src, conf) in enumerate(HEROES):
    hx = 10 + i * (HW + 8)
    d.rectangle([hx, HY, hx + HW, HY + HH], outline=PLUM, width=1, fill=(255, 255, 255))
    scene(d, kind, hx + 1, HY + 1, HW - 2, 74)
    pill(d, hx + 6, HY + 6, num, sans_b(11), (255, 255, 255), PLUM)
    bf = serif_b(19)
    bw = d.textlength(big, font=bf)
    d.rounded_rectangle([hx + HW - bw - 18, HY + 52, hx + HW - 6, HY + 74], radius=4, fill=PLUM)
    d.text((hx + HW - bw - 12, HY + 55), big, font=bf, fill=GOLD_L)
    lines = wrap(d, head, sans_b(13), HW - 14)
    yy = HY + 80
    for ln in lines[:2]:
        d.text((hx + 7, yy), ln, font=sans_b(13), fill=PLUM); yy += 15
    bl = wrap(d, body, sans(10), HW - 14)
    for ln in bl[:2]:
        d.text((hx + 7, yy), ln, font=sans(10), fill=INK); yy += 12
    wl = wrap(d, why, serif_i(10), HW - 14)
    for ln in wl[:1]:
        d.text((hx + 7, yy), ln, font=serif_i(10), fill=RED); yy += 12
    d.text((hx + 7, HY + HH - 13), src, font=sans(8), fill=GREY)
    conf_pill(d, hx + HW - 72, HY + HH - 15, conf)

# ---- Region bar, counted ----
REGIONS = "SOUTH ASIA 1  \u2022  EAST ASIA 6  \u2022  EUROPE 4  \u2022  SE ASIA 1  \u2022  N. AMERICA 4  \u2022  OCEANIA 1  \u2022  S. AMERICA 3  \u2022  MIDDLE EAST 4  \u2022  AFRICA 2  \u2022  SPORT 7  \u2022  MARKETS 10"
d.rectangle([10, 338, W - 10, 358], fill=GOLD_L)
fr = sans_b(10)
d.text(((W - d.textlength(REGIONS, font=fr)) / 2, 344), REGIONS, font=fr, fill=PLUM)

# ---- UTC strip, 7 exact times ----
UTC = [("05:30", "KUNAR"), ("06:30", "MARSA VIRGO"), ("13:15", "KAMCHATKA"), ("13:30", "MACY'S"), ("16:21", "TAIWAN FINAL"), ("17:30", "LA QUAKE"), ("22:13", "PALMEIRAS")]
d.rectangle([10, 362, W - 10, 380], fill=CREAM_D)
for i, (tm, lab) in enumerate(UTC):
    cx = 10 + i * 143 + 71
    s = tm + "  " + lab
    fs = sans_b(10)
    d.text((cx - d.textlength(s, font=fs) / 2, 367), s, font=fs, fill=PLUM_D)
    if i: d.line([(10 + i * 143, 365), (10 + i * 143, 377)], fill=GOLD)

# ---- Cards 4-15 ----
CARDS = [
    ("4", "victoria", "LABOR FALLS AFTER 12 YEARS", "Wilson, 36, premier No. 51, first woman elected.", "WHY: A 12-year government ends in one night.", "Reuters / ABC", "CONFIRMED", "see 1"),
    ("5", "myanmar", "WEDDING HALL HIT, 21 DEAD", "Moe Bye wedding hit; 21 dead, incl. 5 children.", "WHY: A celebration becomes a mass-casualty strike.", "Reuters / BBC", "CONFIRMED", "see 2"),
    ("6", "kamchatka", "KAMCHATKA SHAKEN BY M6.7", "62 km from Yelizovo, 188 km deep; no tsunami.", "WHY: A deep quake, no tsunami, a shaken peninsula.", "USGS", "CONFIRMED", "see 7"),
    ("7", "la", "LA ROCKED BY M5.0 QUAKE", "Biggest near LA since 2014; 40+ aftershocks.", "WHY: The strongest shake in a decade for LA.", "USGS / CNN", "CONFIRMED", "see 6"),
    ("8", "falklands", "FALKLANDS OIL: ARGENTINA LOSES 18\u20133", "ITLOS rejects bid to halt Sea Lion drilling.", "WHY: Drilling can proceed; extraction from 2028.", "UN News / Reuters", "CONFIRMED", "see 15"),
    ("9", "netanyahu", "NETANYAHU OFFERS ROTATION", "PM offers Eisenkot first turn as premier.", "WHY: An offer, not yet a deal.", "CNN / Reuters", "REPORTED", "see 14"),
    ("10", "marsa", "PIRATES SEIZE MARSA VIRGO", "Pirates board 06:30 UTC; 19 crew safe in citadel.", "WHY: First Somali pirate attack staged from Yemen.", "UKMTO / AP", "CONFIRMED", "see 14"),
    ("11", "tirana", "TIRANA: 30 HURT IN STUDENT PROTEST", "Stones and petrol bombs on Independence Day.", "WHY: An Independence Day protest turns violent.", "Reuters / AP", "REPORTED", "see 4"),
    ("12", "macys", "MACY'S 100TH PARADE MARCHES", "Delayed a day by storms; 100 balloons, a record.", "WHY: A century-old parade, a day late.", "CNN / AP", "CONFIRMED", "see 7"),
    ("13", "crete", "CRETE: ~1,000 RESCUED AT SEA", "Coastguard saves ~1,000; two die off Gavdos.", "WHY: One day, a dozen rescues at sea.", "Reuters", "CONFIRMED", "see 10"),
    ("14", "saudi", "SAUDI INTERCEPTS HOUTHI MISSILE", "Cruise missile aimed at Riyadh downed overnight.", "WHY: The third Houthi weapon in 72 hours.", "Reuters", "REPORTED", "see 10"),
    ("15", "algeria", "ALGERIA VOTES IN LOCAL POLLS", "Local elections, turnout 21.9%.", "WHY: Low turnout in a nationwide local vote.", "APS / ANIE", "REPORTED", "see 8"),
]
CY, CH = 384, 87
for idx, (num, kind, head, body, why, src, conf, ref) in enumerate(CARDS):
    r, c = divmod(idx, 3)
    cx0, cy0 = 10 + c * (HW + 8), CY + r * CH
    d.rectangle([cx0, cy0, cx0 + HW, cy0 + CH - 2], outline=PLUM, width=1, fill=(255, 255, 255))
    scene(d, kind, cx0 + 1, cy0 + 1, HW - 2, 26)
    pill(d, cx0 + 5, cy0 + 5, num, sans_b(10), (255, 255, 255), PLUM)
    d.text((cx0 + 7, cy0 + 30), head, font=sans_b(11), fill=PLUM)
    d.text((cx0 + 7, cy0 + 45), body, font=sans(9), fill=INK)
    d.text((cx0 + 7, cy0 + 58), why, font=serif_i(9), fill=RED)
    d.text((cx0 + 7, cy0 + CH - 14), src + "  \u00b7  " + ref, font=sans(8), fill=GREY)
    conf_pill(d, cx0 + HW - 72, cy0 + CH - 16, conf)

# ---- World map + numbered pins ----
MY, MH, MW = 736, 86, 330
d.rectangle([10, MY, 10 + MW, MY + MH], outline=PLUM, width=1, fill=CREAM_D)
d.text((18, MY + 3), "THE WORLD AT A GLANCE", font=sans_b(9), fill=PLUM)
mx0, my0, mw, mh = 14, MY + 16, MW - 8, MH - 20
CONTINENTS = [
    [(0.02, 0.30), (0.10, 0.12), (0.20, 0.10), (0.26, 0.22), (0.22, 0.34), (0.14, 0.42), (0.06, 0.40)],
    [(0.24, 0.52), (0.30, 0.50), (0.33, 0.62), (0.29, 0.80), (0.25, 0.68)],
    [(0.46, 0.16), (0.54, 0.10), (0.60, 0.16), (0.58, 0.28), (0.50, 0.30), (0.46, 0.24)],
    [(0.48, 0.36), (0.56, 0.34), (0.60, 0.46), (0.56, 0.66), (0.51, 0.58), (0.47, 0.46)],
    [(0.60, 0.12), (0.72, 0.06), (0.86, 0.10), (0.97, 0.22), (0.90, 0.34), (0.78, 0.40), (0.70, 0.34), (0.62, 0.26)],
    [(0.84, 0.66), (0.92, 0.64), (0.94, 0.74), (0.86, 0.78), (0.83, 0.72)],
]
for poly in CONTINENTS:
    pts = [(mx0 + px * mw, my0 + py * mh) for px, py in poly]
    d.polygon(pts, fill=(196, 178, 150), outline=PLUM_D)
PINS = [("1", 0.82, 0.30), ("2", 0.68, 0.30), ("3", 0.58, 0.16), ("4", 0.88, 0.72), ("5", 0.74, 0.40), ("6", 0.93, 0.12), ("7", 0.08, 0.30), ("8", 0.28, 0.78), ("9", 0.60, 0.34), ("10", 0.63, 0.48), ("11", 0.55, 0.24), ("12", 0.16, 0.24), ("13", 0.56, 0.30)]
for n, px, py in PINS:
    cx, cy = mx0 + px * mw, my0 + py * mh
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED, outline=(255, 255, 255))
    d.text((cx - 2 if len(n) == 1 else cx - 4, cy - 4), n, font=sans_b(7), fill=(255, 255, 255))
LEGEND = ["1 Taipei", "2 Kunar", "3 Moscow", "4 Melbourne", "5 Moe Bye", "6 Kamchatka", "7 Los Angeles", "8 Port Stanley", "9 Jerusalem", "10 Gulf of Aden", "11 Tirana", "12 New York", "13 Crete"]
d.text((352, MY + 3), "13 PINS \u2014 WHERE IT HAPPENED", font=sans_b(9), fill=PLUM)
for i, item in enumerate(LEGEND):
    col, row = divmod(i, 5)
    lx, ly = 352 + col * 220, MY + 18 + row * 13
    d.text((lx, ly), item, font=sans(9), fill=INK)

# ---- ALSO: more of the day (28 items) ----
ALSO = [
    ("Tiangong handover \u2014 Shenzhou-23/24", "OFFICIAL"), ("Zeeshan Ali: 1st foreigner on Tiangong", "OFFICIAL"),
    ("Shenzhou-23 lands \u2014 Zhang, Li aboard", "OFFICIAL"), ("Zhu Yangzhu stays for 1-year tests", "OFFICIAL"),
    ("Malinin wins NHK Trophy \u2014 305.31", "CONFIRMED"), ("Malinin short WR 114.81 \u2014 Fri 27 Nov", "CONFIRMED"),
    ("Palmeiras win Libertadores 1\u20130", "CONFIRMED"), ("All Blacks beat England 26\u20138", "CONFIRMED"),
    ("Brentford stun Man Utd 4\u20130", "CONFIRMED"), ("Spain reach Davis Cup final", "CONFIRMED"),
    ("Alcaraz win streak reaches 15", "CONFIRMED"), ("Piura: record 143 mm rain in 24 h", "CONFIRMED"),
    ("Ecuador floods: 34 dead since Aug", "REPORTED"), ("191,000 still without power Sat", "CONFIRMED"),
    ("Norfolk: 39 water rescues", "CONFIRMED"), ("FAO/WFP: 16 hunger hotspots \u2014 Fri", "REPORTED"),
    ("China industrial profits +20.1%", "REPORTED"), ("S&P 500 7,297.49 (+1.60%) \u2014 Fri", "OFFICIAL"),
    ("Dow 50,774.94 \u2014 Fri close", "OFFICIAL"), ("Nasdaq 24,129.50 \u2014 Fri close", "OFFICIAL"),
    ("Gold $3,668.50 \u2014 Fri close", "OFFICIAL"), ("Brent $95.44 (\u20131.2%) \u2014 Fri", "OFFICIAL"),
    ("WTI $83.08 \u2014 Fri close", "OFFICIAL"), ("Gaza: 2 MSF guards killed \u2014 rep. Sat", "REPORTED"),
    ("Black Friday online $13.1bn", "REPORTED"), ("Thanksgiving online $7.1bn", "REPORTED"),
    ("Cyber Monday forecast $15.1bn", "REPORTED"), ("UK DWP confirms cyber attack", "REPORTED"),
]
AY = 826
d.text((10, AY), "ALSO \u2014 MORE OF THE DAY", font=sans_b(11), fill=PLUM)
d.line([(10, AY + 15), (W - 10, AY + 15)], fill=GOLD, width=1)
TAGC = {"OFFICIAL": BLUE, "CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIM": RED}
for i, (txt, tag) in enumerate(ALSO):
    col, row = divmod(i, 7)
    ax, ay = 10 + col * 253, AY + 19 + row * 12
    d.ellipse([ax, ay + 3, ax + 3, ay + 6], fill=PLUM)
    d.text((ax + 6, ay), txt, font=sans(8), fill=INK)
    tw = d.textlength(txt, font=sans(8))
    d.text((ax + 8 + tw, ay), "[" + tag + "]", font=sans_b(7), fill=TAGC[tag])

# ---- DATE CHECK (2 lines) ----
DY = 928
d.rectangle([10, DY, W - 10, DY + 36], outline=PLUM, width=1, fill=(255, 255, 255))
d.text((16, DY + 3), "DATE CHECK \u2014 LEFT OUT, NOT 28 NOV:  Flores M7.7 \u2014 Aug 2026  \u00b7  Pacific Archer attacked \u2014 26 Nov  \u00b7  Uganda Ebola trial \u2014 27 Nov  \u00b7  Peru helicopter crash \u2014 26 Nov  \u00b7  EU budget deal fails \u2014 27 Nov", font=sans(9), fill=INK)
d.text((16, DY + 19), "NOT YET:  Spain election \u2014 29 Nov  \u00b7  OPEC+ meeting \u2014 29 Nov  \u00b7  Qatar GP \u2014 29 Nov  \u00b7  Davis Cup final \u2014 29 Nov     Markets closed Saturday: no closing prices shown.", font=sans(9), fill=INK)

# ---- Footer: sources + confidence legend ----
FY = 972
d.text((10, FY), "Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 BBC \u00b7 CNN \u00b7 USGS \u00b7 CNA \u00b7 APS \u00b7 ANIE \u00b7 UKMTO \u00b7 Adobe \u00b7 UN News \u00b7 MSF", font=sans(9), fill=GREY)
d.text((10, FY + 13), "HOW SURE:  OFFICIAL = official count  \u00b7  CONFIRMED = several outlets  \u00b7  REPORTED = one outlet  \u00b7  CLAIM = one party's claim", font=sans(9), fill=GREY)
d.text((10, FY + 26), "THE WORLD IN ONE DAY \u2014 Saturday 28 November 2026 \u2014 Illustrated front page. All times UTC.", font=serif_i(9), fill=GREY)
d.rectangle([0, H - 4, W, H], fill=PLUM)

# ---- Paper texture, then save ----
noise = Image.effect_noise((W, H), 16).convert("RGB")
img = Image.blend(img, noise, 0.01)
img.save("entry.png")
print("saved entry.png", img.size)
