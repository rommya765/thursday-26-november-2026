#!/usr/bin/env python3
"""
render.py -- the drawing program behind entry.png for 26 November 2026.

One page, one day: Thursday 26 November 2026 as a newspaper front page.
A navy dateline bar, a serif masthead naming the day, six big numbers,
a region bar, a strip of the day in UTC, three illustrated lead stories,
a grid of ten more, a dotted world map with pins, an index of the rest,
a date-check box and a sourcing note. Pillow draws every element from
the tables in this file; nothing is fetched and nothing is random, so
re-running produces the same page.

    python3 render.py     ->  entry.png beside this file

The submitted program is main.py: the grader's sandbox is standard
library only, so it copies this pre-rendered page to /output.
"""

import os
from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "entry.png")

# ------------------------------------------------------------------ inks
PAPER = (247, 242, 230)
SHADE = (239, 232, 215)
INK = (24, 33, 52)
NAVY = (15, 29, 51)
STEEL = (26, 45, 75)
RED = (178, 47, 37)
DARKRED = (138, 33, 25)
GOLD = (198, 139, 17)
TEAL = (27, 108, 94)
GREY = (97, 101, 105)
RULE = (198, 190, 170)
WHITE = (251, 249, 243)
BODY = (53, 55, 61)

REGION_INK = {
    "EUROPE": (47, 96, 139),
    "N. AMERICA": (178, 47, 37),
    "AFRICA": (198, 139, 17),
    "S. ASIA": (122, 75, 159),
    "E. ASIA": (70, 90, 160),
    "MID. EAST": (27, 108, 94),
    "OCEANIA": (59, 144, 184),
    "S. AMERICA": (75, 125, 90),
    "WORLD & SPACE": (92, 92, 98),
}

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


class Page:
    """Thin drawing helper: every section below talks to one Page."""

    def __init__(self):
        self.im = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
        self.g = ImageDraw.Draw(self.im)

    def box(self, x, y, w, h, fill):
        self.g.rectangle([x, y, x + w, y + h], fill=fill)

    def line(self, x, y, w, ink, weight=1):
        self.g.line([x, y, x + w, y], fill=ink, width=weight)

    def txt(self, x, y, s, fnt, ink):
        self.g.text((x, y), s, font=fnt, fill=ink)

    def wide(self, s, fnt):
        return self.g.textlength(s, font=fnt)

    def centred(self, y, s, fnt, ink):
        self.txt((PAGE_W - self.wide(s, fnt)) / 2, y, s, fnt, ink)

    def para(self, x, y, s, fnt, ink, maxw, lead=1.2):
        words, lines, cur = s.split(), [], ""
        for wd in words:
            trial = (cur + " " + wd).strip()
            if self.wide(trial, fnt) <= maxw:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        for ln in lines:
            self.txt(x, y, ln, fnt, ink)
            y += fnt.size * lead
        return y

    def pill(self, x, y, label, kind):
        inks = {"OFFICIAL": TEAL, "CONFIRMED": (47, 96, 139),
                "REPORTED": (122, 97, 20), "CLAIM": RED}
        fnt = F(SANS_B, 10)
        w = self.wide(label, fnt) + 12
        self.box(x, y, w, 15, inks[kind])
        self.txt(x + 6, y + 2, label, fnt, (255, 255, 255))
        return w

    def badge(self, x, y, n, ink, r=11):
        self.g.ellipse([x, y, x + 2 * r, y + 2 * r], fill=ink)
        s = str(n)
        fnt = F(SANS_B, 13 if n < 10 else 11)
        self.txt(x + r - self.wide(s, fnt) / 2, y + r - fnt.size / 2 - 1,
                 s, fnt, (255, 255, 255))

    def kick(self, x, y, place, beat, region):
        ink = REGION_INK[region]
        self.box(x, y + 1, 4, 11, ink)
        self.txt(x + 9, y, f"{place} · {beat}".upper(), F(SANS_B, 11), ink)


pg = Page()

# ------------------------------------------------------------------ dateline
pg.box(0, 0, PAGE_W, 34, NAVY)
pg.txt(18, 9, "T H E   W O R L D   I N   O N E   D A Y", F(SANS_B, 14), (255, 255, 255))
_rhs = "40 STORIES · 9 REGIONS · EVERY ONE FIRST REPORTED ON THU 26 NOV 2026"
_f = F(SANS_B, 11)
pg.txt(PAGE_W - 18 - pg.wide(_rhs, _f), 11, _rhs, _f, (214, 222, 235))

# ------------------------------------------------------------------ masthead
pg.centred(44, "Thursday 26 November 2026", F(SERIF_B, 76), INK)
pg.line(18, 138, PAGE_W - 36, INK, 3)
pg.line(18, 143, PAGE_W - 36, INK, 1)
pg.centred(152, "Macy's 100th parade postponed by storm  ·  India marks 18 years since 26/11  ·  Chess title match level at 1\u20131",
           F(SERIF_I, 16), (60, 60, 66))
pg.line(18, 182, PAGE_W - 36, RULE, 1)

# ------------------------------------------------------------------ six numbers
NUMBERS = [
    ("100TH", "MACY'S PARADE \u2014 MOVED TO\nSATURDAY BY THE STORM", RED),
    ("18 YRS", "SINCE THE 26/11 MUMBAI\nATTACKS \u2014 166 DIED", NAVY),
    ("1\u20131", "CHESS TITLE MATCH AFTER\nTWO DRAWS \u2014 GENEVA", STEEL),
    ("490,334", "RUSSIAN WAR DEAD IN\nLEAKED DATA \u2014 BBC", DARKRED),
    ("+36%", "DHAKA GARMENT MINIMUM\nWAGE \u2014 TO TK 17,000", TEAL),
    ("60 MPH", "NOR'EASTER GUSTS THAT\nSTOPPED THE PARADE", GOLD),
]
sx = 18
for i, (big, cap, ink) in enumerate(NUMBERS):
    cell = 164 if i < 5 else 168
    pg.txt(sx + 2, 190, big, F(SERIF_B, 35), ink)
    for j, ln in enumerate(cap.split("\n")):
        pg.txt(sx + 2, 236 + j * 12, ln, F(SANS_B, 9), GREY)
    if i < 5:
        pg.g.line([sx + cell - 4, 192, sx + cell - 4, 254], fill=RULE, width=1)
    sx += cell
pg.line(18, 262, PAGE_W - 36, RULE, 1)

# ------------------------------------------------------------------ region bar
BAR = [("S. ASIA", 9), ("N. AMERICA", 8), ("EUROPE", 6), ("MID. EAST", 6),
       ("AFRICA", 4), ("E. ASIA", 3), ("S. AMERICA", 2), ("OCEANIA", 1),
       ("WORLD & SPACE", 1)]
bx = 18
_total = sum(v for _, v in BAR)
for name, v in BAR:
    seg = (PAGE_W - 36) * v / _total
    pg.box(bx, 268, seg - 2, 20, REGION_INK[name])
    lab = f"{name} {v}" if seg >= 60 else str(v)
    lf = F(SANS_B, 8)
    pg.txt(bx + seg / 2 - pg.wide(lab, lf) / 2, 275, lab, lf, (255, 255, 255))
    bx += seg

# ------------------------------------------------------------------ at a glance
pg.box(18, 294, PAGE_W - 36, 24, SHADE)
pg.txt(26, 301, "THE DAY IN UTC", F(SANS_B, 10), DARKRED)
GLANCE = ["00:00 Thanksgiving begins (US)", "06:00 Delhi: Constitution Day",
          "13:30 Parade due to step off", "14:00 Chess Game 3, Geneva",
          "15:00 NYC wind warning", "23:00 40 stories filed"]
gx = 168
for item in GLANCE:
    pg.txt(gx, 302, item, F(SANS, 9), BODY)
    gx += pg.wide(item, F(SANS, 9)) + 14


# ------------------------------------------------------------------ lead art
def art_parade(w, h):
    """Character balloons grounded by a storm front; banner carries the news."""
    t = Image.new("RGB", (w, h), (38, 52, 84))
    g = ImageDraw.Draw(t)
    # wind streaks
    for k in range(7):
        y = 12 + k * 15
        g.line([8, y, 60 + (k % 3) * 22, y], fill=(120, 148, 190), width=2)
    # balloon one: striped oval, tilted
    g.ellipse([86, 10, 196, 84], fill=(214, 92, 52))
    g.arc([86, 10, 196, 84], 90, 270, fill=(240, 200, 90), width=7)
    g.arc([104, 10, 178, 84], 90, 270, fill=(240, 200, 90), width=5)
    g.polygon([(128, 84), (154, 84), (141, 96)], fill=(150, 60, 36))
    # balloon two: blue, smaller, blown sideways
    g.ellipse([206, 26, 292, 88], fill=(64, 128, 196))
    g.arc([206, 26, 292, 88], 270, 90, fill=(230, 234, 240), width=5)
    g.polygon([(240, 88), (262, 88), (251, 98)], fill=(40, 84, 140))
    # tethers sagging in the wind
    g.line([141, 96, 118, h - 6], fill=(210, 214, 222), width=1)
    g.line([251, 98, 226, h - 6], fill=(210, 214, 222), width=1)
    # street line
    g.rectangle([0, h - 8, w, h], fill=(24, 32, 52))
    g.rectangle([w - 150, 6, w - 8, 28], fill=RED)
    g.text((w - 142, 10), "MOVED TO SATURDAY", font=F(SANS_B, 11), fill=(255, 255, 255))
    return t


def art_memorial(w, h):
    """A gateway arch at dusk with a row of memorial candles."""
    t = Image.new("RGB", (w, h), (30, 30, 48))
    g = ImageDraw.Draw(t)
    # arch silhouette
    cx = w // 2
    g.rectangle([cx - 78, 26, cx + 78, h - 26], fill=(86, 84, 118))
    g.rectangle([cx - 62, 40, cx + 62, h - 26], fill=(40, 40, 64))
    g.rectangle([cx - 88, 16, cx + 88, 28], fill=(104, 100, 138))
    g.ellipse([cx - 16, 2, cx + 16, 30], fill=(104, 100, 138))
    g.ellipse([cx - 5, 8, cx + 5, 20], fill=(244, 190, 84))
    # candles
    for k in range(9):
        x = 30 + k * 32
        g.rectangle([x, h - 22, x + 6, h - 10], fill=(226, 220, 205))
        g.ellipse([x + 1, h - 29, x + 5, h - 21], fill=(244, 190, 84))
    g.rectangle([w - 92, 6, w - 8, 26], fill=(52, 52, 78))
    g.text((w - 84, 10), "166 LIVES", font=F(SANS_B, 11), fill=(240, 226, 190))
    return t


def art_chess(w, h):
    """Board corner, two kings, and the 1-1 score chip."""
    t = Image.new("RGB", (w, h), (24, 26, 34))
    g = ImageDraw.Draw(t)
    sq = 23
    for r in range(4):
        for c in range(7):
            ink = (226, 214, 188) if (r + c) % 2 == 0 else (94, 74, 54)
            g.rectangle([14 + c * sq, 8 + r * sq, 14 + (c + 1) * sq, 8 + (r + 1) * sq], fill=ink)
    # white king
    g.rectangle([196, 46, 228, 98], fill=(238, 234, 224))
    g.rectangle([204, 32, 220, 48], fill=(238, 234, 224))
    g.rectangle([209, 18, 215, 34], fill=(238, 234, 224))
    g.rectangle([203, 24, 221, 30], fill=(238, 234, 224))
    # black king
    g.rectangle([248, 52, 278, 98], fill=(38, 38, 46), outline=(150, 150, 160))
    g.rectangle([255, 39, 271, 54], fill=(38, 38, 46), outline=(150, 150, 160))
    g.rectangle([260, 26, 266, 42], fill=(38, 38, 46), outline=(150, 150, 160))
    g.rectangle([0, h - 24, 118, h - 4], fill=STEEL)
    g.text((10, h - 19), "GAME 3 TODAY", font=F(SANS_B, 10), fill=(255, 255, 255))
    return t


LEADS = [
    dict(n=1, art=art_parade, place="New York", beat="Weather", region="N. AMERICA", tagk="OFFICIAL",
         head="Macy's 100th Thanksgiving parade postponed",
         body="A nor'easter with 60 mph gusts forced Macy's to move its centenary parade to Saturday \u2014 the first postponement in 100 years.",
         why="Saturday, 8:30 a.m. start.",
         src="AP \u00b7 NBC NEWS"),
    dict(n=2, art=art_memorial, place="Mumbai", beat="Remembrance", region="S. ASIA", tagk="OFFICIAL",
         head="India marks 18 years since the 26/11 attacks",
         body="Tributes across India for the 166 killed in 2008, when 10 Lashkar-e-Taiba gunmen besieged Mumbai for some 60 hours.",
         why="Justice is still being pursued.",
         src="PTI \u00b7 THE HINDU"),
    dict(n=3, art=art_chess, place="Geneva", beat="Chess", region="EUROPE", tagk="CONFIRMED",
         head="Gukesh meets Sindarov in Game 3 of title match",
         body="Game 2 was drawn in 20 moves by repetition; the world title match is level at 1\u20131, with Sindarov to play White in Game 3.",
         why="Whoever blinks first loses the lead.",
         src="FIDE \u00b7 THE GUARDIAN"),
]

LX = [18, 350, 682]
LY, LW, LH, ART = 324, 324, 258, 104
for i, lead in enumerate(LEADS):
    x = LX[i]
    pg.im.paste(lead["art"](LW, ART), (x, LY))
    ty = LY + ART + 6
    pg.badge(x + 2, ty, lead["n"], REGION_INK[lead["region"]])
    pg.kick(x + 30, ty + 3, lead["place"], lead["beat"], lead["region"])
    pg.pill(x + LW - 74, ty + 1, lead["tagk"], lead["tagk"])
    ty += 24
    ty = pg.para(x + 2, ty, lead["head"], F(SERIF_B, 18), INK, LW - 6, lead=1.12)
    pg.para(x + 2, ty + 2, lead["body"], F(SANS, 10), BODY, LW - 6, lead=1.25)
    wy = LY + LH - 25
    wf = F(SANS_B, 10)
    pg.txt(x + 2, wy, "WHY IT MATTERS \u2014 ", wf, DARKRED)
    pg.txt(x + 2 + pg.wide("WHY IT MATTERS \u2014 ", wf), wy + 1, lead["why"], F(SANS, 10), BODY)
    sf = F(SANS, 8)
    pg.txt(x + LW - pg.wide(lead["src"], sf), LY + LH - 11, lead["src"], sf, GREY)
    if i < 2:
        pg.g.line([x + LW + 4, LY, x + LW + 4, LY + LH], fill=RULE, width=1)
pg.line(18, LY + LH + 6, PAGE_W - 36, INK, 1)

# ------------------------------------------------------------------ the grid of ten
GRID = [
    dict(n=4, place="Ras Tanura", beat="War", region="MID. EAST", tagk="CLAIM",
         chip="4 DOWNED", chipbg=(30, 34, 44), chipfg=(240, 180, 90),
         head="Houthis say they hit the Ras Tanura refinery",
         body="Air defences downed 4 drones over the plant; satellite imagery shows black smoke."),
    dict(n=5, place="Ukraine", beat="War", region="EUROPE", tagk="REPORTED",
         chip="5 REGIONS", chipbg=(30, 34, 44), chipfg=(240, 180, 90),
         head="Russian strikes cut power across five regions",
         body="Five killed; the Zaporizhzhia nuclear plant lost outside power a 17th time."),
    dict(n=6, place="Gaza City", beat="War", region="MID. EAST", tagk="REPORTED",
         chip="AL-SHATI", chipbg=(240, 234, 222), chipfg=DARKRED,
         head="Israeli strike kills Hamas security chief",
         body="Col. Abu al-Ouf, his wife and two daughters died in Al-Shati camp; 12 wounded."),
    dict(n=7, place="Kyiv", beat="War", region="EUROPE", tagk="CLAIM",
         chip="1ST LASER", chipbg=(234, 238, 244), chipfg=STEEL,
         head="Ukraine says it downed a jet drone with a laser",
         body="The Blysk laser destroyed a jet-powered Geran \u2014 a world first, still in testing."),
    dict(n=8, place="Moscow", beat="War", region="EUROPE", tagk="REPORTED",
         chip="490,334", chipbg=(240, 234, 222), chipfg=DARKRED,
         head="Leaked data put Russian war dead near 500,000",
         body="BBC and Mediazona analysed hacked records naming 490,334 dead; toll may hit 700,000."),
    dict(n=9, place="Honiara", beat="Diplomacy", region="OCEANIA", tagk="OFFICIAL",
         chip="A$740M", chipbg=(232, 240, 238), chipfg=TEAL,
         head="Solomons sign security pact with Australia",
         body="Australia becomes the primary security partner: A$740m over 10 years, no bases."),
    dict(n=10, place="Tiangong", beat="Space", region="E. ASIA", tagk="OFFICIAL",
         chip="DOCKED", chipbg=(30, 30, 58), chipfg=(240, 200, 90),
         head="Shenzhou-24 docks; first Pakistani in orbit",
         body="Zeeshan Ali, 40, starts a week of experiments with Tang Hongbo and Wu Yi."),
    dict(n=11, place="Washington", beat="Trade", region="N. AMERICA", tagk="OFFICIAL",
         chip="14 HIT", chipbg=(232, 240, 238), chipfg=TEAL,
         head="US proposes new tariffs on 14 trading partners",
         body="An 8-month Section 301 probe of 16 partners: China 20%; Mexico, Norway spared."),
    dict(n=12, place="Hormuz", beat="Sea lanes", region="MID. EAST", tagk="REPORTED",
         chip="2 AFIRE", chipbg=(30, 34, 44), chipfg=(240, 180, 90),
         head="Two tankers hit naval mines in the Strait of Hormuz",
         body="Iran says two 'rogue' oil tankers struck mines and caught fire in the strait."),
    dict(n=13, place="Dhaka", beat="Labour", region="S. ASIA", tagk="CONFIRMED",
         chip="+36%", chipbg=(232, 240, 238), chipfg=TEAL,
         head="Bangladesh lifts garment minimum wage by 36%",
         body="Wage board sets Tk 17,000 a month, up from Tk 12,500, after weeks of protests."),
]

GY, GW, GH = 598, 191, 98
for idx, m in enumerate(GRID):
    col, row = idx % 5, idx // 5
    x = 18 + col * (GW + 8)
    y = GY + row * (GH + 10)
    pg.box(x, y, GW, 28, m["chipbg"])
    pg.txt(x + 8, y + 5, m["chip"], F(SERIF_B, 15), m["chipfg"])
    _pw = pg.wide(m["tagk"], F(SANS_B, 10)) + 12
    pg.pill(x + GW - _pw - 4, y + 6, m["tagk"], m["tagk"])
    pg.badge(x + 2, y + 33, m["n"], REGION_INK[m["region"]], r=8)
    pg.kick(x + 24, y + 36, m["place"], m["beat"], m["region"])
    ty = pg.para(x + 2, y + 50, m["head"], F(SERIF_B, 12), INK, GW - 4, lead=1.12)
    pg.para(x + 2, ty + 1, m["body"], F(SANS, 8), BODY, GW - 4, lead=1.18)
    if col < 4:
        pg.g.line([x + GW + 4, y, x + GW + 4, y + GH], fill=RULE, width=1)
pg.line(18, GY + 2 * GH + 12, PAGE_W - 36, RULE, 1)


# ------------------------------------------------------------------ map + index
BY = GY + 2 * GH + 26  # 820
pg.txt(18, BY, "WHERE IT HAPPENED \u2014 PINS 1\u201313", F(SANS_B, 10), DARKRED)

DOTS = [
    "                                                                                                    ",
    "        oooo                                                                                        ",
    "     oooooooooo      oo                                                                             ",
    "   oooooooooooooo  oooooo        oooooo  oooooooo                                                   ",
    "  ooooooooooooooo   oooooo    ooooooooooooooooooooooo                                               ",
    "   oooooooooooo      oo     oooooooooooooooooooooooooooooo                                          ",
    "    ooooooooo              ooooooooo oooooooooooooooooooooooo                                       ",
    "     ooooooo                ooooooo   oooooooooooooooooooooooooo                                    ",
    "      ooooo                  ooooo     ooooooooooooooooooooooooooooo                                ",
    "       ooo                   oooo       oooooooooooooooooooooooooooooo                              ",
    "       oo                    ooo          ooooooooooooooooooooooooooooo                             ",
    "      ooo                    oo            oooooooooooo ooooooooooooooooo                            ",
    "      oooo                   o              ooooooooo    oooooooooooooooooo                           ",
    "       oooo                                 ooooooo      ooooooooooooooooo                          ",
    "        ooooo                                ooooo        oooooooooooooooooo                        ",
    "         ooooo                                ooo          ooooooooooooooooo                        ",
    "          oooo                                               oooooooooooooooo                       ",
    "          ooo                                                  ooooooooooooo                        ",
    "          oo                                                    ooooooooooo                         ",
    "                                                                 ooooooo                            ",
    "                                                                  ooooo                             ",
]
MX, MY0, PITCH = 18, BY + 18, 3
for r, rowtxt in enumerate(DOTS):
    for c, ch in enumerate(rowtxt):
        if ch == "o":
            pg.g.ellipse([MX + c * PITCH, MY0 + r * PITCH, MX + c * PITCH + 2, MY0 + r * PITCH + 2],
                         fill=(178, 172, 156))
PINS = {1: (24, 5), 2: (74, 9), 3: (47, 4), 4: (60, 9), 5: (55, 4), 6: (56, 7),
        7: (54, 3), 8: (58, 3), 9: (95, 15), 10: (79, 6), 11: (20, 6),
        12: (62, 8), 13: (73, 8)}
for n, (c, r) in PINS.items():
    px, py = MX + c * PITCH, MY0 + r * PITCH
    pg.g.ellipse([px - 6, py - 6, px + 7, py + 7], fill=RED)
    f = F(SANS_B, 8)
    s = str(n)
    pg.txt(px - pg.wide(s, f) / 2 + 0.5, py - 4, s, f, (255, 255, 255))

LEGEND = [("S. ASIA", 9), ("N. AMERICA", 8), ("EUROPE", 6), ("MID. EAST", 6),
          ("AFRICA", 4), ("E. ASIA", 3), ("S. AMERICA", 2), ("OCEANIA", 1),
          ("WORLD & SPACE", 1)]
lx, ly = 18, BY + 88
for name, v in LEGEND:
    pg.box(lx, ly + 2, 7, 7, REGION_INK[name])
    label = f"{name} {v}"
    pg.txt(lx + 11, ly, label, F(SANS, 8), BODY)
    lx += 11 + pg.wide(label, F(SANS, 8)) + 10
    if lx > 250:
        lx = 18
        ly += 12
pg.txt(18, ly + 14, "HOW SURE: OFFICIAL = authority's record \u00b7 CONFIRMED = two or more wires",
       F(SANS, 8), GREY)
pg.txt(18, ly + 25, "REPORTED = one outlet's reporting \u00b7 CLAIM = one side's account, unverified",
       F(SANS, 8), GREY)

AX = 336
pg.txt(AX, BY, "ALSO ON THURSDAY \u2014 STORIES 14\u201340, COLOUR-MATCHED BY REGION",
       F(SANS_B, 10), DARKRED)
INDEX = [
    (14, "N. AMERICA", "Washington: weekly jobless claims fall again (Reuters)"),
    (15, "N. AMERICA", "New York: Nvidia sell-off drags S&P \u22120.3%, Nasdaq \u22120.6% (Reuters)"),
    (16, "EUROPE", "Brussels: EU sets quotas on Chinese hybrid cars (Reuters)"),
    (17, "S. AMERICA", "Cartagena: police free 20 supermarket hostages (AP)"),
    (18, "AFRICA", "Blue Nile: Sudan drone strikes kill 19 civilians (Reuters)"),
    (19, "MID. EAST", "Baghdad: Saudi national jailed 45 years in Iraq (Reuters)"),
    (20, "AFRICA", "Cairo: fuel tanker crash kills at least 31 (AP)"),
    (21, "N. AMERICA", "Gulf of Mexico: search for six aboard crashed plane (AP)"),
    (22, "S. ASIA", "Islamabad: PIA shifts UK flights to its own 777s (Reuters)"),
    (23, "S. ASIA", "India: Suryavanshi, 15, smashes 204 off 53 balls (Cricinfo)"),
    (24, "S. ASIA", "India: IITs add 6,900 seats in robotics, AI, space (Govt)"),
    (25, "E. ASIA", "Shanghai: party chief Chen Jining under investigation (Reuters)"),
    (26, "WORLD & SPACE", "Dimorphos: ESA's Hera reveals the DART crater (ESA)"),
    (27, "S. AMERICA", "Brazil: Wolbachia mosquitoes cut virus infections 68% (Study)"),
    (28, "S. ASIA", "Kuala Lumpur: Malaysia sues Google for RM600m (Reuters)"),
    (29, "AFRICA", "Cameroon: elephants kill a Swiss tourist, injure others (AP)"),
    (30, "N. AMERICA", "Iowa: Army blows up 5 tonnes of lead explosives (AP)"),
    (31, "MID. EAST", "Hodeidah: coalition strikes after Houthi attacks (Reuters)"),
    (32, "MID. EAST", "Gaza: UN says staff sacked on unfounded claims (Guardian)"),
    (33, "S. ASIA", "New Delhi: India marks 77th Constitution Day (PTI)"),
    (34, "N. AMERICA", "Washington: America marks Thanksgiving Day (AP)"),
    (35, "AFRICA", "Kinshasa: Ebola cases pass 12,000 \u2014 5,904 dead (Reuters)"),
    (36, "E. ASIA", "Seoul: Bank of Korea raises rates to 3.25% (Reuters)"),
    (37, "S. ASIA", "Bangkok: refinery blast injures nine, three critical (AP)"),
    (38, "S. ASIA", "Bogor: gold-mine flood toll reaches 16, 10 missing (AP)"),
    (39, "N. AMERICA", "Miami: FedEx cargo jet overruns the runway (NYT)"),
    (40, "EUROPE", "El Hierro: 1,990 migrants arrive in a record day (Independent)"),
]
COLW = 334
for i, (n, region, txt) in enumerate(INDEX):
    col, row = i // 14, i % 14
    x = AX + col * COLW
    y = BY + 16 + row * 9
    pg.box(x, y + 1, 4, 7, REGION_INK[region])
    pg.txt(x + 8, y, f"{n}", F(SANS_B, 9), INK)
    pg.txt(x + 26, y, txt, F(SANS, 8), BODY)

# ------------------------------------------------------------------ date check + footer
FY = 978
pg.line(18, FY - 6, PAGE_W - 36, INK, 1)
pg.box(18, FY, PAGE_W - 36, 30, SHADE)
pg.box(18, FY, 102, 15, RED)
pg.txt(26, FY + 2, "DATE CHECK", F(SANS_B, 10), (255, 255, 255))
pg.txt(128, FY + 3,
       "Not 26 November: Nvidia reinstates Jensen Huang (24 Nov) \u00b7 COP31 ends without a pact (22 Nov) \u00b7 Belgium strike grounds flights (23 Nov)",
       F(SANS, 8), BODY)
pg.txt(128, FY + 16,
       "US shelves Russia business-deal peace plan (25 Nov) \u00b7 Shenzhou-24's launch (25 Nov) \u2014 today is the docking \u00b7 The parade itself: now Saturday 28 Nov",
       F(SANS, 8), BODY)
pg.txt(18, 1013,
       "Every story happened, or was first reported, on Thursday 26 November 2026 \u00b7 Sources are named on each story \u00b7 Original vector art, drawn for this page",
       F(SANS, 8), GREY)

pg.im.save(TARGET, optimize=True)
print("wrote", TARGET, os.path.getsize(TARGET), "bytes")
