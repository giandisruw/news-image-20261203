#!/usr/bin/env python3
"""Draw the front page of THE WORLD for Thursday, 3 December 2026.

A self-contained newspaper front page drawn with Pillow. Every shape and
every word is fixed in this file: no clock, no randomness, no network, so
two runs produce byte-identical PNG files.

Layout (1024 x 1024, paper background):
  masthead with the paper name and the date
  lead story: Kim Jong Un's state visit to Beijing, with a drawn scene
  six more stories in two columns
  a ticker band along the bottom with the day's lighter news

Run:  python3 build_image.py
Out:  entry.png next to this file.
"""

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1024, 1024
MARGIN = 30
CONTENT = WIDTH - 2 * MARGIN  # 964

PAPER = (247, 243, 232)
INK = (18, 18, 18)
RULE = (18, 18, 18)
GREY = (96, 96, 92)
RED = (178, 34, 34)
DARK_RED = (139, 0, 0)
NAVY = (16, 32, 64)
SKY = (186, 205, 222)
BUILDING = (214, 203, 178)
BUILDING_DARK = (178, 164, 132)
TRAIN_GREEN = (26, 94, 58)
TRAIN_LIGHT = (52, 128, 84)
CARPET = (178, 20, 20)
GOLD = (201, 162, 39)
PLATFORM = (150, 150, 146)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_width, leading):
    """Draw wrapped text; returns the y just below the last line."""
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def rule(draw, x0, y, x1, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


def draw_china_flag(draw, x, y, w, h):
    """Small red flag with five yellow stars (one big, four small)."""
    draw.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
    cx, cy = x + w * 0.28, y + h * 0.30
    r = h * 0.16
    draw.regular_polygon((cx, cy, r), 5, fill=(255, 222, 0))
    for sx, sy in ((0.62, 0.18), (0.78, 0.32), (0.78, 0.55), (0.62, 0.68)):
        px, py = x + w * sx, y + h * sy
        draw.regular_polygon((px, py, r * 0.45), 5, fill=(255, 222, 0))


def draw_nk_flag(draw, x, y, w, h):
    """North Korean flag: blue-white-red-white-blue bands, white disc, star."""
    band = h / 6
    draw.rectangle([x, y, x + w, y + band], fill=(0, 44, 122))
    draw.rectangle([x, y + band, x + w, y + 2 * band], fill=(255, 255, 255))
    draw.rectangle([x, y + 2 * band, x + w, y + 4 * band], fill=(237, 28, 36))
    draw.rectangle([x, y + 4 * band, x + w, y + 5 * band], fill=(255, 255, 255))
    draw.rectangle([x, y + 5 * band, x + w, y + 6 * band], fill=(0, 44, 122))
    cx, cy = x + w * 0.30, y + h / 2
    r = h * 0.30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    draw.regular_polygon((cx, cy, r * 0.72), 5, fill=(237, 28, 36))


def draw_lead_scene(draw, x, y, w, h):
    """The lead picture: the Great Hall in Beijing, the green armoured
    train in front of it, two flags, and the red carpet.

    Vertical plan inside the scene (h = 280):
      flags y+10..y+36, hall y+44..y+100, train y+80..y+150,
      rails y+166..y+178, platform y+150..bottom, carpet to the bottom.
    """
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    draw.rectangle([x + 2, y + 2, x + w - 2, y + h - 2], fill=SKY)
    # Great Hall: roof slab, pediment, columns.
    hall_y = y + 44
    hall_h = 56
    draw.rectangle([x + 2, hall_y, x + w - 2, hall_y + hall_h],
                   fill=BUILDING)
    draw.polygon([(x + w * 0.36, hall_y),
                  (x + w * 0.64, hall_y),
                  (x + w * 0.50, hall_y - 12)],
                 fill=BUILDING_DARK)
    draw.rectangle([x + 2, hall_y - 4, x + w - 2, hall_y], fill=BUILDING_DARK)
    for i in range(9):
        cx = x + w * (0.08 + i * 0.105)
        draw.rectangle([cx, hall_y + 6, cx + 14, hall_y + hall_h - 4],
                       fill=(245, 238, 220))
    # Flag poles rising from the hall roof, flags above it.
    pole_l = x + w * 0.30
    pole_r = x + w * 0.68
    draw.line([(pole_l, y + 10), (pole_l, hall_y)], fill=INK, width=3)
    draw.line([(pole_r, y + 10), (pole_r, hall_y)], fill=INK, width=3)
    draw_china_flag(draw, pole_l + 2, y + 10, 40, 26)
    draw_nk_flag(draw, pole_r + 2, y + 10, 40, 26)
    # Platform.
    plat_y = y + 150
    draw.rectangle([x + 2, plat_y, x + w - 2, y + h - 2], fill=PLATFORM)
    draw.rectangle([x + 2, plat_y, x + w - 2, plat_y + 5], fill=(120, 120, 116))
    # The green armoured train, shorter than the hall is tall, so the
    # hall stays visible above the train roof.
    train_y = y + 80
    train_h = 70
    draw.rectangle([x + 40, train_y, x + w - 40, train_y + train_h],
                   fill=TRAIN_GREEN)
    draw.rectangle([x + 40, train_y, x + w - 40, train_y + 12],
                   fill=TRAIN_LIGHT)
    draw.rectangle([x + 40, train_y + 12, x + 130, train_y + train_h],
                   fill=(20, 74, 46))
    for i in range(7):
        wx = x + 150 + i * 108
        draw.rectangle([wx, train_y + 22, wx + 72, train_y + 52],
                       fill=(255, 232, 160))
        draw.line([(wx + 36, train_y + 22), (wx + 36, train_y + 52)],
                  fill=TRAIN_GREEN, width=3)
    for wx in (x + 90, x + 260, x + 560, x + 760, x + w - 90):
        draw.ellipse([wx - 12, train_y + train_h - 2, wx + 12,
                      train_y + train_h + 22], fill=(30, 30, 30))
    rail_y = train_y + train_h + 16
    draw.line([(x + 2, rail_y), (x + w - 2, rail_y)], fill=(60, 60, 60),
              width=4)
    draw.line([(x + 2, rail_y + 12), (x + w - 2, rail_y + 12)],
              fill=(60, 60, 60), width=4)
    for tx in range(x + 20, x + w - 20, 46):
        draw.line([(tx, rail_y), (tx, rail_y + 12)], fill=(90, 90, 90),
                  width=5)
    # Red carpet rolling out from the train door to the bottom edge.
    door_x = x + w * 0.52
    carpet_top = train_y + train_h
    draw.polygon([(door_x - 44, carpet_top),
                  (door_x + 44, carpet_top),
                  (door_x + 88, y + h - 2),
                  (door_x - 88, y + h - 2)], fill=CARPET)
    draw.line([(door_x - 44, carpet_top), (door_x - 88, y + h - 2)],
              fill=GOLD, width=3)
    draw.line([(door_x + 44, carpet_top), (door_x + 88, y + h - 2)],
              fill=GOLD, width=3)
    # Two small figures walking the carpet.
    for fx, suit in ((door_x - 24, NAVY), (door_x + 20, (40, 40, 40))):
        draw.ellipse([fx - 8, y + h - 58, fx + 8, y + h - 42],
                     fill=(232, 190, 150))
        draw.rectangle([fx - 10, y + h - 42, fx + 10, y + h - 4],
                       fill=suit)


def draw_story(draw, x, y, w, kicker, headline, deck, accent):
    """One story cell: coloured kicker, bold headline, short deck."""
    draw.rectangle([x, y, x + w, y + 4], fill=accent)
    y += 9
    y = text_block(draw, x, y, kicker, font(SANS_BOLD, 14), accent, w, 18)
    y = text_block(draw, x, y + 2, headline, font(SERIF_BOLD, 19), INK, w, 23)
    y = text_block(draw, x, y + 2, deck, font(SANS, 15), (58, 58, 58), w, 19)
    return y


def build():
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -----------------------------------------------------
    y = 20
    y = centred(d, WIDTH // 2, y, "THE WORLD", font(SERIF_BOLD, 76), INK)
    rule(d, MARGIN, y + 10, WIDTH - MARGIN, 4)
    y += 18
    y = centred(d, WIDTH // 2, y, "Thursday, 3 December 2026",
                font(SERIF, 22), INK)
    y += 6
    rule(d, MARGIN, y, WIDTH - MARGIN, 2)

    # ---- Lead headline ------------------------------------------------
    y += 10
    y = centred(d, WIDTH // 2, y, "KIM IN BEIJING",
                font(SERIF_BOLD, 40), DARK_RED)
    y = centred(d, WIDTH // 2, y + 2,
                "Kim Jong Un's red-carpet state visit",
                font(SERIF, 24), INK)
    y += 8

    # ---- Lead picture -------------------------------------------------
    scene_h = 280
    draw_lead_scene(d, MARGIN, y, CONTENT, scene_h)
    y += scene_h + 8
    y = centred(d, WIDTH // 2, y,
                "The green armoured train arrives in Beijing as China "
                "honours Kim Jong Un at the Great Hall.",
                font(SANS, 16), GREY)
    y += 8
    rule(d, MARGIN, y, WIDTH - MARGIN, 2)
    y += 10

    # ---- Other stories, two columns -----------------------------------
    col_w = (CONTENT - 36) // 2
    left_x = MARGIN
    right_x = MARGIN + col_w + 36

    stories_left = [
        ("UKRAINE  •  KYIV", "Russian strikes hit Kyiv; German embassy damaged",
         "Missiles and drones strike the capital overnight; Berlin says its "
         "embassy building was hit.", RED),
        ("UNITED STATES", "Warren Buffett dead at 96",
         "The Berkshire Hathaway investor, the world's most watched "
         "stock-picker, dies aged 96.", NAVY),
        ("LEBANON", "UN finds war crimes in Lebanon",
         "United Nations investigators report war crimes in the Lebanon "
         "conflict.", DARK_RED),
    ]
    stories_right = [
        ("INDIA", "Rajya Sabha votes on redrawing India's map",
         "India's upper house votes on a plan to redraw the country's "
         "internal map.", NAVY),
        ("MYANMAR", "Mandalay school-bus crash kills 24",
         "A school bus crashes in Mandalay; 24 people are dead.", DARK_RED),
        ("MAURITANIA", "Boat capsizes off Mauritania; 224 dead",
         "A migrant boat capsizes off the Mauritanian coast with 224 "
         "people dead.", RED),
    ]

    ly = y
    for kicker, head, deck, accent in stories_left:
        ly = draw_story(d, left_x, ly, col_w, kicker, head, deck, accent)
        ly += 10
    ry = y
    for kicker, head, deck, accent in stories_right:
        ry = draw_story(d, right_x, ry, col_w, kicker, head, deck, accent)
        ry += 10

    # ---- Ticker --------------------------------------------------------
    ticker_y = HEIGHT - 96
    d.rectangle([0, ticker_y, WIDTH, HEIGHT], fill=NAVY)
    d.rectangle([0, ticker_y, WIDTH, ticker_y + 3], fill=GOLD)
    centred(d, WIDTH // 2, ticker_y + 14, "THE DAY IN BRIEF",
            font(SANS_BOLD, 15), GOLD)
    ticker = ("Oxford Word of the Year: \u201cslopaganda\u201d   •   "
              "Pantone Colour of 2027: \u201cAqua Splash\u201d")
    centred(d, WIDTH // 2, ticker_y + 38, ticker, font(SANS, 17),
            (235, 235, 235))
    ticker2 = ("November 2\u00b0C above pre-industrial levels   •   "
               "Trump asks for a $1.5tn military budget")
    centred(d, WIDTH // 2, ticker_y + 64, ticker2, font(SANS, 17),
            (235, 235, 235))

    return img


if __name__ == "__main__":
    image = build()
    image.save("entry.png", format="PNG")
    print("wrote entry.png", image.size)
