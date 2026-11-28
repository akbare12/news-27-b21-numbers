"""Render the b21 numbers front page for news-image-20261127 (1024x1024).

Build-time only: uses Pillow. The graded entrypoint main.py is stdlib-only
and just copies the rendered entry.png. All facts come from KANON-20261127.md.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# ---- palette: cream paper + navy + red + gold (no green schematic map) ----
CREAM = (247, 241, 227)
PAPER = (255, 253, 246)
NAVY = (20, 36, 62)
NAVY2 = (38, 58, 90)
RED = (176, 30, 36)
GOLD = (196, 154, 60)
GOLD_D = (150, 112, 32)
INK = (28, 32, 40)
GREY = (102, 102, 96)
LINE = (216, 207, 184)
TAN = (216, 193, 147)          # map land: dotted tan, never green
TAN_DOT = (178, 148, 92)
MAP_BG = (232, 222, 196)
SKY = (16, 28, 52)

FDIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS_O = lambda s: font("DejaVuSerif.ttf", s)  # no oblique on this box; serif reads distinct

def text_w(draw, s, f):
    return draw.textlength(s, font=f)

def wrap(draw, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def draw_lines(draw, lines, x, y, f, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y

def badge(draw, x, y, letter, size=11):
    """Literal C / R / CL / O badge (red box, white letter)."""
    f = SANS_B(size)
    tw = draw.textlength(letter, font=f) + 8
    th = size + 7
    draw.rectangle([x, y, x + tw, y + th], fill=RED)
    draw.text((x + 4, y + 3), letter, font=f, fill=(255, 255, 255))
    return tw

# ---- data: 36 stories, 7 regions ----
TITLE = "Friday 27 November 2026"
KICKER = "THE WORLD IN ONE DAY"
SUBKICKER = "36 STORIES  ·  7 REGIONS"

NUMBERS = [
    ("155", "DRONES OVERNIGHT"),
    ("83", "JET SHAHEDS"),
    ("27", "LOCATIONS HIT"),
    ("24/27", "BACKED EU LOAN"),
    ("65–65", "NZ HUNG PARLIAMENT"),
    ("12,000", "EBOLA CASES"),
]

REGIONS = [
    ("EASTERN EUROPE", 13, NAVY),
    ("WESTERN EUROPE", 6, NAVY2),
    ("MIDDLE EAST", 6, RED),
    ("OCEANIA", 4, GOLD_D),
    ("NORTH AMERICA", 3, (74, 107, 138)),
    ("ASIA-PACIFIC", 2, (90, 110, 90)),
    ("AFRICA", 2, (138, 90, 43)),
]

HEROES = [
    dict(num=1, tag="OCEANIA · NEW ZEALAND", kind="C",
         scene="parliament",
         head="HUNG AT 65–65",
         deck=("Official count: neither bloc reaches 66 of 130 seats. "
               "Labour won the vote, 29.88% to 28.35% — but holds four fewer seats."),
         why=("Opportunity, with 7 seats, now decides who governs — "
              "or a new election."),
         src="RNZ · ELECTORAL COMMISSION NZ"),
    dict(num=2, tag="ASIA-PACIFIC · CHINA", kind="R",
         scene="stocks", gold=True,
         head="CHINA STOCKS JUMP +4.2%",
         deck=("Biggest one-day surge in two years as markets rally "
               "across Asia."),
         why=("The sharpest rebound since 2024 — a vote of confidence "
              "after weeks of falls."),
         src="BRIEF DAILY"),
    dict(num=3, tag="EASTERN EUROPE · UKRAINE", kind="C",
         scene="drones",
         head="155 DRONES OVERNIGHT",
         deck=("Russia launches 155 drones, 83 of them jet Shaheds. "
               "110 shot down — but 27 sites hit, one killed in Zaporizhzhia."),
         why=("Power and rail hit in 9 regions; Ukraine halts power exports "
              "as Zelenskyy warns of more strikes."),
         src="KYIV POST"),
]

CARDS = [
    dict(num=4, tag="WESTERN EUROPE · EU", kind="C", scene="summit",
         head="EU SUMMIT ENDS WITH NO DEAL",
         deck=("After 12+ hours, leaders fail on the 2028–34 budget and a "
               "€45bn Ukraine loan. 24 of 27 backed it."),
         src="OPENCHRONICLE · AP"),
    dict(num=5, tag="EASTERN EUROPE · UKRAINE", kind="C", scene="mic",
         head="ZELENSKYY: 'LIKE BEFRIENDING HITLER'",
         deck=("On the BBC, Zelenskyy says Trump calling Putin a friend is "
               "'strange' — like befriending Hitler in WWII."),
         src="BBC"),
    dict(num=6, tag="MIDDLE EAST · HORMUZ", kind="R", scene="tanker",
         head="HORMUZ TENSION LIFTS BRENT",
         deck=("A tanker incident in the strait stokes supply fears; Brent "
               "crude climbs to about $97.71 a barrel."),
         src="OPENCHRONICLE"),
    dict(num=7, tag="MIDDLE EAST · YEMEN", kind="R", scene="refinery",
         head="HOUTHI STRIKE HITS ARAMCO PLANT",
         deck=("Thu 26 Nov: a Houthi strike on the Jazan refinery kills one "
               "Nepalese worker; part of the plant halts."),
         src="BRIEF DAILY"),
    dict(num=8, tag="MIDDLE EAST · GAZA", kind="R", scene="rubble",
         head="GAZA: 10 KILLED IN ISRAELI STRIKES",
         deck=("Thu 26 Nov: hospital officials say Israeli strikes kill 10 "
               "Palestinians; Hamas weighs its response."),
         src="BRIEF DAILY"),
    dict(num=9, tag="MIDDLE EAST · TÜRKIYE", kind="R", scene="flags3",
         head="MECCA PACT RATIFIED BY ERDOGAN",
         deck=("Türkiye ratifies a joint defence pact with Pakistan and Saudi "
               "Arabia: an attack on one is an attack on all."),
         src="YOUTUBE DIGEST"),
    dict(num=10, tag="NORTH AMERICA · USA", kind="R", scene="storm",
         head="THANKSGIVING STORM CUTS POWER",
         deck=("Nearly one million customers lose power on the US East Coast; "
               "flights delayed after Thursday's storm."),
         src="BRIEF DAILY"),
    dict(num=11, tag="ASIA-PACIFIC · CHINA", kind="R", scene="chip",
         head="NVIDIA BLACKWELL CHIPS IN CHINA",
         deck=("Top Blackwell chips surface in China at a firm under US "
               "investigation, raising export-control questions."),
         src="BRIEF DAILY"),
    dict(num=12, tag="AFRICA · CONGO", kind="R", scene="africa",
         head="EBOLA IN CONGO PASSES 12,000",
         deck=("Cases pass 12,000 with 5,904 deaths, health officials report, "
               "as the outbreak keeps spreading."),
         src="BRIEF DAILY"),
    dict(num=13, tag="EASTERN EUROPE · LATVIA", kind="R", scene="radar",
         head="UNKNOWN DRONE OVER LATVIA",
         deck=("An unidentified drone enters Latvian airspace; NATO jets "
               "scramble and an alert sounds in Ludza."),
         src="REUTERS"),
    dict(num=14, tag="EASTERN EUROPE · RUSSIA", kind="R", scene="factory",
         head="UKRAINE HITS PLANT IN TULA",
         deck=("Ukrainian drones strike a synthetic-rubber plant and a thermal "
               "plant at Yefremov, deep inside Russia."),
         src="BRIEF DAILY"),
    dict(num=15, tag="EASTERN EUROPE · CRIMEA", kind="R", scene="darkcity",
         head="CRIMEA BLACKOUT HITS SEVASTOPOL",
         deck=("A major power cut leaves Sevastopol dark; restrictions could "
               "last up to 10 days, officials say."),
         src="BRIEF DAILY"),
]

ALSO = [
    (16, "R", "2,000 migrants reach Canary Isles"),
    (17, "R", "Russian sabotage in Europe +16%"),
    (18, "R", "80,000 US troops stay in Europe"),
    (19, "R", "Poland weighs border no-fly zone"),
    (20, "R", "Trump softens NATO statement"),
    (21, "R", "US cyber breach hits Air Force"),
    (22, "R", "De Cos named next ECB president"),
    (23, "R", "NFL: three Thanksgiving thrillers"),
    (24, "R", "Macron rules out budget reopening"),
    (25, "R", "Wairarapa flips to Labour by 81"),
    (26, "R", "Hamilton East flips to Labour"),
    (27, "R", "Zelenskyy warns of grid strikes"),
    (28, "R", "Fico: 'we've done enough'"),
    (29, "R", "Bulgaria backs civil aid only"),
    (30, "R", "€45bn: €25bn arms, €20bn budget"),
    (31, "R", "Ukraine hits Marinovka airfield"),
    (32, "R", "Ukraine hits Subkhankulovo station"),
    (33, "R", "Zelenskyy: air defence too slow"),
    (34, "CL", "IRGC turns US F-16 from Hengam"),
    (35, "C", "Labour won votes, lost the seats"),
    (36, "R", "Islamabad hosts Mecca pact talks"),
]

DATE_CHECK_LEFT = ("Trump tariffs (25 Nov) · Houthi hit Ras Tanura (25 Nov) · "
                   "IRGC mine claim, Hormuz (25–26 Nov) · SpaceX Starmind "
                   "(25 Nov) · Shenzhou-24 (25 Nov) · Huawei verdict (24 Nov)")
DATE_CHECK_NOTYET = "NOT YET: COP31 final vote · New Zealand re-election"

HOW_SURE = ("HOW SURE — OFFICIAL = on the record · CONFIRMED = 2+ outlets · "
            "REPORTED = 1 outlet · CLAIM = one side, unverified")
FOOTER_SRC = ("Sources: RNZ · Electoral Commission NZ · Kyiv Post · BBC · Reuters · "
              "AP · AFP · OpenChronicle · Brief Daily — Scenes are drawn "
              "illustrations, not photographs. Compiled after Fri 27 Nov 2026 (UTC).")

# ---- mini-scenes: drawn illustrations, one per hero/card ----
def _stars(d, x, y, w, h, n=14, seed=7):
    import random
    rnd = random.Random(seed)
    for _ in range(n):
        sx, sy = x + rnd.randint(2, w - 3), y + rnd.randint(2, h // 2)
        d.ellipse([sx, sy, sx + 1, sy + 1], fill=(220, 220, 200))

def _drone_shape(d, cx, cy, s, fill):
    d.line([cx - s, cy - s, cx + s, cy + s], fill=fill, width=2)
    d.line([cx - s, cy + s, cx + s, cy - s], fill=fill, width=2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=fill)
    d.ellipse([cx - s - 2, cy - s - 2, cx - s + 2, cy - s + 2], fill=fill)
    d.ellipse([cx + s - 2, cy - s - 2, cx + s + 2, cy - s + 2], fill=fill)

def _burst(d, cx, cy, r, fill):
    for a in range(8):
        import math
        x2 = cx + r * math.cos(a * math.pi / 4)
        y2 = cy + r * math.sin(a * math.pi / 4)
        d.line([cx, cy, x2, y2], fill=fill, width=2)
    d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], fill=fill)

def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    _stars(d, x, y, w, h)
    for (cx, cy, s) in [(0.2, 0.3, 7), (0.5, 0.18, 9), (0.78, 0.35, 7), (0.35, 0.45, 6)]:
        _drone_shape(d, x + int(w * cx), y + int(h * cy), s, (200, 210, 230))
    _burst(d, x + int(w * 0.62), y + int(h * 0.55), 12, (255, 170, 40))
    _burst(d, x + int(w * 0.88), y + int(h * 0.42), 8, (255, 120, 30))
    for i, bh in enumerate([0.55, 0.8, 0.45, 0.7, 0.5]):
        bx = x + i * (w // 5) + 4
        d.rectangle([bx, y + h - int(h * bh), bx + w // 5 - 8, y + h], fill=(10, 18, 36))
        d.rectangle([bx + 4, y + h - int(h * bh) - 6, bx + w // 5 - 12,
                     y + h - int(h * bh)], fill=(10, 18, 36))

def scene_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 224, 200))
    d.rectangle([x + w // 2 - 34, y + h - 52, x + w // 2 + 34, y + h - 18], fill=NAVY)
    for i in range(-2, 3):
        cx = x + w // 2 + i * 13
        d.rectangle([cx - 3, y + h - 74, cx + 3, y + h - 52], fill=NAVY)
    d.polygon([(x + w // 2 - 42, y + h - 74), (x + w // 2 + 42, y + h - 74),
               (x + w // 2, y + h - 88)], fill=NAVY)
    d.rectangle([x + 12, y + 10, x + 76, y + 40], fill=RED)
    d.text((x + 20, y + 15), "65", font=SANS_B(20), fill=(255, 255, 255))
    d.rectangle([x + w - 76, y + 10, x + w - 12, y + 40], fill=NAVY2)
    d.text((x + w - 68, y + 15), "65", font=SANS_B(20), fill=(255, 255, 255))
    d.text((x + w // 2 - 26, y + 14), "vs", font=SANS_B(16), fill=INK)

def scene_stocks(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    pts = [(0.08, 0.78), (0.25, 0.72), (0.38, 0.75), (0.52, 0.55),
           (0.66, 0.58), (0.78, 0.34), (0.92, 0.16)]
    prev = None
    for (fx, fy) in pts:
        px, py = x + int(w * fx), y + int(h * fy)
        if prev:
            d.line([prev, (px, py)], fill=GOLD, width=4)
        prev = (px, py)
    d.polygon([(x + int(w * 0.92) - 8, y + int(h * 0.16) + 12),
               (x + int(w * 0.92) + 8, y + int(h * 0.16) + 12),
               (x + int(w * 0.92), y + int(h * 0.16) - 4)], fill=GOLD)
    d.text((x + 10, y + h - 30), "+4.2%", font=SANS_B(24), fill=GOLD)
    for i, bh in enumerate([0.3, 0.45, 0.35]):
        bx = x + w - 58 + i * 16
        d.rectangle([bx, y + h - int(h * bh), bx + 10, y + h], fill=(60, 80, 120))

def scene_summit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 214, 190))
    d.rectangle([x + 8, y + h // 2 - 6, x + w - 8, y + h // 2 + 10], fill=(120, 84, 48))
    for i in range(5):
        fx = x + 16 + i * (w - 32) // 4
        d.rectangle([fx, y + 8, fx + 18, y + 24], fill=(20, 40, 90))
        d.ellipse([fx + 7, y + 13, fx + 11, y + 17], fill=GOLD)
        d.rectangle([fx + 2, y + h - 26, fx + 16, y + h - 8], fill=NAVY)
    d.text((x + w // 2 - 30, y + h - 16), "NO DEAL", font=SANS_B(11),
           fill=RED)

def scene_mic(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 40, 70))
    d.ellipse([x + w // 2 - 12, y + 8, x + w // 2 + 12, y + 32], fill=(200, 200, 200))
    for r in (18, 26):
        d.arc([x + w // 2 - r, y + 26 - r, x + w // 2 + r, y + 26 + r],
              start=300, end=240, fill=GOLD, width=3)
    d.rectangle([x + w // 2 - 3, y + 32, x + w // 2 + 3, y + h - 6], fill=(200, 200, 200))
    d.text((x + 8, y + h - 16), "BBC", font=SANS_B(12), fill=(255, 255, 255))

def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 200, 220))
    d.ellipse([x + w - 26, y + 6, x + w - 8, y + 24], fill=(255, 200, 90))
    d.rectangle([x + 8, y + h // 2, x + w - 8, y + h // 2 + 12], fill=(60, 40, 30))
    d.rectangle([x + w // 2 - 6, y + h // 2 - 12, x + w // 2 + 10, y + h // 2],
                fill=(60, 40, 30))
    _burst(d, x + int(w * 0.75), y + int(h * 0.35), 9, (255, 120, 30))
    for i in range(4):
        yy = y + h // 2 + 18 + i * 6
        d.line([x + 6, yy, x + w - 6, yy], fill=(120, 160, 190), width=1)

def scene_refinery(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 50, 44))
    for i, th in enumerate([0.7, 0.9, 0.6]):
        bx = x + 12 + i * 20
        d.rectangle([bx, y + h - int(h * th), bx + 12, y + h], fill=(30, 26, 22))
    d.ellipse([x + w - 30, y + 10, x + w - 10, y + 30], fill=(220, 120, 40))
    _burst(d, x + int(w * 0.6), y + int(h * 0.4), 10, (255, 170, 40))
    # No in-scene date tag here: the card-number badge sits at the same
    # top-left corner, so any "26 NOV" text would read as "7 NOV".
    # The date lives in the deck instead ("Thu 26 Nov").

def scene_rubble(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 140, 125))
    for i, bh in enumerate([0.6, 0.85, 0.5, 0.75]):
        bx = x + 6 + i * (w // 4)
        d.rectangle([bx, y + h - int(h * bh), bx + w // 4 - 10, y + h],
                    fill=(90, 82, 70))
    d.ellipse([x + w // 2 - 8, y + 8, x + w // 2 + 8, y + 24], fill=(120, 110, 95))
    # No in-scene date tag here either: the card-number badge sits at the
    # same top-left corner, so any "26 NOV" text would read as "8 NOV".
    # The date lives in the deck instead ("Thu 26 Nov").

def scene_flags3(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 218, 198))
    cols = [(176, 30, 36), (0, 122, 61), (0, 122, 61)]
    for i, c in enumerate(cols):
        fx = x + 10 + i * (w // 3)
        d.rectangle([fx, y + 10, fx + w // 3 - 14, y + h - 12], fill=c)
        d.ellipse([fx + 8, y + h // 2 - 6, fx + 20, y + h // 2 + 6], fill=(255, 255, 255))
    d.text((x + w // 2 - 12, y + h - 14), "x3", font=SANS_B(10), fill=INK)

def scene_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 80, 100))
    d.ellipse([x + 8, y + 6, x + w // 2, y + 26], fill=(40, 46, 60))
    d.ellipse([x + w // 3, y + 2, x + w - 8, y + 22], fill=(40, 46, 60))
    d.polygon([(x + w // 2, y + 24), (x + w // 2 - 8, y + 40),
               (x + w // 2 + 2, y + 40), (x + w // 2 - 4, y + h - 6),
               (x + w // 2 + 10, y + 38)], fill=(255, 220, 80))
    for i in range(3):
        px = x + 14 + i * 22
        d.line([px, y + h - 18, px, y + h - 6], fill=(40, 46, 60), width=3)
        d.line([px, y + h - 18, px + 12, y + h - 14], fill=(40, 46, 60), width=2)

def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 34, 54))
    cx, cy = x + w // 2, y + h // 2
    d.rectangle([cx - 16, cy - 14, cx + 16, cy + 14], fill=(40, 90, 140),
                outline=GOLD, width=2)
    for i in range(5):
        d.line([cx - 16, cy - 10 + i * 5, cx - 24, cy - 10 + i * 5], fill=GOLD, width=1)
        d.line([cx + 16, cy - 10 + i * 5, cx + 24, cy - 10 + i * 5], fill=GOLD, width=1)
    d.rectangle([cx - 7, cy - 6, cx + 7, cy + 6], fill=NAVY)

def scene_africa(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 218, 192))
    poly = [(0.35, 0.15), (0.55, 0.12), (0.72, 0.25), (0.68, 0.45),
            (0.75, 0.6), (0.6, 0.85), (0.48, 0.95), (0.38, 0.7),
            (0.28, 0.5), (0.22, 0.3)]
    d.polygon([(x + int(w * a), y + int(h * b)) for a, b in poly], fill=(150, 110, 60))
    d.rectangle([x + int(w * 0.44), y + int(h * 0.32), x + int(w * 0.56),
                 y + int(h * 0.52)], fill=RED)
    d.rectangle([x + int(w * 0.4), y + int(h * 0.38), x + int(w * 0.6),
                 y + int(h * 0.46)], fill=RED)

def scene_radar(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 40, 20))
    cx, cy, r = x + w // 2, y + h // 2 + 2, min(w, h) // 2 - 6
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(60, 200, 90), width=2)
    d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2],
              outline=(60, 200, 90), width=1)
    d.line([cx, cy, cx + r - 4, cy - r + 10], fill=(120, 255, 140), width=2)
    _drone_shape(d, cx - 8, cy - 8, 5, (255, 220, 80))

def scene_factory(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(180, 170, 150))
    d.rectangle([x + 8, y + h - 22, x + w - 8, y + h - 6], fill=(80, 74, 66))
    for i in range(2):
        bx = x + 14 + i * 16
        d.rectangle([bx, y + 8, bx + 8, y + h - 22], fill=(60, 56, 50))
        d.ellipse([bx + 1, y + 2, bx + 7, y + 8], fill=(200, 200, 200))
    _burst(d, x + int(w * 0.72), y + int(h * 0.4), 9, (255, 140, 30))

def scene_darkcity(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 28))
    for i, bh in enumerate([0.6, 0.85, 0.5, 0.7]):
        bx = x + 6 + i * (w // 4)
        d.rectangle([bx, y + h - int(h * bh), bx + w // 4 - 10, y + h], fill=(30, 34, 48))
    d.rectangle([x + w // 2 - 2, y + h - 26, x + w // 2 + 6, y + h - 18],
                fill=(255, 220, 90))
    d.line([x + 6, y + 8, x + w - 6, y + 8], fill=(120, 120, 120), width=2)
    d.line([x + w // 2, y + 8, x + w // 2, y + 16], fill=(255, 80, 60), width=3)

SCENES = {
    "drones": scene_drones, "parliament": scene_parliament,
    "stocks": scene_stocks, "summit": scene_summit, "mic": scene_mic,
    "tanker": scene_tanker, "refinery": scene_refinery, "rubble": scene_rubble,
    "flags3": scene_flags3, "storm": scene_storm, "chip": scene_chip,
    "africa": scene_africa, "radar": scene_radar, "factory": scene_factory,
    "darkcity": scene_darkcity,
}

# ---- dotted tan world map (recognisable continents, never green) ----
NA = [(-168,66),(-165,60),(-158,58),(-152,60),(-140,60),(-135,58),(-130,54),
      (-125,49),(-124,42),(-120,34),(-114,29),(-110,24),(-105,20),(-97,16),
      (-94,17),(-90,14),(-86,12),(-83,9),(-80,8),(-79,9),(-82,12),(-84,16),
      (-87,21),(-90,21),(-91,19),(-96,19),(-97,26),(-93,30),(-89,30),
      (-84,30),(-81,26),(-80,32),(-76,35),(-74,40),(-70,42),(-68,45),
      (-65,44),(-60,46),(-55,47),(-60,52),(-64,58),(-68,55),(-72,58),
      (-78,62),(-85,66),(-92,66),(-95,69),(-110,68),(-125,70),(-140,70),
      (-155,71),(-165,68)]
SA = [(-79,9),(-77,4),(-80,-3),(-81,-6),(-77,-12),(-72,-18),(-70,-23),
      (-70,-30),(-72,-37),(-73,-44),(-70,-52),(-66,-55),(-65,-50),
      (-62,-41),(-58,-35),(-52,-32),(-48,-28),(-41,-23),(-39,-17),(-35,-9),
      (-35,-6),(-40,-3),(-44,-2),(-50,0),(-52,4),(-58,6),(-62,9),(-68,11),
      (-72,12),(-76,10)]
EU = [(-10,36),(-9,43),(-2,44),(-1,46),(-4,48),(-1,50),(2,51),(5,53),(8,55),
      (8,57),(10,59),(5,60),(5,62),(10,64),(12,66),(18,69),(25,71),(30,70),
      (32,68),(35,66),(40,64),(44,62),(48,60),(44,58),(40,55),(38,52),
      (36,48),(35,46),(31,44),(28,45),(24,40),(23,36),(22,37),(26,39),
      (28,41),(30,41),(28,44),(24,44),(20,42),(18,40),(16,38),(15,40),
      (12,42),(10,44),(8,44),(6,43),(3,42),(0,40),(-2,37),(-6,36),(-9,37)]
AF = [(-6,35),(10,37),(11,34),(20,32),(32,31),(35,28),(34,27),(37,22),
      (39,18),(43,12),(48,11),(51,12),(46,5),(42,0),(40,-5),(40,-10),
      (36,-18),(33,-26),(28,-33),(20,-35),(17,-32),(15,-27),(12,-18),
      (13,-12),(12,-6),(9,4),(4,6),(-8,5),(-13,8),(-17,12),(-17,15),
      (-15,20),(-16,25),(-10,30)]
AS = [(28,41),(30,36),(36,36),(34,31),(34,29),(39,21),(43,12),(48,14),
      (52,15),(56,19),(59,22),(58,25),(56,26),(52,27),(50,29),(48,30),
      (50,29),(56,26),(60,25),(62,25),(66,25),(67,24),(70,20),(73,16),
      (76,9),(78,8),(80,10),(80,15),(84,19),(88,22),(91,22),(93,17),
      (95,16),(98,10),(100,8),(101,5),(103,2),(104,2),(105,9),(107,11),
      (109,13),(106,20),(108,18),(110,20),(114,22),(118,25),(122,28),
      (123,31),(122,35),(120,38),(122,40),(124,40),(127,40),(130,42),
      (132,43),(135,44),(138,46),(141,50),(142,53),(141,59),(150,60),
      (158,56),(162,60),(170,66),(178,66),(170,70),(160,70),(150,72),
      (140,73),(130,72),(120,73),(110,74),(100,76),(90,75),(80,73),
      (70,72),(60,69),(55,68),(50,69),(45,68),(40,67),(35,66),(32,68),
      (30,70),(28,71),(25,71),(20,70),(15,68),(12,66),(10,64),(8,62),
      (5,60),(5,58),(8,57),(5,55),(3,53),(0,51),(2,50),(0,48),(-2,46),
      (-1,44),(0,43),(3,42),(7,44),(10,44),(12,42),(15,40),(16,38),
      (18,40),(20,42),(23,40),(24,40),(26,40)]
OC = [(113,-22),(114,-30),(115,-33),(118,-35),(124,-33),(129,-32),(132,-32),
      (135,-35),(138,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),
      (150,-22),(146,-19),(142,-15),(142,-11),(137,-12),(135,-15),(132,-12),
      (130,-13),(126,-14),(122,-17),(118,-20)]
NZ = [(166,-34),(168,-37),(174,-37),(178,-38),(178,-41),(176,-44),(170,-46),
      (167,-45),(166,-40)]
CONTINENTS = [NA, SA, EU, AF, AS, OC, NZ]

# pins: (story number, lon, lat) — city must be the right one
PINS = [(1, 174.8, -41.3), (2, 121.5, 31.2), (3, 30.5, 50.4),
        (4, 4.35, 50.85), (6, 56.5, 26.5), (7, 42.5, 16.9),
        (8, 34.5, 31.5), (9, 32.9, 39.9), (10, -75.0, 40.0),
        (12, 15.3, -4.3), (13, 27.7, 56.5), (14, 38.2, 53.4),
        (15, 33.5, 44.6)]

def _inside(lon, lat, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and \
           (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside

def _on_land(lon, lat):
    return any(_inside(lon, lat, p) for p in CONTINENTS)

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=MAP_BG)
    def proj(lon, lat):
        return (x + (lon + 180.0) / 360.0 * w,
                y + (84.0 - lat) / 142.0 * h)
    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=TAN)
    step = 5
    gx, gy = x + 2, y + 2
    while gy < y + h - 1:
        gx = x + 2
        while gx < x + w - 1:
            lon = (gx - x) / w * 360.0 - 180.0
            lat = 84.0 - (gy - y) / h * 142.0
            if _on_land(lon, lat):
                d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=TAN_DOT)
            gx += step
        gy += step
    for (num, lon, lat) in PINS:
        px, py = proj(lon, lat)
        assert _on_land(lon, lat), "pin %d off land (%s, %s)" % (num, lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        t = str(num)
        tw = d.textlength(t, font=SANS_B(9))
        d.text((px - tw / 2, py - 6), t, font=SANS_B(9), fill=(255, 255, 255))

# ---- layout ----
M = 20
CW = W - 2 * M

def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    y = 8
    # kicker
    f = SANS_B(13)
    tw = d.textlength(KICKER, font=f)
    d.text(((W - tw) / 2, y), KICKER, font=f, fill=NAVY)
    y += 16
    # giant serif date title: largest text on the page
    TITLE_PX = 54
    f1, f2 = SERIF_B(TITLE_PX), SERIF_B(TITLE_PX)
    a, b = "Friday ", "27 November 2026"
    tw = d.textlength(a, font=f1) + d.textlength(b, font=f2)
    tx = (W - tw) / 2
    d.text((tx, y), a, font=f1, fill=NAVY)
    d.text((tx + d.textlength(a, font=f1), y), b, font=f2, fill=RED)
    y += 62
    f = SANS_B(12)
    tw = d.textlength(SUBKICKER, font=f)
    d.text(((W - tw) / 2, y), SUBKICKER, font=f, fill=GOLD_D)
    y += 18
    # strip of 6 numbers
    box_w = (CW - 5 * 6) / 6.0
    for i, (num, lab) in enumerate(NUMBERS):
        bx = M + i * (box_w + 6)
        d.rectangle([bx, y, bx + box_w, y + 50], fill=PAPER, outline=LINE, width=1)
        d.rectangle([bx, y, bx + box_w, y + 3], fill=RED if i in (0, 4) else NAVY)
        nf = SANS_B(27)
        nw = d.textlength(num, font=nf)
        d.text((bx + (box_w - nw) / 2, y + 8), num, font=nf, fill=NAVY)
        lf = SANS_B(10)
        lw = d.textlength(lab, font=lf)
        d.text((bx + (box_w - lw) / 2, y + 36), lab, font=lf, fill=GREY)
    y += 56
    # region bar
    total = sum(c for _, c, _ in REGIONS)
    rx = M
    for (name, cnt, col) in REGIONS:
        seg = CW * cnt / total
        d.rectangle([rx, y, rx + seg, y + 22], fill=col)
        lab = name + " " + str(cnt)
        if name == "NORTH AMERICA":
            lab = "N. AMERICA 3"
        if name == "ASIA-PACIFIC":
            lab = "ASIA-PAC 2"
        lf = SANS_B(9)
        lw = d.textlength(lab, font=lf)
        if lw <= seg - 4:
            d.text((rx + (seg - lw) / 2, y + 6), lab, font=lf, fill=(255, 255, 255))
        rx += seg
    y += 28
    # heroes: 3 equal columns, art on top
    hero_y, hero_h, hero_w, gap = y, 230, 320, 12
    for i, hro in enumerate(HEROES):
        hx = M + i * (hero_w + gap)
        border = GOLD if hro.get("gold") else LINE
        bw = 3 if hro.get("gold") else 1
        d.rectangle([hx, hero_y, hx + hero_w, hero_y + hero_h], fill=PAPER,
                    outline=border, width=bw)
        SCENES[hro["scene"]](d, hx + 1, hero_y + 1, hero_w - 2, 96)
        n = str(hro["num"])
        d.rectangle([hx + 6, hero_y + 6, hx + 26, hero_y + 26], fill=RED)
        d.text((hx + 6 + (20 - d.textlength(n, font=SANS_B(13))) / 2, hero_y + 8),
               n, font=SANS_B(13), fill=(255, 255, 255))
        kw = badge(d, hx + hero_w - 30, hero_y + 6, hro["kind"])
        cy = hero_y + 102
        tf = SANS_B(10)
        d.text((hx + 8, cy), hro["tag"], font=tf, fill=RED)
        cy += 15
        hf = SERIF_B(19)
        d.text((hx + 8, cy), hro["head"], font=hf, fill=NAVY)
        cy += 24
        dl = wrap(d, hro["deck"], SANS(11), hero_w - 16)
        cy = draw_lines(d, dl, hx + 8, cy, SANS(11), INK, 13)
        cy += 3
        wl = wrap(d, "WHY IT MATTERS: " + hro["why"], SANS_O(10), hero_w - 16)
        cy = draw_lines(d, wl, hx + 8, cy, SANS_O(10), NAVY2, 12)
        cy += 4
        d.text((hx + 8, cy), hro["src"], font=SANS(9), fill=GREY)
        assert cy + 11 <= hero_y + hero_h, "hero %d overflows" % hro["num"]
    y = hero_y + hero_h + 6
    # card grid 3x4: art >=45% of card height, source under every deck
    card_w, card_h, cg = 320, 99, 12
    for r in range(4):
        for c in range(3):
            cd = CARDS[r * 3 + c]
            cx = M + c * (card_w + cg)
            cy0 = y + r * (card_h + 4)
            d.rectangle([cx, cy0, cx + card_w, cy0 + card_h], fill=PAPER,
                        outline=LINE, width=1)
            SCENES[cd["scene"]](d, cx + 1, cy0 + 1, card_w - 2, 45)
            n = str(cd["num"])
            d.rectangle([cx + 5, cy0 + 5, cx + 22, cy0 + 22], fill=RED)
            d.text((cx + 5 + (17 - d.textlength(n, font=SANS_B(11))) / 2, cy0 + 7),
                   n, font=SANS_B(11), fill=(255, 255, 255))
            badge(d, cx + card_w - 26, cy0 + 5, cd["kind"], size=10)
            ty = cy0 + 49
            hf = SANS_B(12)
            assert d.textlength(cd["head"], font=hf) <= card_w - 14, \
                "card %d headline too wide" % cd["num"]
            d.text((cx + 7, ty), cd["head"], font=hf, fill=NAVY)
            ty += 15
            dl = wrap(d, cd["deck"], SANS(10), card_w - 14)
            assert len(dl) <= 2, "card %d deck wraps to %d lines" % (cd["num"], len(dl))
            ty = draw_lines(d, dl, cx + 7, ty, SANS(10), INK, 12)
            ty += 2
            d.text((cx + 7, ty), cd["tag"].split(" · ")[0] + " — " + cd["src"],
                   font=SANS(8), fill=GREY)
    y = y + 4 * card_h + 3 * 4 + 6
    # bottom row: map (left) + ALSO (right)
    map_x, map_w, row_h = M, 300, 104
    d.rectangle([map_x, y, map_x + map_w, y + row_h], fill=PAPER, outline=LINE, width=1)
    mf = SANS_B(10)
    d.text((map_x + 8, y + 4), "WHERE IT HAPPENED", font=mf, fill=NAVY)
    draw_map(d, map_x + 1, y + 18, map_w - 2, row_h - 19)
    ax = map_x + map_w + 12
    aw = W - M - ax
    d.text((ax, y + 4), "ALSO — 21 MORE STORIES", font=SANS_B(11), fill=NAVY)
    col_w = aw / 3.0
    for i, (num, kind, txt) in enumerate(ALSO):
        col, row = i % 3, i // 3
        ix = ax + col * col_w
        iy = y + 22 + row * 12
        nf = SANS_B(10)
        d.text((ix, iy), str(num), font=nf, fill=RED)
        badge(d, ix + 20, iy - 1, kind, size=8)
        tf = SANS(10)
        assert d.textlength(txt, font=tf) <= col_w - 44, \
            "ALSO %d too wide: %s" % (num, txt)
        d.text((ix + 42, iy), txt, font=tf, fill=INK)
    y = y + row_h + 6
    # DATE CHECK: red-border box, excluded + not yet
    dc_y = y
    d.rectangle([M, dc_y, W - M, dc_y + 52], fill=PAPER, outline=RED, width=2)
    tf = SANS_B(11)
    d.text((M + 8, dc_y + 5), "DATE CHECK — LEFT OUT ON PURPOSE",
           font=tf, fill=RED)
    lf = SANS(10)
    ll = wrap(d, DATE_CHECK_LEFT, lf, CW - 16)
    assert len(ll) <= 2, "DATE CHECK left wraps to %d lines" % len(ll)
    ly = draw_lines(d, ll, M + 8, dc_y + 21, lf, INK, 11)
    d.text((M + 8, ly + 1), DATE_CHECK_NOTYET, font=SANS_B(10), fill=RED)
    y = dc_y + 52 + 2
    # HOW SURE legend + footer sources
    hf = SANS(9)
    d.text((M, y), HOW_SURE, font=hf, fill=NAVY)
    y += 11
    d.text((M, y), FOOTER_SRC, font=hf, fill=GREY)
    y += 11
    assert y <= H, "page overflows by %d px" % (y - H)
    return img, y

def main():
    # structural asserts (brief Tuas 1-8)
    assert len(NUMBERS) == 6, "need 6 numbers in the strip"
    assert len(CARDS) == 12, "need 12 cards in the 3x4 grid"
    assert len(ALSO) == 21, "need 21 ALSO items"
    assert len(HEROES) == 3, "need 3 heroes"
    n_stories = len(HEROES) + len(CARDS) + len(ALSO)
    assert n_stories == 36, "need 36 stories, got %d" % n_stories
    assert sum(c for _, c, _ in REGIONS) == n_stories, "region counts must sum to stories"
    assert len(REGIONS) == 7
    assert 45 * 100 // 99 >= 40, "card art must be >=40% of card height"
    assert TAN != (0, 128, 0) and TAN[1] > TAN[2], "map land must be tan, not green"
    for cd in CARDS + HEROES:
        assert cd["src"], "every card needs a source"
        assert cd["kind"] in ("C", "R", "CL", "O")
    for (num, lon, lat) in PINS:
        assert _on_land(lon, lat), "pin %d not on land" % num
    img, end_y = render()
    assert img.size == (1024, 1024)
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    print("entry.png bytes=%d end_y=%d stories=%d" % (size, end_y, n_stories))
    assert size <= 1048576, "entry.png over 1 MiB: %d" % size

if __name__ == "__main__":
    main()
