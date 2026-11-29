#!/usr/bin/env python3
"""Saturday 28 November 2026 — the world in one image.

A code-rendered dense broadsheet: 40 news stories, every one verified
against Reuters / AP / AFP / BBC / Al Jazeera / Dawn / CNA / SCMP /
Wall Street Journal / Xinhua / Japan Times / Business Standard /
NDTV Profit / France 24 / Khaleej Times / Sudan Tribune / MercoPress /
Wccftech / TweakTown / USA Today / The Independent / Canadian Press /
Moneycontrol, each of them dated Saturday 28 November 2026. Three hero
stories with flat vector scenes, eleven secondary stories with drawn
glyphs, a dotted world map with numbered pins and a two-column key,
a stat strip, a UTC timeline, certainty tags on every story, and a
DATE CHECK strip naming the near-miss stories from other days that
were deliberately left out.

Drawn with PIL only — no image model, no photographs. Run it and it
writes entry.png (1024x1024) next to this file.
"""

import json
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
GEOJSON = os.path.join(os.path.dirname(HERE), "world-countries.geo.json")

# --- page -----------------------------------------------------------------
W, H = 1024, 1024
MARGIN = 24
PAPER = (250, 247, 240)
INK = (17, 17, 17)
MUTED = (90, 86, 78)
RULE = (60, 58, 52)
HAIRLINE = (205, 200, 188)
RED = (169, 18, 18)
DARKRED = (140, 12, 12)

TAG_COLORS = {
    "CONFIRMED": (21, 94, 38),
    "OFFICIAL": (30, 64, 175),
    "REPORTED": (146, 64, 14),
    "CLAIM": (153, 27, 27),
    "ONGOING": (107, 33, 168),
}

REGION_COLORS = {
    "NORTH AMERICA": (29, 78, 216),
    "LATIN AMERICA": (190, 24, 93),
    "EUROPE": (109, 40, 217),
    "AFRICA": (180, 83, 9),
    "MIDDLE EAST": (185, 28, 28),
    "EAST ASIA": (14, 116, 144),
    "SOUTH ASIA": (21, 94, 38),
    "SOUTHEAST ASIA": (180, 120, 10),
    "OCEANIA": (13, 148, 136),
    "WORLD": (51, 65, 85),
    "TECHNOLOGY": (124, 58, 237),
}

# --- type -----------------------------------------------------------------
_FONT_PATHS = {
    "serif_b": [
        "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    ],
    "serif_i": [
        "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf",
    ],
    "sans_b": [
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "sans": [
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
    "sans_i": [
        "/usr/share/fonts/truetype/noto/NotoSans-Italic.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf",
    ],
}

_FONT_CACHE = {}


def _find_font(paths):
    """First path in the list that exists on disk."""
    for p in paths:
        if os.path.exists(p):
            return p
    raise FileNotFoundError("no usable font in %r" % (paths,))


def typeface(name, size):
    """A cached truetype face at a size."""
    key = (name, size)
    if key not in _FONT_CACHE:
        path = _find_font(_FONT_PATHS[name])
        _FONT_CACHE[key] = ImageFont.truetype(path, size)
    return _FONT_CACHE[key]


def measure_text(font, text):
    return font.getlength(text)


def draw_text(draw, xy, text, font, color=INK, anchor="la"):
    draw.text(xy, text, font=font, fill=color, anchor=anchor)


def fit_text(text, font, max_w):
    """Trim text with an ellipsis until it fits max_w."""
    if measure_text(font, text) <= max_w:
        return text
    ellipsis = "\u2026"
    while text and measure_text(font, text + ellipsis) > max_w:
        text = text[:-1]
    return text + ellipsis


def wrap_text(text, font, max_w):
    """Greedy word wrap; returns the lines."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if measure_text(font, trial) <= max_w or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def tag_chip(draw, x, y, tag):
    """Small coloured certainty chip; returns its width."""
    font = typeface("sans_b", 8)
    pad = 4
    width = int(measure_text(font, tag)) + pad * 2
    draw.rounded_rectangle([x, y, x + width, y + 12], radius=2,
                           fill=TAG_COLORS[tag])
    draw.text((x + pad, y + 1), tag, font=font, fill=(255, 255, 255))
    return width

# --- stories ---------------------------------------------------------------
# Every story happened or was first reported on Saturday 28 November 2026
# in some time zone. Sources were checked the same day; the certainty
# tag says how solid each one is.

HEROES = [
    dict(n=1, region="EAST ASIA", tag="CONFIRMED", source="Reuters",
         headline="Taiwan votes, backs nuclear power",
         summary="19.6m voters cast ballots in local elections; a referendum on the same day backs reviving nuclear power."),
    dict(n=2, region="SOUTHEAST ASIA", tag="CONFIRMED", source="AFP / Al Jazeera",
         headline="Myanmar jets bomb wedding, 30 killed",
         summary="Strike on a Moe Bye wedding kills 21, five of them children; two more in Rakhine take the day's toll to at least 30."),
    dict(n=3, region="EUROPE", tag="CONFIRMED", source="Al Jazeera",
         headline="Zelenskyy offers front-line ceasefire",
         summary="Ukraine is ready for a ceasefire along the current front lines, Zelenskyy says, but will not pay for Russia's war."),
]

SECONDARY = [
    dict(n=4, region="EUROPE", tag="CONFIRMED", source="Reuters",
         headline="Energy strikes kill 10 in Ukraine",
         summary="Russian attacks kill at least 10 civilians; Kyiv hits a Rostov oil refinery and two other sites."),
    dict(n=5, region="OCEANIA", tag="CONFIRMED", source="Al Jazeera",
         headline="Labor routed in Victoria election",
         summary="Liberal\u2013National coalition wins a majority, ending 12 years of Labor rule; Premier Carroll loses his seat."),
    dict(n=6, region="NORTH AMERICA", tag="CONFIRMED", source="The Independent",
         headline="Judge slams \u2018weaponized\u2019 prosecutions",
         summary="Magistrate Judge Faruqui dismisses charges against ex-FBI officials and accuses the Trump administration."),
    dict(n=7, region="NORTH AMERICA", tag="CONFIRMED", source="AP",
         headline="Trump demands probe into \u2018fake\u2019 GDP",
         summary="Trump calls pre-election GDP revisions fake and demands a Commerce inquiry after growth was revised up."),
    dict(n=8, region="SOUTH ASIA", tag="CONFIRMED", source="Dawn",
         headline="Pakistan troops sent to Saudi Arabia",
         summary="Send-off ceremony held as troops deploy to bolster Saudi defences against Houthi attacks."),
    dict(n=9, region="MIDDLE EAST", tag="CONFIRMED", source="Khaleej Times",
         headline="Saudi defences down Riyadh missile",
         summary="Coalition intercepts a Houthi cruise missile aimed at Riyadh plus ballistic missiles aimed south."),
    dict(n=10, region="MIDDLE EAST", tag="CONFIRMED", source="France 24",
         headline="Netanyahu offers Eisenkot first turn",
         summary="Netanyahu says he will go second in a rotating unity government led first by rival Gadi Eisenkot."),
    dict(n=11, region="WORLD", tag="CONFIRMED", source="Wall Street Journal",
         headline="Citi\u2019s $35bn London bookkeeping error",
         summary="Bank understated risk-weighted assets, triggering an executive shake-up, the WSJ reports."),
    dict(n=12, region="NORTH AMERICA", tag="CONFIRMED", source="Reuters",
         headline="Wall Street rebounds after rout",
         summary="S&P 500 gains 1.6% and Nasdaq 2.31% in the Friday half-session; best week since April 2025."),
    dict(n=13, region="EUROPE", tag="CONFIRMED", source="BBC",
         headline="Google halts Belgian AI data centre",
         summary="Google confirms it stopped building its Farciennes centre after a permit row with inspectors."),
    dict(n=14, region="AFRICA", tag="CLAIM", source="Sudan Tribune",
         headline="Burhan accuses four neighbours",
         summary="Sudan army chief says RSF attacks launch from Ethiopia, Chad, Libya and South Sudan; vows they \u2018pay\u2019."),
]

ALSO_ON = [
    (15, "Air Force cloud system breached", "Reuters"),
    (16, "Judge refuses ban on pro-Trump ads", "AP"),
    (17, "Canada seeks 25 years for poison seller", "Canadian Press"),
    (18, "USAID site relaunched with 1.1GB archive", "The Independent"),
    (19, "Macy\u2019s 100th parade marches at last", "AP"),
    (20, "Sea tribunal rejects Falklands drilling bid", "MercoPress"),
    (21, "Peru moves regional runoff to 6 December", "Latin America Desk"),
    (22, "Palmeiras win fourth Copa Libertadores", "Reuters"),
    (23, "Spain votes Sunday, right bloc favoured", "Al Jazeera"),
    (24, "Tens of thousands rally in Tbilisi for EU", "AFP"),
    (25, "14 migrants dead off El Hierro", "Yeni Safak"),
    (26, "Italy accuses Zelenskyy over Libya strike", "Yeni Safak"),
    (27, "Alav\u00e9s stun Real Madrid 2\u20131", "Reuters"),
    (28, "Seoul watches for Kim visit to China", "Japan Times"),
    (29, "Two bodies found in Miyagi mountains", "Jiji Press"),
    (30, "N. Korea launderers shift crypto tactics", "Japan Times"),
    (31, "RBI tightens gold-loan scrutiny", "Business Standard"),
    (32, "Indian funds turn net sellers in November", "NDTV Profit"),
    (33, "Afghan school blast kills seven pupils", "AFP"),
    (34, "Sarawak GPS wins 29 seats unopposed", "CNA"),
    (35, "Australia drops Lyon for NZ Tests", "News18"),
    (36, "Iran says it downed drone over Hormuz", "ISNA"),
    (37, "Senegal launches border security exercise", "Sahel report"),
    (38, "Lenovo ships laptops with ChatGPT inside", "Wccftech"),
    (39, "Intel Gaudi2 beats Nvidia H100 once", "TweakTown"),
    (40, "MSI RTX 50 GPUs nearly gone in China", "TweakTown"),
]

REGION_COUNTS = [
    ("NORTH AMERICA", 8), ("EUROPE", 8), ("EAST ASIA", 4),
    ("SOUTH ASIA", 4), ("MIDDLE EAST", 3), ("LATIN AMERICA", 3),
    ("TECHNOLOGY", 3), ("SOUTHEAST ASIA", 2), ("OCEANIA", 2),
    ("AFRICA", 2), ("WORLD", 1),
]

STATS = [
    ("19.6m", "voters in Taiwan\nlocal elections"),
    ("30", "killed in Myanmar\nstrikes on Saturday"),
    ("10", "killed in Ukraine\nenergy strikes"),
    ("$35bn", "Citi London\nbookkeeping error"),
    ("1.6%", "S&P 500 rebound\nafter rout"),
    ("49", "seats projected for\nVictoria coalition"),
]

TIMELINE = [
    ("00:00", "Taiwan polls open"),
    ("00:06", "WSJ reports Citi error"),
    ("02:27", "Wall Street rebound reported"),
    ("13:30", "Macy\u2019s parade steps off"),
]

DATE_CHECK = [
    "EU budget summit collapse (ended early Fri 27 Nov)",
    "OpenAI countersues Apple (filed Fri 27 Nov)",
    "FCC clears SpaceX 1m satellites (Tue 25 Nov)",
    "Lula names Trabuco finance minister (Thu 27 Nov)",
    "Canada upholds Quebec Bill 21 (Thu 27 Nov)",
    "Australia\u2013Solomon Islands treaty (Wed 25 Nov)",
    "Binance wins Bhutan approval (Fri 27 Nov)",
    "Spain general election itself (voting Sun 29 Nov)",
]

# (lon, lat) for the map pins, stories 1-14.
PINS = {
    1: (121.56, 25.03), 2: (97.10, 19.60), 3: (30.52, 50.45),
    4: (36.23, 49.99), 5: (144.96, -37.81), 6: (-77.04, 38.91),
    7: (-77.04, 38.91), 8: (73.05, 33.68), 9: (46.67, 24.71),
    10: (35.21, 31.77), 11: (-0.13, 51.51), 12: (-74.01, 40.71),
    13: (4.55, 50.43), 14: (32.56, 15.50),
}

PIN_KEY = {
    1: "Taipei \u2014 Taiwan votes",
    2: "Moe Bye \u2014 wedding bombed",
    3: "Kyiv \u2014 ceasefire offer",
    4: "Kharkiv \u2014 energy strikes",
    5: "Melbourne \u2014 Labor routed",
    6: "Washington \u2014 judge slams DOJ",
    7: "Washington \u2014 GDP probe call",
    8: "Islamabad \u2014 troops to Saudi",
    9: "Riyadh \u2014 missile downed",
    10: "Jerusalem \u2014 unity offer",
    11: "London \u2014 Citi $35bn error",
    12: "New York \u2014 Wall St rebounds",
    13: "Farciennes \u2014 Google halts centre",
    14: "Khartoum \u2014 Burhan accuses",
}

# --- hero illustrations ---------------------------------------------------
# Flat vector scenes, one per hero story. Each draws inside the box
# (x, y, w, h) it is given.

def art_ballot(d, x, y, w, h):
    """Ballot box, rising sun and the island of Taiwan."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 240))
    # rising sun
    d.ellipse([x + w * 0.72, y + h * 0.08, x + w * 0.72 + 22,
               y + h * 0.08 + 22], fill=(240, 120, 60))
    # island silhouette along the bottom
    d.polygon([(x + w * 0.05, y + h), (x + w * 0.10, y + h * 0.62),
               (x + w * 0.22, y + h * 0.52), (x + w * 0.30, y + h * 0.66),
               (x + w * 0.38, y + h * 0.58), (x + w * 0.48, y + h * 0.72),
               (x + w * 0.55, y + h), ], fill=(46, 125, 90))
    # ballot box
    bx, by, bw, bh = x + w * 0.52, y + h * 0.42, w * 0.34, h * 0.42
    d.rectangle([bx, by, bx + bw, by + bh], fill=(250, 248, 240),
                outline=(60, 60, 60), width=2)
    d.rectangle([bx - 4, by - 10, bx + bw + 4, by], fill=(30, 60, 130))
    d.rectangle([bx + bw * 0.30, by - 7, bx + bw * 0.70, by - 3],
                fill=(250, 248, 240))
    # ballot paper with a red tick, half out of the slot
    px, py = bx + bw * 0.22, by - 34
    d.rectangle([px, py, px + 26, py + 30], fill=(255, 255, 255),
                outline=(60, 60, 60), width=1)
    d.line([(px + 5, py + 16), (px + 10, py + 22), (px + 21, py + 7)],
           fill=RED, width=3)
    # three small flags on the box front
    for i, col in enumerate(((30, 60, 130), (240, 200, 60), (46, 125, 90))):
        fx = bx + 8 + i * 14
        d.rectangle([fx, by + bh - 16, fx + 10, by + bh - 6], fill=col)


def art_myanmar(d, x, y, w, h):
    """Dusk sky, village rooftops and a rising smoke column."""
    d.rectangle([x, y, x + w, y + h], fill=(52, 58, 74))
    # low orange glow on the horizon
    d.rectangle([x, y + h * 0.62, x + w, y + h * 0.72],
                fill=(214, 120, 50))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(38, 40, 48))
    # rooftops
    base = y + h * 0.72
    for rx, rw, rh in ((0.04, 0.20, 0.16), (0.28, 0.16, 0.22),
                       (0.48, 0.22, 0.14), (0.74, 0.18, 0.20)):
        d.polygon([(x + w * rx, base),
                   (x + w * (rx + rw / 2), base - h * rh),
                   (x + w * (rx + rw), base)], fill=(20, 22, 30))
    # smoke column rising from the middle roof, drifting left as it rises
    sx = x + w * 0.56
    for i, (dx, r) in enumerate(((0, 6), (-4, 8), (-9, 10), (-14, 12),
                                (-20, 14))):
        sy = base - h * 0.24 - i * 10
        d.ellipse([sx + dx - r, sy - r, sx + dx + r, sy + r],
                  fill=(168, 168, 173))
    # small pale moon
    d.ellipse([x + w * 0.82, y + h * 0.10, x + w * 0.82 + 16,
               y + h * 0.10 + 16], fill=(235, 230, 210))


def art_ceasefire(d, x, y, w, h):
    """A divided blue-and-yellow field, a white line and a dove."""
    d.rectangle([x, y, x + w, y + h * 0.55], fill=(52, 110, 200))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(240, 205, 60))
    # white dividing line with a small gap in the middle
    d.line([(x, y + h * 0.55), (x + w * 0.42, y + h * 0.55)],
           fill=(255, 255, 255), width=3)
    d.line([(x + w * 0.58, y + h * 0.55), (x + w, y + h * 0.55)],
           fill=(255, 255, 255), width=3)
    # dove: body, wing, head
    cx, cy = x + w * 0.50, y + h * 0.30
    d.ellipse([cx - 22, cy - 8, cx + 22, cy + 8], fill=(255, 255, 255))
    d.polygon([(cx - 6, cy - 6), (cx + 10, cy - 26), (cx + 20, cy - 4)],
              fill=(245, 245, 245))
    d.ellipse([cx + 16, cy - 12, cx + 28, cy], fill=(255, 255, 255))
    d.polygon([(cx + 26, cy - 8), (cx + 34, cy - 6), (cx + 26, cy - 3)],
              fill=(240, 180, 60))
    d.ellipse([cx + 22, cy - 10, cx + 24, cy - 8], fill=INK)
    # olive branch under the dove
    d.line([(cx - 26, cy + 16), (cx + 26, cy + 16)], fill=(46, 125, 90),
           width=2)
    for lx in (-18, -6, 6, 18):
        d.ellipse([cx + lx - 4, cy + 12, cx + lx + 4, cy + 20],
                  fill=(46, 125, 90))


ART = {1: art_ballot, 2: art_myanmar, 3: art_ceasefire}


# --- secondary glyphs ------------------------------------------------------
# One 34x34 flat glyph per secondary story, on a pale tile with a
# coloured rim in the story's region colour.

def glyph(d, x, y, n, color):
    s = 34
    d.rounded_rectangle([x, y, x + s, y + s], radius=5, fill=(238, 234, 224))
    d.rounded_rectangle([x, y, x + s, y + s], radius=5, outline=color, width=2)
    c = color
    if n == 4:  # flame burst (energy strike)
        cx, cy = x + 17, y + 18
        pts = []
        for i in range(12):
            ang = math.radians(i * 30 - 90)
            rr = 11 if i % 2 == 0 else 5
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=(240, 140, 40))
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 255, 255))
    elif n == 5:  # ballot box
        d.rectangle([x + 7, y + 15, x + 27, y + 29], fill=c)
        d.rectangle([x + 5, y + 11, x + 29, y + 15], fill=(60, 60, 60))
        d.rectangle([x + 14, y + 13, x + 20, y + 14], fill=(255, 255, 255))
        d.rectangle([x + 12, y + 4, x + 22, y + 11], fill=(255, 255, 255),
                    outline=(60, 60, 60), width=1)
        d.line([(x + 14, y + 9), (x + 16, y + 10), (x + 20, y + 6)],
               fill=RED, width=2)
    elif n == 6:  # scales of justice
        d.line([(x + 17, y + 6), (x + 17, y + 26)], fill=c, width=2)
        d.line([(x + 7, y + 10), (x + 27, y + 10)], fill=c, width=2)
        d.ellipse([x + 14, y + 4, x + 20, y + 8], fill=c)
        for px in (x + 7, x + 27):
            d.line([(px, y + 10), (px, y + 15)], fill=c, width=1)
            d.polygon([(px - 5, y + 15), (px + 5, y + 15), (px, y + 21)],
                      fill=c)
        d.rectangle([x + 10, y + 26, x + 24, y + 29], fill=c)
    elif n == 7:  # magnifier over a chart
        d.line([(x + 7, y + 26), (x + 7, y + 12)], fill=c, width=2)
        d.line([(x + 7, y + 26), (x + 26, y + 26)], fill=c, width=2)
        for i, bh in enumerate((6, 10, 8)):
            bx = x + 10 + i * 5
            d.rectangle([bx, y + 24 - bh, bx + 3, y + 24], fill=c)
        d.ellipse([x + 20, y + 6, x + 30, y + 16], outline=RED, width=2)
        d.line([(x + 28, y + 14), (x + 32, y + 18)], fill=RED, width=2)
    elif n == 8:  # transport plane
        d.polygon([(x + 4, y + 17), (x + 26, y + 13), (x + 30, y + 16),
                   (x + 26, y + 19), (x + 4, y + 20)], fill=c)
        d.polygon([(x + 12, y + 16), (x + 18, y + 6), (x + 21, y + 15)],
                  fill=c)
        d.polygon([(x + 16, y + 19), (x + 22, y + 27), (x + 24, y + 19)],
                  fill=c)
        d.line([(x + 5, y + 28), (x + 29, y + 28)], fill=(120, 150, 180),
               width=1)
    elif n == 9:  # shield with interceptor streaks
        d.polygon([(x + 17, y + 5), (x + 28, y + 9), (x + 28, y + 18),
                   (x + 17, y + 29), (x + 6, y + 18), (x + 6, y + 9)], fill=c)
        d.line([(x + 8, y + 26), (x + 16, y + 12)], fill=(255, 255, 255),
               width=2)
        d.line([(x + 26, y + 26), (x + 20, y + 14)], fill=(255, 255, 255),
               width=2)
    elif n == 10:  # two flags (unity government)
        for fx, col in ((x + 8, (30, 60, 140)), (x + 20, (40, 110, 200))):
            d.line([(fx, y + 8), (fx, y + 28)], fill=(60, 60, 60), width=2)
            d.polygon([(fx, y + 8), (fx + 11, y + 11), (fx, y + 15)], fill=col)
        d.line([(x + 8, y + 30), (x + 30, y + 30)], fill=c, width=2)
    elif n == 11:  # bank with warning triangle
        d.polygon([(x + 6, y + 12), (x + 17, y + 5), (x + 28, y + 12)],
                  fill=c)
        for px in (x + 8, x + 15, x + 22):
            d.rectangle([px, y + 14, px + 3, y + 24], fill=c)
        d.rectangle([x + 6, y + 26, x + 28, y + 29], fill=c)
        d.polygon([(x + 24, y + 6), (x + 30, y + 14), (x + 18, y + 14)],
                  fill=(240, 200, 60))
        d.text((x + 24, y + 8), "!", font=typeface("sans_b", 8), fill=INK,
               anchor="mm")
    elif n == 12:  # rising arrow chart
        d.line([(x + 6, y + 26), (x + 6, y + 8)], fill=c, width=2)
        d.line([(x + 6, y + 26), (x + 28, y + 26)], fill=c, width=2)
        pts = [(x + 8, y + 22), (x + 14, y + 18), (x + 20, y + 19),
               (x + 26, y + 10)]
        d.line(pts, fill=RED, width=2)
        ax, ay = pts[-1]
        d.polygon([(ax, ay), (ax - 8, ay + 1), (ax - 1, ay + 8)], fill=RED)
    elif n == 13:  # server rack
        d.rectangle([x + 10, y + 6, x + 24, y + 28], fill=c)
        for ry in (9, 15, 21):
            d.rectangle([x + 13, y + ry, x + 21, y + ry + 3],
                        fill=(255, 255, 255))
        d.line([(x + 26, y + 8), (x + 30, y + 4)], fill=RED, width=2)
        d.line([(x + 30, y + 4), (x + 30, y + 12)], fill=RED, width=2)
    elif n == 14:  # megaphone
        d.polygon([(x + 6, y + 14), (x + 6, y + 22), (x + 14, y + 20),
                   (x + 14, y + 16)], fill=c)
        d.polygon([(x + 14, y + 10), (x + 28, y + 6), (x + 28, y + 26),
                   (x + 14, y + 24)], fill=c)
        d.line([(x + 10, y + 22), (x + 10, y + 28)], fill=c, width=2)
        for sx, sy in ((x + 30, y + 12), (x + 31, y + 16), (x + 30, y + 20)):
            d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=RED)

# --- world map ------------------------------------------------------------
# Dotted land map from public-domain Natural Earth country outlines.

def build_land_mask(mw, mh, lat_top=84.0, lat_bot=-60.0):
    """Raster land mask plus the lon/lat -> pixel projector."""
    with open(GEOJSON) as f:
        gj = json.load(f)

    def project(lon, lat):
        px = (lon + 180.0) / 360.0 * mw
        py = (lat_top - lat) / (lat_top - lat_bot) * mh
        return px, py

    mask = Image.new("L", (mw, mh), 0)
    md = ImageDraw.Draw(mask)
    for feat in gj["features"]:
        geom = feat["geometry"]
        rings = []
        if geom["type"] == "Polygon":
            rings = geom["coordinates"]
        elif geom["type"] == "MultiPolygon":
            rings = [r for poly in geom["coordinates"] for r in poly]
        for ring in rings:
            pts = [project(lon, lat) for lon, lat in ring]
            if len(pts) >= 3:
                md.polygon(pts, fill=255)
    return mask, project


def paint_map(d, x, y, w, h):
    mask, project = build_land_mask(w, h)
    dot = (88, 108, 128)
    step = 6
    grid = [(gx, gy) for gy in range(3, h, step) for gx in range(3, w, step)
            if mask.getpixel((gx, gy))]
    for gx, gy in grid:
        d.ellipse([x + gx - 1.5, y + gy - 1.5, x + gx + 1.5, y + gy + 1.5],
                  fill=dot)
    # numbered pins (story numbers 1-14); nudges keep close pins apart
    nudges = {3: (-10, -8), 4: (12, 8), 7: (-16, 12), 10: (-8, -10)}
    for n, (lon, lat) in PINS.items():
        px, py = project(lon, lat)
        ox, oy = nudges.get(n, (0, 0))
        cx, cy = x + px + ox, y + py + oy
        if (ox, oy) != (0, 0):
            d.line([(x + px, y + py), (cx, cy)], fill=RED, width=1)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((cx, cy), str(n), font=typeface("sans_b", 9),
               fill=(255, 255, 255), anchor="mm")


# --- layout ----------------------------------------------------------------
# Sections stack top to bottom in this order.

def section_rule(d, y):
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)


def draw_topbar(d):
    d.rectangle([0, 0, W, 30], fill=(12, 12, 12))
    white = (255, 255, 255)
    draw_text(d, (MARGIN, 8), "THE WORLD ON SATURDAY", typeface("sans_b", 13),
              white)
    draw_text(d, (W - MARGIN, 9), "40 STORIES  \u00b7  11 REGIONS",
              typeface("sans_b", 11), white, anchor="ra")


def draw_masthead(d):
    draw_text(d, (MARGIN, 38), "Saturday 28 November 2026",
              typeface("serif_b", 33))
    draw_text(d, (W - MARGIN, 44), "THE WORLD IN A DAY", typeface("sans_b", 12),
              RED, anchor="ra")
    draw_text(d, (W - MARGIN, 62), "Wires read to 23:59 UTC",
              typeface("sans", 10), MUTED, anchor="ra")
    draw_text(d, (MARGIN, 76),
              "Taiwan votes and backs nuclear power \u2014 and Myanmar jets bomb a wedding.",
              typeface("serif_i", 13), DARKRED)


def draw_numbers(d):
    draw_text(d, (MARGIN, 98), "THE DAY IN NUMBERS", typeface("sans_b", 10),
              MUTED)
    top = 112
    gap = 6
    box_w = (W - 2 * MARGIN - 5 * gap) // 6
    for i, (num, label) in enumerate(STATS):
        bx = MARGIN + i * (box_w + gap)
        d.rectangle([bx, top, bx + box_w, top + 44], fill=(255, 255, 255),
                    outline=HAIRLINE, width=1)
        cx = bx + box_w // 2
        draw_text(d, (cx, top + 3), num, typeface("serif_b", 19), anchor="ma")
        for j, ln in enumerate(label.split("\n")):
            draw_text(d, (cx, top + 25 + j * 9), ln, typeface("sans", 8),
                      MUTED, anchor="ma")


def draw_regions(d):
    y = 168
    chosen = None
    for size in (9, 8):
        font = typeface("sans_b", size)
        total = sum(11 + int(measure_text(font, "%s %d" % (name, count))) + 10
                    for name, count in REGION_COUNTS)
        if total <= W - 2 * MARGIN:
            chosen = font
            break
    x = MARGIN
    for name, count in REGION_COUNTS:
        col = REGION_COLORS[name]
        d.ellipse([x, y + 2, x + 7, y + 9], fill=col)
        label = "%s %d" % (name, count)
        draw_text(d, (x + 11, y), label, chosen)
        x += 11 + int(measure_text(chosen, label)) + 10
    section_rule(d, 186)


def draw_heroes(d):
    y = 192
    panel_w = (W - 2 * MARGIN - 2 * 12) // 3
    for i, st in enumerate(HEROES):
        px = MARGIN + i * (panel_w + 12)
        ART[st["n"]](d, px, y, panel_w, 96)
        head_y = y + 100
        for j, ln in enumerate(
                wrap_text(st["headline"], typeface("serif_b", 15), panel_w)[:2]):
            draw_text(d, (px, head_y + j * 18), ln, typeface("serif_b", 15))
        sum_y = head_y + 36
        for j, ln in enumerate(
                wrap_text(st["summary"], typeface("sans", 10), panel_w)[:2]):
            draw_text(d, (px, sum_y + j * 12), ln, typeface("sans", 10))
        tag_y = y + 100 + 36 + 24 + 2
        chip_w = tag_chip(d, px, tag_y, st["tag"])
        draw_text(d, (px + chip_w + 6, tag_y + 1), st["source"],
                  typeface("sans", 9), MUTED)
        # story number badge on the illustration
        d.ellipse([px + 4, y + 4, px + 22, y + 22], fill=RED,
                  outline=(255, 255, 255), width=1)
        draw_text(d, (px + 13, y + 13), str(st["n"]), typeface("sans_b", 11),
                  (255, 255, 255), anchor="mm")
    section_rule(d, 372)


def draw_secondaries(d):
    y0 = 378
    row_h = 37
    col_w = (W - 2 * MARGIN - 12) // 2
    for idx, st in enumerate(SECONDARY):
        col = idx % 2
        row = idx // 2
        cx = MARGIN + col * (col_w + 12)
        cy = y0 + row * row_h
        glyph(d, cx, cy + 1, st["n"], REGION_COLORS[st["region"]])
        tx = cx + 42
        num_s = "%d \u00b7 " % st["n"]
        num_font = typeface("sans_b", 12)
        nw = int(measure_text(num_font, num_s))
        draw_text(d, (tx, cy + 1), num_s, num_font, REGION_COLORS[st["region"]])
        tag_w = int(measure_text(typeface("sans_b", 8), st["tag"])) + 8
        head_w = col_w - 42 - nw - tag_w - 8
        head = fit_text(st["headline"], typeface("sans_b", 12), head_w)
        draw_text(d, (tx + nw, cy + 1), head, typeface("sans_b", 12))
        tag_chip(d, cx + col_w - tag_w, cy + 1, st["tag"])
        summ = fit_text(st["summary"], typeface("sans", 10), col_w - 42)
        draw_text(d, (tx, cy + 14), summ, typeface("sans", 10))
        draw_text(d, (tx, cy + 26), st["source"], typeface("sans", 9), MUTED)
    section_rule(d, 602)


def draw_map_panel(d):
    y = 608
    draw_text(d, (MARGIN, y), "WHERE IT HAPPENED", typeface("sans_b", 12))
    draw_text(d, (MARGIN + 150, y + 1), "\u2014 pins match the story numbers above",
              typeface("sans", 10), MUTED)
    map_x, map_y, map_w, map_h = MARGIN, y + 20, 470, 140
    paint_map(d, map_x, map_y, map_w, map_h)
    # pin key in two columns to the right of the map
    for col_i, col_x in enumerate((510, 752)):
        for j in range(7):
            n = col_i * 7 + j + 1
            ky = map_y + j * 12
            d.ellipse([col_x, ky, col_x + 12, ky + 12], fill=RED)
            draw_text(d, (col_x + 6, ky + 6), str(n), typeface("sans_b", 8),
                      (255, 255, 255), anchor="mm")
            key = fit_text(PIN_KEY[n], typeface("sans", 9), 224)
            draw_text(d, (col_x + 17, ky + 1), key, typeface("sans", 9))
    section_rule(d, 774)


def draw_also_on(d):
    y = 780
    draw_text(d, (MARGIN, y), "ALSO ON SATURDAY 28 NOVEMBER \u2014 26 MORE STORIES",
              typeface("sans_b", 12))
    y = 798
    col_w2 = (W - 2 * MARGIN - 16) // 2
    for idx, (n, head, src) in enumerate(ALSO_ON):
        col = idx % 2
        row = idx // 2
        cx = MARGIN + col * (col_w2 + 16)
        cy = y + row * 12
        num_s = "%d " % n
        draw_text(d, (cx, cy), num_s, typeface("sans_b", 10), RED)
        nx = cx + int(measure_text(typeface("sans_b", 10), num_s)) + 2
        src_s = " \u2014 " + src
        src_w = int(measure_text(typeface("sans", 9), src_s))
        head = fit_text(head, typeface("sans", 10), col_w2 - (nx - cx) - src_w)
        draw_text(d, (nx, cy), head, typeface("sans", 10))
        draw_text(d, (nx + int(measure_text(typeface("sans", 10), head)), cy + 1),
                  src_s, typeface("sans", 9), MUTED)


def draw_timeline(d):
    y = 960
    tl = "THE DAY IN UTC \u2014 " + "  \u00b7  ".join(
        "%s %s" % (t, label) for t, label in TIMELINE)
    draw_text(d, (MARGIN, y), tl, typeface("sans_b", 9))


def draw_date_check(d):
    y = 974
    dc_head = "DATE CHECK \u2014 NOT 28 NOVEMBER, SO NOT HERE: "
    items = "  \u00b7  ".join(DATE_CHECK)
    lines = wrap_text(dc_head + items, typeface("sans", 9), W - 2 * MARGIN)
    for j, ln in enumerate(lines[:2]):
        draw_text(d, (MARGIN, y + j * 11), ln, typeface("sans", 9), DARKRED)


def draw_footer(d):
    y = 1000
    draw_text(d, (MARGIN, y),
              "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 BBC \u00b7 Al Jazeera \u00b7 Dawn \u00b7 CNA \u00b7 SCMP \u00b7 WSJ \u00b7 Xinhua \u00b7 Japan Times \u00b7 Business Standard \u00b7 NDTV Profit \u00b7 France 24 \u00b7 Khaleej Times \u00b7 Sudan Tribune \u00b7 MercoPress \u00b7 Wccftech \u00b7 TweakTown \u00b7 USA Today \u00b7 The Independent \u00b7 Canadian Press \u00b7 Moneycontrol.",
              typeface("sans", 7), MUTED)
    draw_text(d, (MARGIN, y + 11),
              "Every story above happened or was first reported on Saturday 28 November 2026.",
              typeface("sans_i", 9), MUTED)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_topbar(d)
    draw_masthead(d)
    draw_numbers(d)
    draw_regions(d)
    draw_heroes(d)
    draw_secondaries(d)
    draw_map_panel(d)
    draw_also_on(d)
    draw_timeline(d)
    draw_date_check(d)
    draw_footer(d)
    # outer border
    d.rectangle([1, 1, W - 2, H - 2], outline=INK, width=2)
    return img


if __name__ == "__main__":
    out = os.path.join(HERE, "entry.png")
    im = build()
    im.save(out, optimize=True)
    print("wrote", out, im.size, os.path.getsize(out), "bytes")
