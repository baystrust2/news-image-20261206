#!/usr/bin/env python3
"""Fresh PIL renderer for news-image-20261206.

Renders THE WORLD TODAY — Sunday 6 December 2026: a dense one-day news
poster (39 date-checked stories + schematic world map + UTC timeline).
Every story happened or was first reported on Sunday 6 December 2026.
Written from scratch in this post-open session.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

PAPER = (246, 241, 231)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
NAVY_LT = (38, 58, 99)
RED = (185, 28, 28)
GOLD = (180, 131, 31)
CARD = (255, 255, 255)
CARD_EDGE = (205, 198, 184)
MUTED = (90, 86, 76)
SEA = (214, 228, 235)
LAND = (196, 205, 178)

CAT_COLORS = {
    "CONFLICT": (185, 28, 28),
    "POLITICS": (29, 78, 216),
    "SPORT": (21, 128, 61),
    "COURTS": (109, 40, 217),
    "ECONOMY": (180, 83, 9),
    "SOCIETY": (15, 118, 110),
    "WEATHER": (3, 105, 161),
    "TECH": (124, 58, 237),
    "SCIENCE": (13, 148, 136),
}


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
F_REG = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, fnt, max_w, max_lines):
    """Wrap and truncate with ellipsis to max_lines."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "…", font=fnt) > max_w:
            lines[-1] = lines[-1][:-1]
        lines[-1] += "…"
    return lines


def draw_text_block(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
# (tag, headline, detail) — every item happened or was first reported
# on Sunday 6 December 2026.
FEATURED = [
    ("CONFLICT", "GAZA",
     "Israel kills Hamas military chief in overnight strike",
     "Nafiz Sabih dies in a Gaza City apartment strike before dawn; "
     "six killed in all, two of them children, 12 wounded."),
    ("POLITICS", "WASHINGTON",
     "Schumer: no sixth term in 2028",
     "The Senate's top Democrat tells the NYT he will not seek "
     "re-election, ending a near-50-year run in Congress."),
    ("CONFLICT", "RIYADH",
     "Drone slams into the Faisaliah Tower",
     "A drone hits Riyadh's landmark tower a day after Yemen's "
     "Houthis named it a target. No claim, no casualties reported."),
]

GRID = [
    ("POLITICS", "GAMBIA", "Count narrows in presidential race",
     "Barrow 39.1%, Darboe 35.2% with 89.6% counted; no winner yet."),
    ("CONFLICT", "UKRAINE", "12 dead as Russian strikes hit Kaniv dam",
     "Drones and missiles target energy sites as winter closes in."),
    ("POLITICS", "ISRAEL", "Eisenkot's midnight deadline",
     "Must tell the president by midnight he has a government — or ask for 14 days."),
    ("SPORT", "ABU DHABI", "Verstappen wins the F1 finale",
     "Passes Piastri on the penultimate lap; champion Antonelli third."),
    ("WEATHER", "ECUADOR", "El Niño floods kill one on the coast",
     "Torrential rain brings floods and landslides; three missing."),
    ("SOCIETY", "SENEGAL", "President visits Bargny boat families",
     "About 200 dead in one of Senegal's worst migration tragedies."),
    ("SOCIETY", "CHANNEL", "Three migrants die in two days",
     "Two men found dead after a small-boat crossing; a child died a day earlier."),
    ("SOCIETY", "AUSTRALIA", "Shark kills surfer in New South Wales",
     "A man in his 20s dies at Handkerchief Beach, south of Narooma."),
    ("TECH", "AUSTRALIA", "1.5m accounts cut in under-16 ban",
     "Meta deleted 1.5m accounts in year one of the social media ban."),
    ("COURTS", "NEW YORK", "Mangione lawyers seek 25 years, not life",
     "Ask a judge to cap the sentence for the 2024 CEO killing."),
    ("POLITICS", "SWEDEN", "Ebba Busch named foreign minister",
     "A vocal Israel supporter takes the post amid Gaza strains."),
    ("POLITICS", "FRANCE", "Paris to halve Russian tourist visas",
     "Barrot announces the 2027 cut in Estonia; diplomats face new curbs."),
    ("POLITICS", "LEBANON", "Hezbollah launches political campaign",
     "Movement vows a showdown to defend its existence after protests."),
    ("POLITICS", "VENEZUELA", "Machado convoy stoned on pilgrimage",
     "No one hurt; interim president Rodríguez condemns political violence."),
    ("CONFLICT", "CONGO", "Fighting nears Uvira, a year after peace deal",
     "Clashes push families toward Burundi as rebels advance."),
    ("POLITICS", "LONDON", "UK weighs backing Poland plan",
     "London considers supporting downing Russian drones over Ukraine."),
    ("POLITICS", "WASHINGTON", "CIA: Russia will not end war this winter",
     "Chief John Ratcliffe's assessment, reported on Sunday."),
    ("POLITICS", "MOSCOW", "Lavrov: never Ukraine in NATO",
     "Russia's foreign minister rules out Kyiv's membership outright."),
    ("POLITICS", "PAKISTAN", "Islamabad blames Indian 'proxy'",
     "Delhi calls the claim propaganda after the Reko Diq killings."),
    ("COURTS", "MADAGASCAR", "Warrant for ex-president Rajoelina",
     "Sought over five Boeing 777s transferred to Iran."),
    ("POLITICS", "NEW ZEALAND", "Labour wins second recount",
     "A setback for PM Luxon after last month's general election."),
    ("ECONOMY", "WASHINGTON", "US audits H-1B and PERM visa schemes",
     "Fraud hunt opens across the skilled-worker programmes."),
    ("ECONOMY", "JAPAN", "Honda names Shikama, 49, as president",
     "He takes over the carmaker from 1 April 2027."),
    ("ECONOMY", "JAPAN", "EVs pass 5% of new car sales",
     "A first for Japan as electric models gain ground."),
]

TICKER = [
    "Indonesia pitches $194bn projects",
    "Briton freed after 18 years in Dubai",
    "Azores floods injure five",
    "East Java market collapse kills three",
    "45°C in South Australia",
    "Sri Lanka arrests 120 in scam raids",
    "MH370 search resumes",
    "ICC: Duterte ran Davao police",
    "Iran hints at nuclear shift",
    "Trump pardons Billie Holiday",
]

TIMELINE = [
    # (hour, label, row)  row 0 = just above axis, row 1 = one line higher
    (0.5, "00:30  Gaza strike kills Hamas chief Sabih", 0),
    (6.0, "~06:00  Schumer: no 2028 run (NYT)", 1),
    (13.0, "13:00  Abu Dhabi GP lights out", 0),
    (14.75, "~14:45  Verstappen wins finale · drone hits Faisaliah Tower", 1),
    (22.0, "22:00  Eisenkot's midnight deadline (Israel)", 0),
]

# schematic continents as (lon, lat) polygons
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-80, 73), (-75, 62), (-70, 45), (-75, 35), (-80, 26), (-85, 20),
     (-90, 15), (-95, 16), (-100, 20), (-105, 20), (-110, 25), (-115, 30),
     (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 70), (-30, 76), (-20, 70), (-25, 64), (-45, 60)],
    [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, -5), (-40, -10),
     (-35, -15), (-40, -25), (-50, -30), (-60, -35), (-70, -40), (-70, -50),
     (-65, -55), (-70, -50), (-75, -40), (-80, -30), (-80, -20), (-80, -10),
     (-80, 0)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 15), (48, 11), (51, 12), (45, 0), (40, -10), (35, -20), (30, -30),
     (20, -35), (15, -30), (12, -18), (9, -5), (9, 4), (-8, 4), (-13, 8),
     (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
     (15, 70), (10, 62), (5, 58), (0, 51), (-5, 48), (-9, 43)],
    [(30, 62), (40, 68), (60, 70), (80, 73), (100, 76), (120, 73),
     (140, 72), (160, 70), (178, 66), (170, 60), (160, 55), (150, 45),
     (140, 40), (130, 35), (127, 38), (122, 32), (120, 25), (110, 20),
     (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 8), (75, 8),
     (70, 20), (65, 25), (60, 25), (55, 26), (50, 29), (48, 30), (40, 28),
     (35, 30), (30, 36)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (135, -35),
     (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -11), (137, -12), (132, -11), (130, -13), (126, -14),
     (122, -17), (118, -20), (113, -22)],
    [(95, 5), (105, 0), (110, -5), (120, -8), (130, -5), (140, -8)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (142, 42), (145, 44),
     (141, 40), (139, 36), (135, 33), (131, 31)],
]

DOTS = [  # (lon, lat, number or None, red?)
    (34.5, 31.5, "1", True), (46.7, 24.7, "3", True), (54.4, 24.5, "7", True),
    (-16.6, 13.5, None, False), (30.5, 50.5, None, False),
    (73.1, 33.7, None, False),
    (-0.1, 51.5, None, False), (-74.0, 40.7, "2", True),
    (-78.5, -0.2, None, False), (-17.4, 14.7, None, False),
    (151.2, -33.9, None, False), (106.8, -6.2, None, False),
    (139.7, 35.7, None, False), (-66.9, 10.5, None, False),
    (29.5, -3.4, None, False), (47.5, -18.9, None, False),
    (174.8, -41.3, None, False),
]

N_STORIES = len(FEATURED) + len(GRID) + len(TICKER)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 16  # margin

    # ---------------- header ----------------
    d.rectangle([0, 0, W, 82], fill=NAVY)
    d.rectangle([0, 82, W, 86], fill=GOLD)
    d.text((MX, 12), "THE WORLD TODAY", font=F_SERIF(34), fill=(255, 255, 255))
    d.text((MX, 52), "SUNDAY 6 DECEMBER 2026  ·  ONE DAY, THE WHOLE WORLD",
           font=F_BOLD(13), fill=(212, 175, 105))
    right = f"{N_STORIES} STORIES"
    tw = d.textlength(right, font=F_BOLD(20))
    d.text((W - MX - tw, 16), right, font=F_BOLD(20), fill=(255, 255, 255))
    sub = "Every event happened or was first reported on 6 December 2026"
    tw = d.textlength(sub, font=F_REG(12))
    d.text((W - MX - tw, 48), sub, font=F_REG(12), fill=(200, 205, 220))

    # ---------------- featured row ----------------
    y0, fh = 94, 122
    cw = (W - 2 * MX - 2 * 8) // 3
    for i, (cat, place, head, detail) in enumerate(FEATURED):
        x = MX + i * (cw + 8)
        d.rectangle([x, y0, x + cw, y0 + fh], fill=CARD, outline=CARD_EDGE, width=1)
        d.rectangle([x, y0, x + cw, y0 + 4], fill=RED)
        d.text((x + 10, y0 + 11), f"{i + 1}. {place}", font=F_BOLD(11),
               fill=CAT_COLORS[cat])
        lines = fit(d, head, F_BOLD(16), cw - 20, 2)
        y = draw_text_block(d, x + 10, y0 + 30, lines, F_BOLD(16), INK, 19)
        dlines = fit(d, detail, F_REG(11), cw - 20, 3)
        draw_text_block(d, x + 10, y + 2, dlines, F_REG(11), (60, 56, 48), 14)

    # ---------------- story grid ----------------
    gy, gh, gap = 224, 62, 5
    for i, (cat, place, head, detail) in enumerate(GRID):
        row, col = divmod(i, 3)
        x = MX + col * (cw + 8)
        y = gy + row * (gh + gap)
        d.rectangle([x, y, x + cw, y + gh], fill=CARD, outline=CARD_EDGE, width=1)
        d.text((x + 8, y + 5), f"{place}  ·  {cat}", font=F_BOLD(8.5),
               fill=CAT_COLORS[cat])
        lines = fit(d, head, F_BOLD(12), cw - 16, 1)
        draw_text_block(d, x + 8, y + 19, lines, F_BOLD(12), INK, 15)
        dlines = fit(d, detail, F_REG(10), cw - 16, 2)
        draw_text_block(d, x + 8, y + 35, dlines, F_REG(10), (70, 66, 58), 12)

    # ---------------- ticker ----------------
    ty = gy + 8 * (gh + gap) + 4  # 764
    d.rectangle([MX, ty, W - MX, ty + 50], fill=NAVY, outline=NAVY)
    d.text((MX + 10, ty + 6), "ALSO ON 6 DECEMBER", font=F_BOLD(11),
           fill=(212, 175, 105))
    tick = "  •  ".join(TICKER)
    lines = wrap(d, tick, F_REG(10.5), W - 2 * MX - 20)
    draw_text_block(d, MX + 10, ty + 22, lines[:2], F_REG(10.5),
                   (235, 235, 235), 13)

    # ---------------- map + numbers ----------------
    my = ty + 56  # 820
    mh = 104
    map_x, map_w = MX, 648
    d.rectangle([map_x, my, map_x + map_w, my + mh], fill=SEA,
                outline=CARD_EDGE, width=1)
    d.text((map_x + 8, my + 4), "WHERE IT HAPPENED — SCHEMATIC MAP",
           font=F_BOLD(10), fill=NAVY)

    def to_xy(lon, lat):
        x = map_x + 6 + (lon + 170) / 360.0 * (map_w - 12)
        y = my + 18 + (82 - lat) / 140.0 * (mh - 24)
        return x, y

    for poly in CONTINENTS:
        d.polygon([to_xy(lon, lat) for lon, lat in poly], fill=LAND,
                  outline=(150, 160, 135))
    num_off = {"1": (-14, -13), "3": (7, 5), "7": (8, -13), "2": (8, -6)}
    for lon, lat, num, red in DOTS:
        x, y = to_xy(lon, lat)
        r = 5 if red else 4.5
        col = RED if red else NAVY_LT
        d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(255, 255, 255))
        if num:
            ox, oy = num_off.get(num, (8, -6))
            d.text((x + ox, y + oy), num, font=F_BOLD(10), fill=RED,
                   stroke_width=2, stroke_fill=(255, 255, 255))

    # numbers panel
    nx = map_x + map_w + 8
    nw = W - MX - nx
    d.rectangle([nx, my, nx + nw, my + mh], fill=CARD, outline=CARD_EDGE, width=1)
    d.text((nx + 10, my + 6), "THE DAY IN NUMBERS", font=F_BOLD(11), fill=RED)
    stats = [
        (str(N_STORIES), "stories, 6 continents"),
        ("12", "killed in Russian strikes on Ukraine"),
        ("~200", "dead in the Senegal boat tragedy"),
        ("1.5m", "accounts cut in Australia's under-16 ban"),
        ("$194bn", "of projects pitched in Indonesia"),
    ]
    yy = my + 22
    for big, rest in stats:
        d.text((nx + 10, yy), big, font=F_BOLD(12), fill=NAVY)
        bw = d.textlength(big, font=F_BOLD(12))
        d.text((nx + 14 + bw, yy), rest, font=F_REG(10.5), fill=(60, 56, 48))
        yy += 16

    # ---------------- timeline ----------------
    ty2 = my + mh + 6  # 930
    tlab = "THE DAY IN UTC"
    tw = d.textlength(tlab, font=F_BOLD(11))
    d.text((W - MX - tw, ty2), tlab, font=F_BOLD(11), fill=RED)
    ax_y = ty2 + 36  # 966
    d.line([(MX, ax_y), (W - MX, ax_y)], fill=NAVY, width=2)
    for h in range(0, 25, 4):
        x = MX + h / 24.0 * (W - 2 * MX)
        d.line([(x, ax_y - 4), (x, ax_y + 4)], fill=NAVY, width=1)
        lab = f"{h:02d}:00"
        lw = d.textlength(lab, font=F_REG(9))
        d.text((x - lw / 2, ax_y + 8), lab, font=F_REG(9), fill=MUTED)
    for hour, lab, row in TIMELINE:
        x = MX + hour / 24.0 * (W - 2 * MX)
        d.ellipse([x - 4, ax_y - 4, x + 4, ax_y + 4], fill=RED,
                  outline=(255, 255, 255))
        lw = d.textlength(lab, font=F_BOLD(9.5))
        lx = min(max(x - lw / 2, MX), W - MX - lw)
        ly = ax_y - 18 if row == 0 else ax_y - 34
        d.text((lx, ly), lab, font=F_BOLD(9.5), fill=INK)

    # ---------------- footer ----------------
    d.rectangle([0, H - 26, W, H], fill=NAVY)
    foot = ("All events happened or were first reported on Sunday 6 December 2026  ·  "
            "Reported by AP, Reuters, BBC, NYT, Al Jazeera and others")
    fw = d.textlength(foot, font=F_REG(10.5))
    d.text(((W - fw) / 2, H - 19), foot, font=F_REG(10.5), fill=(210, 214, 224))
    return img


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render().save(out, optimize=True)
    print("wrote", out)
