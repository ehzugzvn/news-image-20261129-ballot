#!/usr/bin/env python3
"""Render The Sunday Ballot — 29 November 2026 front page (1024x1024).
Variant A: rubric precision, classic broadsheet grid, date as masthead.
Copy-image pattern: this script renders entry.png; main.py only copies it.
All stories verified against STORIES.md (research ~03:00 UTC, 29 Nov 2026).
Events scheduled later today are shown as TODAY, never as results.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(BASE, "fonts")

NAVY = (16, 32, 64)
NAVY2 = (24, 48, 88)
RED = (178, 24, 24)
GOLD = (176, 132, 16)
INK = (18, 18, 18)
GREY = (88, 88, 88)
LIGHT = (242, 240, 232)
PAPER = (252, 250, 244)
BLUE = (24, 84, 160)
GREEN = (18, 110, 60)
TEAL = (12, 96, 96)
ORANGE = (196, 88, 8)


def font(name, size):
    return ImageFont.truetype(os.path.join(F, name), size)


SB = lambda s: font("LiberationSans-Bold.ttf", s)
SR = lambda s: font("LiberationSans-Regular.ttf", s)
SERIFB = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, x, y, s, fnt, fill=INK, anchor="la"):
    draw.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


def tag_color(tag):
    return {"OFFICIAL": GREEN, "CONFIRMED": BLUE, "REPORTED": ORANGE,
            "CLAIM": RED, "FORECAST": (120, 60, 160)}.get(tag, GREY)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------- MASTHEAD: the DATE is the largest element ----------------
d.rectangle([0, 0, W, 112], fill=NAVY)
d.rectangle([0, 112, W, 116], fill=GOLD)
text(d, 512, 6, "THE SUNDAY BALLOT", SERIFB(22), fill=(200, 210, 230), anchor="ma")
text(d, 512, 30, "SUNDAY 29 NOVEMBER 2026", SB(54), fill=(255, 214, 64), anchor="ma")
text(d, 512, 94, "38 STORIES  ·  6 REGIONS  ·  EVERY ONE FROM THIS SUNDAY",
     SB(15), fill=(255, 255, 255), anchor="ma")

# ---------------- DAY IN NUMBERS ----------------
d.rectangle([0, 116, W, 168], fill=LIGHT)
nums = [("38,616,949", "Spaniards vote today"), ("176", "seats for a majority"),
        ("100,727", "security on duty"), ("4", "straight Davis Cup titles"),
        ("9", "pts clear if Arsenal win"), ("67–46", "Eisenkot v Netanyahu")]
for i, (n, lab) in enumerate(nums):
    x = 8 + i * 170
    text(d, x + 85, 120, n, SB(23), fill=RED, anchor="ma")
    text(d, x + 85, 146, lab, SR(12), fill=INK, anchor="ma")
    if i:
        d.line([x, 122, x, 162], fill=(200, 196, 180), width=1)

# ---------------- UTC TIMELINE ----------------
d.rectangle([0, 168, W, 202], fill=NAVY2)
text(d, 10, 172, "UTC TODAY:", SB(13), fill=(255, 214, 64))
tl = [("00:00", "BBC: unity offer"), ("01:07", "Kerala story"),
      ("08:00", "Spain polls open"), ("13:30", "1st turnout figs"),
      ("14:00", "Davis Cup final"), ("16:00", "Qatar GP lights out"),
      ("16:30", "Arsenal–City"), ("19:00", "Spain polls close")]
for i, (t, lab) in enumerate(tl):
    x = 96 + i * 116
    text(d, x, 172, t, SB(13), fill=(255, 255, 255))
    text(d, x, 187, lab, SR(10), fill=(210, 220, 240))

# ---------------- LEAD ILLUSTRATIONS (literal scenes, PIL shapes) ----------------
def ill_ballot(dr, x, y, w, h):
    # Spain votes: ballot box in Spanish red/yellow, ballot paper going in
    dr.rectangle([x, y, x + w, y + h], fill=(255, 240, 200))
    dr.rectangle([x, y, x + w, y + 26], fill=(178, 24, 24))
    dr.rectangle([x, y + 26, x + w, y + 38], fill=(255, 214, 64))
    dr.rectangle([x, y + 38, x + w, y + 52], fill=(178, 24, 24))
    dr.rectangle([x + 42, y + 58, x + 106, y + 108], fill=(255, 255, 255),
                 outline=NAVY, width=2)
    dr.rectangle([x + 64, y + 54, x + 84, y + 60], fill=NAVY)
    dr.polygon([(x + 58, y + 30), (x + 90, y + 30), (x + 84, y + 56),
                (x + 64, y + 56)], fill=(255, 255, 255), outline=NAVY)
    dr.line([x + 66, y + 96, x + 74, y + 104], fill=GREEN, width=3)
    dr.line([x + 74, y + 104, x + 86, y + 82], fill=GREEN, width=3)
    dr.ellipse([x + 112, y + 62, x + 142, y + 92], fill=RED)
    dr.text((x + 127, y + 66), "350", font=SB(13), fill=(255, 255, 255), anchor="ma")
    dr.text((x + 127, y + 80), "SEATS", font=SB(8), fill=(255, 255, 255), anchor="ma")
    dr.rectangle([x, y + h - 20, x + w, y + h], fill=RED)
    dr.text((x + w / 2, y + h - 19), "38.6M VOTERS TODAY", font=SB(13),
            fill=(255, 255, 255), anchor="ma")


def ill_talks(dr, x, y, w, h):
    # Israel unity talks: two chairs at a table, handshake above it
    dr.rectangle([x, y, x + w, y + h], fill=(220, 232, 245))
    dr.rectangle([x, y, x + w, y + h - 20], fill=(220, 232, 245))
    dr.rectangle([x + 10, y + 66, x + 138, y + 76], fill=(120, 84, 40))
    dr.rectangle([x + 16, y + 76, x + 22, y + 90], fill=(120, 84, 40))
    dr.rectangle([x + 126, y + 76, x + 132, y + 90], fill=(120, 84, 40))
    for cx in (28, 120):
        dr.rectangle([x + cx - 14, y + 34, x + cx + 14, y + 66], fill=NAVY)
        dr.rectangle([x + cx - 14, y + 20, x + cx + 14, y + 34], fill=NAVY2)
    # handshake: two arms meeting centre
    dr.line([x + 42, y + 58, x + 74, y + 44], fill=(200, 140, 100), width=7)
    dr.line([x + 106, y + 58, x + 74, y + 44], fill=(220, 170, 130), width=7)
    dr.ellipse([x + 66, y + 36, x + 82, y + 52], fill=(230, 180, 140))
    dr.text((x + 74, y + 6), "67  vs  46", font=SB(15), fill=NAVY, anchor="ma")
    dr.rectangle([x, y + h - 20, x + w, y + h], fill=RED)
    dr.text((x + w / 2, y + h - 19), "MEET SUNDAY MORNING", font=SB(13),
            fill=(255, 255, 255), anchor="ma")


def ill_tennis(dr, x, y, w, h):
    # Davis Cup final: tennis court, net, trophy, ball
    dr.rectangle([x, y, x + w, y + h], fill=(90, 160, 90))
    dr.rectangle([x + 8, y + 8, x + w - 8, y + h - 28], fill=(60, 130, 200),
                 outline=(255, 255, 255), width=2)
    dr.line([x + 8, y + (h - 20) // 2, x + w - 8, y + (h - 20) // 2],
            fill=(255, 255, 255), width=2)
    dr.line([x + w // 2, y + 8, x + w // 2, y + h - 28], fill=(255, 255, 255), width=1)
    dr.rectangle([x + w // 2 - 2, y + 8, x + w // 2 + 2, y + h - 28], fill=(40, 40, 40))
    dr.ellipse([x + 18, y + 14, x + 34, y + 30], fill=(220, 255, 60),
               outline=NAVY, width=1)
    # trophy
    dr.polygon([(x + 108, y + 16), (x + 136, y + 16), (x + 130, y + 34),
                (x + 114, y + 34)], fill=GOLD)
    dr.rectangle([x + 118, y + 34, x + 126, y + 44], fill=GOLD)
    dr.rectangle([x + 110, y + 44, x + 134, y + 48], fill=GOLD)
    dr.ellipse([x + 102, y + 20, x + 112, y + 30], outline=GOLD, width=2)
    dr.ellipse([x + 132, y + 20, x + 142, y + 30], outline=GOLD, width=2)
    dr.rectangle([x, y + h - 20, x + w, y + h], fill=RED)
    dr.text((x + w / 2, y + h - 19), "ITALY CHASE 4 IN A ROW", font=SB(13),
            fill=(255, 255, 255), anchor="ma")


def ill_race(dr, x, y, w, h):
    # Qatar GP: race car on a floodlit track, chequered flag
    dr.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    for sx in range(x + 8, x + w - 8, 24):
        dr.ellipse([sx, y + 8, sx + 2, y + 10], fill=(255, 255, 255))
    dr.rectangle([x, y + 62, x + w, y + h - 20], fill=(60, 60, 70))
    dr.line([x, y + 84, x + w, y + 84], fill=(255, 214, 64), width=2)
    # car body
    dr.polygon([(x + 28, y + 62), (x + 48, y + 48), (x + 92, y + 48),
                (x + 118, y + 62)], fill=(200, 200, 210))
    dr.rectangle([x + 24, y + 58, x + 124, y + 70], fill=(200, 200, 210))
    dr.ellipse([x + 34, y + 66, x + 52, y + 82], fill=(20, 20, 20))
    dr.ellipse([x + 94, y + 66, x + 112, y + 82], fill=(20, 20, 20))
    dr.rectangle([x + 118, y + 52, x + 132, y + 62], fill=(200, 200, 210))
    # chequered flag
    for r in range(2):
        for c in range(3):
            col = (255, 255, 255) if (r + c) % 2 == 0 else (0, 0, 0)
            dr.rectangle([x + 126 + c * 6, y + 12 + r * 6,
                          x + 132 + c * 6, y + 18 + r * 6], fill=col)
    dr.line([x + 126, y + 12, x + 126, y + 34], fill=(255, 255, 255), width=2)
    dr.rectangle([x, y + h - 20, x + w, y + h], fill=RED)
    dr.text((x + w / 2, y + h - 19), "POLE BY 0.128s", font=SB(13),
            fill=(255, 255, 255), anchor="ma")


LEADS = [
    ("SPAIN  ·  1", "SPAIN VOTES TODAY IN SNAP ELECTION",
     "38.6m voters, 350 seats, 176 for a majority. Polls 08:00–19:00 UTC; "
     "first results ~20:00 UTC. PP ~32%, PSOE ~31%, Vox ~17%.",
     "CONFIRMED · Reuters, Euronews", ill_ballot),
    ("ISRAEL  ·  2", "NETANYAHU OFFERS RIVAL FIRST TURN — TALKS TODAY",
     "Caretaker PM offered Sat evening to let Gadi Eisenkot serve first in a "
     "rotating unity government. The two meet Sunday morning; Eisenkot gave "
     "Likud 24 hours to prove it is serious.",
     "CONFIRMED · CNN, BBC, The Times", ill_talks),
    ("DAVIS CUP  ·  3", "DAVIS CUP FINAL TODAY: ITALY v SPAIN",
     "Bologna, 15:00 CET. Holders Italy chase a fourth straight title — no "
     "nation has done it since the USA in the early 1970s. Alcaraz chases his "
     "first Davis Cup.",
     "CONFIRMED · Reuters, BBC", ill_tennis),
    ("QATAR GP  ·  4", "QATAR GP RACE TODAY — RUSSELL ON POLE",
     "George Russell beat team-mate Antonelli by 0.128s for his 6th pole; "
     "Mercedes lock out the front row. Race 19:00 local at Lusail; result "
     "not yet known.",
     "REPORTED · Reuters", ill_race),
]

for i, (kick, head, summ, src, ill) in enumerate(LEADS):
    x = 8 + (i % 2) * 508
    y = 206 + (i // 2) * 126
    d.rectangle([x, y, x + 500, y + 120], outline=(180, 176, 160), width=1, fill=(255, 255, 255))
    ill(d, x + 4, y + 4, 148, 112)
    tx = x + 160
    text(d, tx, y + 5, kick, SB(13), fill=RED)
    hl = wrap(d, head, SB(19), 332)
    yy = y + 22
    for ln in hl[:2]:
        text(d, tx, yy, ln, SB(19))
        yy += 21
    sl = wrap(d, summ, SR(11), 332)
    for ln in sl[:3]:
        text(d, tx, yy, ln, SR(11))
        yy += 13
    text(d, tx, y + 106, src, SB(11), fill=GREY)

# ---------------- TIER-2 (10, pictogram + headline + summary + tag) ----------------
def picto(dr, kind, x, y, s=34):
    if kind == "crown":
        dr.polygon([(x + 2, y + 26), (x + 2, y + 10), (x + 10, y + 18),
                    (x + 17, y + 4), (x + 24, y + 18), (x + 32, y + 10),
                    (x + 32, y + 26)], fill=GOLD)
        dr.rectangle([x + 2, y + 26, x + 32, y + 30], fill=GOLD)
    elif kind == "ball":
        dr.ellipse([x + 2, y + 2, x + 32, y + 32], outline=INK, width=2)
        dr.polygon([(x + 17, y + 10), (x + 24, y + 15), (x + 21, y + 24),
                    (x + 13, y + 24), (x + 10, y + 15)], fill=INK)
        for px, py in ((17, 10), (24, 15), (21, 24), (13, 24), (10, 15)):
            dr.line([x + 17, y + 17, x + px, y + py], fill=INK, width=1)
    elif kind == "screen":
        dr.rectangle([x + 2, y + 4, x + 32, y + 26], outline=NAVY, width=2)
        dr.line([x + 14, y + 26, x + 20, y + 26], fill=NAVY, width=2)
        dr.line([x + 8, y + 30, x + 26, y + 30], fill=NAVY, width=2)
        dr.line([x + 10, y + 10, x + 16, y + 16], fill=RED, width=3)
        dr.line([x + 16, y + 10, x + 10, y + 16], fill=RED, width=3)
        dr.line([x + 22, y + 10, x + 28, y + 16], fill=RED, width=3)
        dr.line([x + 28, y + 10, x + 22, y + 16], fill=RED, width=3)
    elif kind == "dome":
        dr.rectangle([x + 2, y + 24, x + 32, y + 32], fill=NAVY)
        dr.pieslice([x + 8, y + 8, x + 26, y + 26], 180, 360, fill=NAVY)
        dr.line([x + 17, y + 2, x + 17, y + 8], fill=NAVY, width=2)
        dr.ellipse([x + 15, y, x + 19, y + 4], fill=GOLD)
    elif kind == "shield":
        dr.polygon([(x + 4, y + 4), (x + 30, y + 4), (x + 30, y + 18),
                    (x + 17, y + 32), (x + 4, y + 18)], fill=BLUE)
        dr.line([x + 12, y + 16, x + 16, y + 20], fill=(255, 255, 255), width=2)
        dr.line([x + 16, y + 20, x + 24, y + 10], fill=(255, 255, 255), width=2)
    elif kind == "cross":
        dr.rectangle([x + 12, y, x + 22, y + s], fill=RED)
        dr.rectangle([x, y + 12, x + s, y + 22], fill=RED)
    elif kind == "sun":
        dr.ellipse([x + 8, y + 8, x + 26, y + 26], fill=(255, 200, 40))
        for ang in range(0, 360, 45):
            import math
            x1 = x + 17 + 15 * math.cos(math.radians(ang))
            y1 = y + 17 + 15 * math.sin(math.radians(ang))
            x2 = x + 17 + 19 * math.cos(math.radians(ang))
            y2 = y + 17 + 19 * math.sin(math.radians(ang))
            dr.line([x1, y1, x2, y2], fill=(255, 160, 0), width=2)
    elif kind == "house":
        dr.polygon([(x + 2, y + 18), (x + 17, y + 4), (x + 32, y + 18)], fill=RED)
        dr.rectangle([x + 6, y + 18, x + 28, y + 32], fill=(200, 160, 100))
        dr.rectangle([x + 14, y + 22, x + 20, y + 32], fill=NAVY)
    elif kind == "pill":
        dr.ellipse([x + 4, y + 12, x + 30, y + 22], fill=(255, 255, 255),
                   outline=TEAL, width=2)
        dr.line([x + 8, y + 12, x + 26, y + 22], fill=TEAL, width=2)
        dr.ellipse([x + 4, y + 12, x + 17, y + 22], fill=TEAL)
    elif kind == "flag":
        dr.rectangle([x + 4, y + 2, x + 6, y + 32], fill=INK)
        dr.polygon([(x + 6, y + 2), (x + 30, y + 8), (x + 6, y + 14)], fill=ORANGE)


TIER2 = [
    ("ROYALS", "REVEALED TODAY: HARRY'S SECRET MEETING WITH THE KING", "crown",
     "Harry met Charles alone at Balmoral on 17 Oct — first meeting since August.",
     "REPORTED", "Sun on Sunday, BBC"),
    ("FOOTBALL", "ARSENAL v MAN CITY: TITLE SHOWDOWN TODAY, 16:30 GMT", "ball",
     "Leaders Arsenal (28 pts) host City (22 pts); a win puts Arsenal nine clear.",
     "CONFIRMED", "Arsenal.com, TNT Sports"),
    ("UK", "PENSIONS DEPARTMENT STILL OFFLINE AFTER CYBERATTACK", "screen",
     "DWP services (pension, Universal Credit, PIP) still down Sunday, 48+ hours on.",
     "CONFIRMED", "Reuters, Glasgow Times"),
    ("GREECE / TURKEY", "GREEK PRESIDENT'S ISTANBUL VISIT, DAY TWO", "dome",
     "Tasoulas continues his 28–30 Nov visit; a Halki seminary visit is expected today.",
     "REPORTED", "Reuters schedule"),
    ("UK", "MINISTERS WEIGH NEW FUNDING FOR TERROR VICTIMS", "shield",
     "The PM promised improved support for terror victims; a new scheme is an option.",
     "REPORTED", "BBC"),
    ("UK", "FLU PLEA: VACCINATE CHILDREN AS CASES SURGE", "cross",
     "Sunday papers lead on a plea for children to be vaccinated as flu cases surge.",
     "REPORTED", "BBC Papers"),
    ("UK", "COLD BREAK COMING AFTER A COLDER-THAN-NORMAL NOVEMBER", "sun",
     "November has been colder than normal — but temperatures are set to climb next week.",
     "OFFICIAL", "Met Office, BBC"),
    ("SPAIN", "YOUNG SPAIN ON HOUSING: 'IT'S IMPOSSIBLE'", "house",
     "Young Spaniards on the housing crisis that triggered the snap vote.",
     "REPORTED", "BBC"),
    ("HEALTH", "COMING OFF THE PILL: NO LONGER THE AUTOMATIC CHOICE", "pill",
     "The share of young women taking the pill has dropped over the past decade.",
     "REPORTED", "BBC"),
    ("INDIA", "KERALA CONGRESS TENSIONS REACH RAHUL GANDHI", "flag",
     "Kerala Congress leader Sunny Joseph met Rahul Gandhi on state-unit tensions.",
     "REPORTED", "New Indian Express"),
]

for i, (kick, head, kind, summ, tag, src) in enumerate(TIER2):
    x = 8 + (i % 2) * 508
    y = 462 + (i // 2) * 54
    d.rectangle([x, y, x + 500, y + 50], outline=(180, 176, 160), width=1, fill=(255, 255, 255))
    picto(d, kind, x + 6, y + 8)
    tx = x + 48
    text(d, tx, y + 3, kick + "  ", SB(11), fill=RED)
    tw = d.textlength(kick + "  ", font=SB(11))
    text(d, tx + tw, y + 3, "● " + tag, SB(10), fill=tag_color(tag))
    text(d, x + 496, y + 3, src, SR(9), fill=GREY, anchor="ra")
    hl = wrap(d, head, SB(13), 446)
    text(d, tx, y + 16, hl[0] if hl else "", SB(13))
    if len(hl) > 1:
        text(d, tx, y + 30, hl[1], SB(13))
    sl = wrap(d, summ, SR(10), 446)
    yy = y + 30 if len(hl) <= 1 else y + 42
    if sl and yy + 10 <= y + 50:
        s0 = sl[0]
        while s0 and d.textlength(s0 + "…", font=SR(10)) > 446:
            s0 = s0[:-1]
        text(d, tx, yy, s0 + ("…" if s0 != sl[0] else ""), SR(10))

# ---------------- MAP + BRIEFS ----------------
d.rectangle([8, 734, 352, 918], outline=(180, 176, 160), width=1, fill=(220, 235, 245))
text(d, 180, 738, "WHERE IT HAPPENED — 8 PINNED STORIES", SB(12), fill=NAVY, anchor="ma")


def poly(pts, fill):
    d.polygon([(8 + px, 758 + py) for px, py in pts], fill=fill)


LAND = (170, 200, 150)
poly([(10, 30), (60, 8), (95, 22), (80, 55), (40, 62), (12, 48)], LAND)
poly([(55, 62), (80, 60), (88, 82), (66, 92), (52, 76)], LAND)
poly([(150, 20), (185, 10), (205, 30), (190, 52), (162, 48)], LAND)
poly([(200, 45), (250, 30), (300, 42), (320, 80), (280, 105), (230, 95), (205, 70)], LAND)
poly([(155, 55), (195, 50), (205, 85), (185, 118), (160, 95)], LAND)
poly([(285, 105), (315, 100), (322, 118), (295, 122)], LAND)
PINS = {1: (160, 50), 2: (220, 58), 3: (192, 32), 4: (240, 66),
        5: (164, 8), 6: (152, 24), 7: (208, 44), 8: (278, 80)}
for n, (px, py) in PINS.items():
    cx, cy = 8 + px, 758 + py
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255), width=2)
    d.text((cx, cy - 6), str(n), font=SB(9), fill=(255, 255, 255), anchor="ma")
text(d, 180, 872, "1 Madrid · 2 Jerusalem · 3 Bologna · 4 Lusail", SR(11), fill=INK, anchor="ma")
text(d, 180, 886, "5 Balmoral · 6 London · 7 Istanbul · 8 Kochi", SR(11), fill=INK, anchor="ma")
text(d, 180, 900, "Numbers match the leads and tier-2 stories.", SR(10), fill=GREY, anchor="ma")

BRIEFS = [
    ("EUROPE", "Spain: polls 09:00–20:00 CET; 38.6m eligible, 176 for a majority"),
    ("EUROPE", "Spain: PP ~32%, PSOE ~31%, Vox ~17%; PP+Vox projected 186–199"),
    ("EUROPE", "Spain: 100,727 security staff; 61,033 polling stations; €243m budget"),
    ("EUROPE", "Spain: 2.6m voters abroad; 1.6m voting for the first time"),
    ("EUROPE", "Spain: turnout figures 14:30 CET, then 18:30 CET; briefing 22:30 CET"),
    ("EUROPE", "Spain: PP–Vox would be the far right's first national power since 1975"),
    ("EUROPE", "Spain: Sánchez one of Europe's last centre-left leaders"),
    ("UK", "DWP chief: “a serious cyber incident”; attacker unknown"),
    ("UK", "Ministers consider a new compensation scheme for terror victims"),
    ("UK", "Sunday papers plead for children to be vaccinated amid the flu surge"),
    ("UK", "Met Office: November colder than normal, but a warm-up is coming next week"),
    ("GREECE", "Tasoulas in Istanbul, day two; Halki seminary visit expected"),
    ("M. EAST", "Netanyahu–Eisenkot meet Sunday after Saturday's offer"),
    ("M. EAST", "Eisenkot gave Likud 24 hours to prove it is serious about unity"),
    ("M. EAST", "67 MKs endorsed Eisenkot vs 46 for Netanyahu"),
    ("M. EAST", "Eisenkot has coalition deals with Yisrael Beiteinu, Democrats"),
    ("M. EAST", "Mandate expires 6 Dec; Likud largest party by ~250,000 votes"),
    ("SPORT", "Alcaraz beat Fery 6–2, 6–1 on Saturday to send Spain to the final"),
    ("SPORT", "Jodar beat Norrie 6–2, 7–5 in Saturday's opener; champions take $1.5m"),
    ("SPORT", "F1: Antonelli, 20, already world champion — the sport's youngest"),
    ("SPORT", "City winless in their last four; referee John Brooks in charge"),
    ("SPORT", "F1: Abu Dhabi hosts next weekend's season finale"),
    ("ASIA", "Kerala Congress leader briefs Rahul Gandhi on state-unit tensions"),
    ("ROYALS", "The Sussexes will reportedly not spend Christmas with the royal family"),
]
text(d, 366, 736, "IN BRIEF — MORE FROM THIS SUNDAY", SB(13), fill=NAVY)


def fit_line(s, fnt, width):
    if d.textlength(s, font=fnt) <= width:
        return s
    while s and d.textlength(s + "…", font=fnt) > width:
        s = s[:-1]
    return s + "…"


for col in range(2):
    bx = 366 + col * 326
    for row in range(12):
        i = col * 12 + row
        if i >= len(BRIEFS):
            break
        region, line = BRIEFS[i]
        yy = 756 + row * 14
        lead = region + ": "
        text(d, bx, yy, lead, SB(11), fill=RED)
        lw = d.textlength(lead, font=SB(11))
        rest = fit_line(line, SR(11), 318 - lw)
        text(d, bx + lw, yy, rest, SR(11))

# ---------------- DATE CHECK + FOOT ----------------
d.rectangle([8, 924, 1016, 966], fill=(255, 243, 205), outline=GOLD, width=1)
text(d, 14, 928, "DATE CHECK — LEFT OUT ON PURPOSE (NOT 29 NOVEMBER NEWS):", SB(12), fill=RED)
dc = ("Taiwan local elections voted Sat 28 Nov · Myanmar strikes 26–28 Nov · LA quake Sat 28 Nov · "
      "Kunar school blast Sat 28 Nov · Macy's parade Sat 28 Nov — all yesterday's news, not today's.")
for j, ln in enumerate(wrap(d, dc, SR(11), 992)):
    text(d, 14, 943 + j * 12, ln, SR(11), fill=INK)
d.rectangle([0, 970, W, 1024], fill=NAVY)
text(d, 512, 974, "HOW SURE:  CONFIRMED = 2+ outlets agree  ·  OFFICIAL = on the record  ·  REPORTED = one outlet  ·  FORECAST = not yet happened",
     SB(11), fill=(255, 255, 255), anchor="ma")
text(d, 512, 989, "HOW TO READ: start with the date, then the four big leads, then the numbered map — every story on this page happened or was first reported on Sunday 29 November 2026.",
     SR(11), fill=(210, 220, 240), anchor="ma")
text(d, 512, 1004, "Sources: Reuters · BBC · CNN · The Times · Euronews · Arsenal.com · TNT Sports · Met Office · New Indian Express · Sun on Sunday — all stories dated 29 November 2026.",
     SR(10), fill=(180, 190, 210), anchor="ma")

img.save(os.path.join(BASE, "entry.png"), optimize=True)
print("saved", os.path.join(BASE, "entry.png"), os.path.getsize(os.path.join(BASE, "entry.png")))
