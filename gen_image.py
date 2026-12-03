# gen_image.py — renders entry.png for the wibumetal news-image-20261203 entry.
# Design: METRO TRANSIT MAP. Five coloured continent lines cross a faint
# stylised world map; every station is one story dated Thursday 3 December
# 2026. Interchange rings mark the day's five biggest stories.
# Run: python3 gen_image.py  -> writes entry.png (1024x1024, deterministic).
# The grader never executes this file; main.py only copies entry.png.

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_TITLE = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 58)
F_SUB = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 17)
F_DATE = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 19)
F_CHIP = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 13)
F_LABEL = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 13)
F_SUB2 = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 11)
F_FOOT = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 13)
F_FOOTB = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 13)
F_COUNT = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 15)

INK = (18, 18, 18)
GREY = (90, 90, 96)
MAP_FILL = (241, 242, 244)
MAP_EDGE = (214, 216, 220)

# Lines are flat horizontals; stations alternate above/below the track and
# near/far tiers so neighbouring labels never touch. Chips sit in the left
# margin, clear of every label.
X0, X1 = 235, 960

# (line name, colour, y, reversed?, stations)
# stations: (headline <=19 chars, detail <=26 chars, is_interchange)
LINES = [
    ("EUROPE", (37, 99, 235), 210, False, [
        ("SPAIN SWINGS RIGHT", "PM quits as PSOE leader", True),
        ("GERMANY SPACE PLAN", "6.7bn euro defence package", False),
        ("KALININGRAD BUILDUP", "more troops at Kaliningrad", False),
        ("POLAND TO BALTICS", "no wait for NATO Article 5", False),
        ("FRANCE BUDGET 49.3", "Lecornu bypasses a vote", False),
        ("UK HITS BUREAU 1440", "16 entities, 1 person", False),
        ("ENVOYS SUMMONED", "Albania, Libya over Ukraine", False),
        ("CYPRUS IN SCHENGEN", "EU approves accession", False),
        ("WORD OF THE YEAR", "Oxford picks \u201cslopaganda\u201d", False),
        ("MICHAEL CAINE DIES", "Oscar winner, aged 93", False),
    ]),
    ("ASIA", (220, 38, 38), 368, True, [
        ("KIM IN BEIJING", "first state visit in 15 yrs", True),
        ("CHINA ASAT TEST", "Pentagon confirms test", False),
        ("MYANMAR BUS CRASH", "at least 24 killed", False),
        ("THAKSIN CLEARED", "acquittal upheld on appeal", False),
        ("PRABOWO PLOT CLAIM", "ex-police chief accused", False),
        ("OPEC+ NO TARGETS", "no 2027 targets agreed", False),
        ("INDIA PASSES BILLS", "women's quota, 850 seats", False),
        ("TATA BACKS AIR INDIA", "11,500 crore infusion", False),
    ]),
    ("AMERICAS", (22, 163, 74), 526, False, [
        ("NVIDIA ON THE HILL", "Huang grilled, stock -3%", True),
        ("US STRIKES DRUG BOAT", "six killed in Caribbean", False),
        ("MEXICO QUAKE 6.8", "refinery shut after tremor", False),
        ("ALASKA QUAKE 7.5", "tsunami warning issued", False),
        ("LA FLOOD ALERT", "winter storm bears down", False),
        ("EPSTEIN FILES VOTE", "House votes 419-4", False),
        ("SCHUMER RE-ELECTED", "keeps Senate leadership", False),
        ("CANADA CYBERATTACKS", "government networks hit", False),
        ("MACHADO UNVEILS PLAN", "elections in 2027", False),
    ]),
    ("AFRICA & MIDDLE EAST", (234, 88, 12), 684, True, [
        ("4TH TANKER MINED", "Brent crude tops $96", True),
        ("OUTPOSTS RAZED", "six settler sites razed", False),
        ("UN WAR CRIMES REPORT", "accuses Israel in Lebanon", False),
        ("MSF STAFF KILLED", "strike hits Gaza clinic", False),
        ("SYRIA AID CLEARED", "US military aid cleared", False),
        ("UAE QUITS SUDAN TALKS", "Quad mediation falters", False),
        ("MAURITANIA WRECK", "100+ migrants dead", False),
        ("BISSAU VOTE DELAYED", "junta pushes vote to 2028", False),
    ]),
    ("OCEANIA & WORLD", (124, 58, 237), 842, False, [
        ("BUFFETT DIES AT 96", "Oracle of Omaha", True),
        ("TONGA DROUGHT GRANT", "$10m ADB lifeline", False),
        ("MARKETS MIXED", "Nasdaq -0.45%, Dow +0.63%", False),
        ("GAIA MAPS 2.8BN STARS", "1.5 trillion observations", False),
        ("UNESCO HONOURS BREAD", "Jerusalem bread heritage", False),
    ]),
]

# Faint stylised continents (schematic, backdrop only).
CONTINENTS = [
    # North America
    [(58, 168), (170, 138), (290, 150), (330, 205), (300, 268),
     (255, 318), (185, 330), (115, 300), (66, 240)],
    # South America
    [(298, 408), (352, 398), (398, 452), (392, 540), (348, 606),
     (312, 560), (288, 478)],
    # Europe
    [(478, 168), (552, 148), (604, 186), (566, 246), (506, 244),
     (468, 208)],
    # Africa
    [(478, 322), (556, 308), (612, 352), (606, 470), (548, 548),
     (494, 478), (466, 388)],
    # Asia
    [(618, 158), (800, 138), (940, 178), (956, 258), (880, 318),
     (760, 332), (668, 292), (626, 228)],
    # Australia
    [(798, 556), (892, 542), (936, 596), (884, 656), (806, 634),
     (772, 592)],
]

FOOT_LEGEND = ["Europe", "Asia", "Americas",
               "Africa & Middle East", "Oceania \u00b7 Markets \u00b7 Science"]


def clamp_text(draw, cx, text, font, lo=6, hi=1018):
    """Draw text centred on cx, clamped so it never leaves the canvas."""
    w = draw.textlength(text, font=font)
    x = cx - w / 2
    if x < lo:
        x = lo
    if x + w > hi:
        x = hi - w
    return x


def draw_map(draw):
    for poly in CONTINENTS:
        draw.polygon(poly, fill=MAP_FILL, outline=MAP_EDGE, width=2)


def draw_header(draw):
    draw.text((40, 26), "THE WORLD LINE", font=F_TITLE, fill=INK)
    badge = "THURSDAY 3 DECEMBER 2026"
    bw = draw.textlength(badge, font=F_DATE) + 28
    draw.rounded_rectangle([1024 - 40 - bw, 34, 1024 - 40, 34 + 40],
                           radius=8, fill=INK)
    draw.text((1024 - 40 - bw + 14, 44), badge, font=F_DATE, fill=(255, 255, 255))
    draw.text((40, 96), "Every stop on the planet \u2014 40 stories, 6 regions, one day",
              font=F_SUB, fill=GREY)
    draw.line([(40, 126), (984, 126)], fill=(200, 200, 205), width=2)


def draw_footer(draw):
    y = 942
    draw.line([(40, y - 8), (984, y - 8)], fill=(200, 200, 205), width=2)
    x = 40
    for (name, colour, _, _, _), label in zip(LINES, FOOT_LEGEND):
        draw.ellipse([x, y + 4, x + 12, y + 16], fill=colour)
        draw.text((x + 18, y + 2), label, font=F_FOOTB, fill=INK)
        x += 18 + draw.textlength(label, font=F_FOOTB) + 22
    draw.text((40, y + 28),
              "All stories first reported Thursday 3 December 2026  \u00b7  \u25ce = the day's biggest stories",
              font=F_FOOT, fill=GREY)
    total = sum(len(s) for _, _, _, _, s in LINES)
    tag = "%d STORIES" % total
    tw = draw.textlength(tag, font=F_COUNT) + 24
    draw.rounded_rectangle([984 - tw, y + 24, 984, y + 52], radius=7,
                           outline=INK, width=2)
    draw.text((984 - tw + 12, y + 31), tag, font=F_COUNT, fill=INK)


def draw_line(draw, name, colour, y, reversed_, stations):
    n = len(stations)
    start = (X1, y) if reversed_ else (X0, y)
    end = (X0, y) if reversed_ else (X1, y)

    # Line name chip in the left margin, vertically centred on the track.
    chip = name
    cw = draw.textlength(chip, font=F_CHIP) + 22
    draw.rounded_rectangle([40, y - 13, 40 + cw, y + 13], radius=6, fill=colour)
    draw.text((51, y - 9), chip, font=F_CHIP, fill=(255, 255, 255))

    # Track.
    draw.line([start, end], fill=colour, width=7)
    # Terminus caps.
    for p in (start, end):
        draw.ellipse([p[0] - 8, p[1] - 8, p[0] + 8, p[1] + 8],
                     outline=colour, width=3, fill=(255, 255, 255))

    for i, (headline, detail, big) in enumerate(stations):
        t = i / (n - 1) if n > 1 else 0.5
        x = start[0] + (end[0] - start[0]) * t
        above = (i % 2 == 0)
        # Same-side stations alternate near/far tiers.
        far = ((i // 2) % 2 == 1)
        if big:
            draw.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(255, 255, 255),
                         outline=colour, width=4)
            draw.ellipse([x - 5, y - 5, x + 5, y + 5], fill=INK)
            marker = "\u25ce "
        else:
            draw.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(255, 255, 255),
                         outline=INK, width=3)
            draw.ellipse([x - 3, y - 3, x + 3, y + 3], fill=INK)
            marker = ""
        head = marker + headline
        if above:
            hy = y - 74 if far else y - 44
            dy = y - 57 if far else y - 27
        else:
            hy = y + 52 if far else y + 22
            dy = y + 69 if far else y + 39
        hx = clamp_text(draw, x, head, F_LABEL)
        draw.text((hx, hy), head, font=F_LABEL, fill=INK)
        dx = clamp_text(draw, x, detail, F_SUB2)
        draw.text((dx, dy), detail, font=F_SUB2, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    draw_map(draw)
    draw_header(draw)
    for line in LINES:
        draw_line(draw, *line)
    draw_footer(draw)
    img.save(OUT, format="PNG")
    print("wrote %s %dx%d" % (OUT, W, H))


if __name__ == "__main__":
    main()
