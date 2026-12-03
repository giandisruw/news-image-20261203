"""Render the news-image-20261203 front page (1024x1024 PNG).

Run locally with:  python3 build_image.py
Writes entry.png next to this file. Pillow is used at build time only;
the shipped entrypoint (main.py) is stdlib-only and just copies the
rendered file. No network, no clock, no randomness at render time, so
re-runs are byte-identical.
"""

import math

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
EDGE = 34          # page margin
FRAME = 12         # outer frame inset

PAPER = (250, 246, 238)
INK = (22, 25, 32)
NAVY = (16, 32, 58)
NAVY_SOFT = (30, 60, 98)
RED = (178, 30, 42)
GOLD = (198, 152, 58)
GREY = (92, 94, 98)
FAINT = (188, 182, 168)
WHITE = (255, 255, 255)
SKY = (196, 212, 226)
SKY_LOW = (228, 232, 236)
HALL = (232, 222, 200)
COLUMN = (118, 100, 78)
TRAIN = (28, 84, 52)
TRAIN_DARK = (18, 58, 36)
PLATFORM = (148, 148, 150)
STEEL = (70, 72, 78)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap_text(draw, text, fnt, width):
    """Greedy word wrap; every returned line fits inside `width`."""
    out, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        elif current:
            out.append(current)
            current = word
        else:
            out.append(word)
            current = ""
    if current:
        out.append(current)
    return out


def block(draw, x, y, text, fnt, width, fill=INK, gap=None):
    """Draw wrapped text; return the y just below the last line."""
    gap = gap if gap is not None else int(fnt.size * 1.3)
    for line in wrap_text(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += gap
    return y


def centred(draw, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text(((PAGE_W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def star(d, cx, cy, r, fill):
    """Five-pointed star centred on (cx, cy)."""
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def china_flag(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
    star(d, x + w * 0.22, y + h * 0.28, h * 0.22, (255, 222, 0))
    for sx, sy in [(0.55, 0.15), (0.72, 0.28), (0.72, 0.52), (0.55, 0.62)]:
        star(d, x + w * sx, y + h * sy, h * 0.10, (255, 222, 0))


def nk_flag(d, x, y, w, h):
    # Blue - white - red - white - blue bands, white disc, red star.
    d.rectangle([x, y, x + w, y + h * 0.16], fill=(24, 68, 160))
    d.rectangle([x, y + h * 0.16, x + w, y + h * 0.24], fill=WHITE)
    d.rectangle([x, y + h * 0.24, x + w, y + h * 0.76], fill=(226, 34, 44))
    d.rectangle([x, y + h * 0.76, x + w, y + h * 0.84], fill=WHITE)
    d.rectangle([x, y + h * 0.84, x + w, y + h], fill=(24, 68, 160))
    d.ellipse([x + w * 0.18, y + h * 0.26, x + w * 0.42, y + h * 0.74],
              fill=WHITE)
    star(d, x + w * 0.30, y + h * 0.50, h * 0.20, (226, 34, 44))


def lead_art():
    """Lead illustration, drawn on its own panel.

    Kim Jong Un's green armoured train pulls into Beijing station,
    in front of the Great Hall of the People, with the flags of
    China and North Korea flying and a red carpet rolled out.
    Everything is clipped to the panel, so nothing spills out.
    """
    pw, ph = 500, 352
    panel = Image.new("RGB", (pw, ph), SKY)
    d = ImageDraw.Draw(panel)

    # Morning sky, pale toward the horizon.
    d.rectangle([0, 0, pw, 70], fill=(186, 206, 224))
    d.rectangle([0, 70, pw, 140], fill=SKY)
    d.rectangle([0, 140, pw, 200], fill=SKY_LOW)
    # Pale sun, high right.
    d.ellipse([420, 18, 462, 60], fill=(255, 240, 190))
    d.ellipse([430, 28, 452, 50], fill=(255, 248, 214))

    # Great Hall of the People: cream facade, red roof band,
    # central pediment, a row of columns.
    d.rectangle([20, 96, 480, 204], fill=HALL)
    d.rectangle([20, 96, 480, 106], fill=RED)
    d.polygon([(205, 96), (250, 66), (295, 96)], fill=(196, 150, 60))
    d.ellipse([240, 76, 260, 96], fill=RED)
    for cx in range(48, 462, 42):
        d.rectangle([cx, 112, cx + 14, 200], fill=COLUMN)
        d.rectangle([cx - 2, 108, cx + 16, 114], fill=(96, 80, 60))
        d.rectangle([cx - 2, 196, cx + 16, 202], fill=(96, 80, 60))
    d.rectangle([20, 200, 480, 206], fill=(150, 136, 112))

    # Flags of China (left) and North Korea (right) on tall poles.
    d.line([52, 44, 52, 96], fill=INK, width=3)
    china_flag(d, 54, 48, 44, 30)
    d.line([448, 44, 448, 96], fill=INK, width=3)
    nk_flag(d, 402, 48, 44, 30)

    # Station platform.
    d.rectangle([0, 206, pw, 252], fill=PLATFORM)
    d.rectangle([0, 206, pw, 210], fill=(120, 120, 122))
    d.rectangle([0, 248, pw, 252], fill=(110, 110, 112))

    # Small red pennants along the platform edge.
    for px in (70, 150, 350, 430):
        d.line([px, 206, px, 228], fill=INK, width=2)
        d.polygon([(px, 206), (px + 18, 212), (px, 218)], fill=RED)

    # The armoured train: two green carriages and the locomotive
    # with its sloped nose, gold stripe, lit windows, wheels.
    # Carriages.
    for x0 in (36, 178):
        d.rectangle([x0, 158, x0 + 138, 246], fill=TRAIN)
        d.rectangle([x0, 158, x0 + 138, 166], fill=TRAIN_DARK)
        d.rectangle([x0, 200, x0 + 138, 208], fill=GOLD)
        for wx in range(x0 + 12, x0 + 128, 30):
            d.rectangle([wx, 172, wx + 20, 194], fill=(176, 208, 224))
            d.rectangle([wx, 172, wx + 20, 194], outline=(20, 40, 60),
                        width=1)
        d.rectangle([x0, 214, x0 + 138, 240], fill=(24, 72, 46))
    # Locomotive nose, sloping down to the right.
    d.polygon([(316, 158), (440, 158), (468, 196), (468, 246),
               (316, 246)], fill=TRAIN)
    d.polygon([(316, 158), (440, 158), (452, 176), (316, 176)],
              fill=TRAIN_DARK)
    d.rectangle([316, 200, 468, 208], fill=GOLD)
    d.rectangle([330, 172, 356, 194], fill=(176, 208, 224))
    d.rectangle([330, 172, 356, 194], outline=(20, 40, 60), width=1)
    d.rectangle([368, 172, 394, 194], fill=(176, 208, 224))
    d.rectangle([368, 172, 394, 194], outline=(20, 40, 60), width=1)
    d.rectangle([410, 176, 452, 196], fill=(120, 150, 170))
    d.ellipse([448, 214, 466, 232], fill=(255, 240, 160))
    d.ellipse([452, 218, 462, 228], fill=(255, 250, 210))
    # Wheels and rails.
    for wx in (70, 130, 210, 270, 350, 420):
        d.ellipse([wx - 12, 244, wx + 12, 268], fill=(30, 30, 34))
        d.ellipse([wx - 5, 251, wx + 5, 261], fill=(90, 92, 96))
    d.rectangle([0, 268, pw, 272], fill=STEEL)
    d.rectangle([0, 282, pw, 286], fill=STEEL)
    for sx in range(10, pw, 34):
        d.rectangle([sx, 268, sx + 16, 286], fill=(96, 88, 80))

    # Steam puffing from the locomotive.
    for cx, cy, cr in [(452, 148, 12), (436, 132, 16), (456, 116, 14)]:
        d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr],
                  fill=(240, 240, 238))

    # Red carpet rolled out at the foot of the panel.
    d.rectangle([150, 296, 350, 352], fill=(150, 22, 34))
    d.rectangle([150, 296, 350, 302], fill=GOLD)
    d.rectangle([150, 296, 156, 352], fill=GOLD)
    d.rectangle([344, 296, 350, 352], fill=GOLD)
    d.rectangle([0, 296, pw, 300], fill=(120, 120, 122))

    d.rectangle([0, 0, pw - 1, ph - 1], outline=INK, width=3)
    return panel


def card(draw, x, y, w, h, tag, colour, headline, body):
    """One secondary-story card; all text wrapped inside the card."""
    draw.rectangle([x, y, x + w, y + h], outline=FAINT, width=1)
    draw.line([x, y, x + w, y], fill=colour, width=4)
    tx, ty = x + 14, y + 12
    draw.text((tx, ty), tag, font=load(SANS_BOLD, 14), fill=colour)
    ty += 22
    head = load(SERIF_BOLD, 17)
    for line in wrap_text(draw, headline, head, w - 28)[:2]:
        draw.text((tx, ty), line, font=head, fill=INK)
        ty += 21
    ty += 3
    body_f = load(SANS, 13)
    for line in wrap_text(draw, body, body_f, w - 28)[:3]:
        draw.text((tx, ty), line, font=body_f, fill=(54, 58, 66))
        ty += 16


def main():
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(page)

    d.rectangle([FRAME, FRAME, PAGE_W - FRAME - 1, PAGE_H - FRAME - 1],
                outline=INK, width=2)

    # ---- Masthead --------------------------------------------------
    centred(d, 24, "THE WORLD", load(SERIF_BOLD, 66))
    centred(d, 102, "THURSDAY, 3 DECEMBER 2026", load(SANS_BOLD, 20))
    centred(d, 130, "THE DAY'S WORLD NEWS  —  IN ONE PICTURE",
            load(SANS, 14), fill=GREY)
    d.line([EDGE, 154, PAGE_W - EDGE, 154], fill=INK, width=2)
    d.line([EDGE, 158, PAGE_W - EDGE, 158], fill=INK, width=1)

    # ---- Lead story ------------------------------------------------
    lead_y = 172
    page.paste(lead_art(), (EDGE, lead_y))
    caption = ("Kim's green armoured train pulls into Beijing, where "
               "Xi Jinping greeted him at the Great Hall of the People.")
    block(d, EDGE, lead_y + 352 + 8, caption, load(SANS, 12),
          500, fill=GREY, gap=16)

    rx = 562
    rw = PAGE_W - EDGE - rx
    y = lead_y + 2
    d.text((rx, y), "BEIJING, CHINA", font=load(SANS_BOLD, 15),
           fill=RED)
    y += 28
    head = load(SERIF_BOLD, 40)
    for line in ["KIM'S RED", "CARPET IN", "BEIJING"]:
        d.text((rx, y), line, font=head, fill=INK)
        y += 48
    y += 6
    y = block(d, rx, y, "First North Korean state visit to China since "
              "1982, as Xi pledges 'unwavering support'",
              load(SERIF_BOLD, 19), rw, fill=NAVY, gap=24)
    y += 6
    y = block(d, rx, y, "Kim Jong Un rolled into Beijing aboard his "
              "armoured train for the first state visit to China by a "
              "North Korean leader since 1982. Xi Jinping greeted him "
              "with full honours at the Great Hall of the People — "
              "weeks after Kim snubbed Donald Trump's offer of talks.",
              load(SANS, 15), rw, gap=20)
    y += 8
    d.line([rx, y, PAGE_W - EDGE, y], fill=FAINT, width=1)
    y += 8
    block(d, rx, y, "Kim was due to head home on Thursday, after "
          "talks, a banquet and tea at Zhongnanhai. Sources: CNN, "
          "WSJ, The Times, Xinhua.", load(SANS, 13), rw, fill=GREY,
          gap=17)

    # ---- The rest of the day ---------------------------------------
    sec_y = 596
    d.line([EDGE, sec_y, 384, sec_y], fill=INK, width=1)
    d.line([640, sec_y, PAGE_W - EDGE, sec_y], fill=INK, width=1)
    centred(d, sec_y - 11, "THE REST OF THE DAY", load(SANS_BOLD, 16))

    stories = [
        ("KYIV", RED,
         "Russian strikes hit Kyiv; German embassy damaged",
         "At least 25 were killed across Ukraine as drones "
         "struck the capital; Moscow again told Western "
         "diplomats to leave."),
        ("OMAHA", NAVY_SOFT,
         "World mourns Buffett, the Oracle, dead at 96",
         "Tributes led by Obama and Clinton for the investor who "
         "built Berkshire Hathaway from $20m into a $1.2tn giant."),
        ("LEBANON", RED,
         "UN: Israel may have committed war crimes in Lebanon",
         "Investigators found \u201creasonable grounds\u201d over the "
         "war since March; Hezbollah\u2019s attacks were cited too."),
        ("NEW DELHI", NAVY_SOFT,
         "Rajya Sabha votes today on redrawing India\u2019s map",
         "After the Lok Sabha passed delimitation 363\u2013166, seats "
         "rise to 850 and a third are reserved for women."),
        ("MANDALAY", (150, 110, 20),
         "School bus plunges into ravine; 24 dead",
         "The bus was returning from a Buddhist ceremony near "
         "Mandalay; 10 students and three teachers were killed."),
        ("MAURITANIA", NAVY_SOFT,
         "224 migrants die as boat capsizes off Mauritania",
         "The Senegal boat bound for Spain ran aground off "
         "Nouadhibou; 171 of the 395 aboard survived."),
    ]
    cw, ch, gap = 304, 128, 22
    for i, (tag, colour, headline, body) in enumerate(stories):
        cx = EDGE + (i % 3) * (cw + gap)
        cy = 620 + (i // 3) * (ch + 10)
        card(d, cx, cy, cw, ch, tag, colour, headline, body)

    # ---- Ticker -----------------------------------------------------
    ty = 900
    d.rectangle([EDGE, ty, PAGE_W - EDGE, ty + 64], fill=NAVY)
    d.text((EDGE + 18, ty + 8), "ALSO TODAY",
           font=load(SANS_BOLD, 14), fill=GOLD)
    tick = load(SANS, 14)
    d.text((EDGE + 18, ty + 28),
           "Oxford names \u2018slopaganda\u2019 Word of the Year  "
           "\u2022  Pantone picks \u2018Aqua Splash\u2019 for 2027",
           font=tick, fill=WHITE)
    d.text((EDGE + 18, ty + 46),
           "November first month 2\u00b0C above pre-industrial levels  "
           "\u2022  Trump seeks $1.5tn military budget",
           font=tick, fill=(202, 212, 226))

    # ---- Credit line -------------------------------------------------
    centred(d, 976, "Sources: CNN, WSJ, The Times, BBC, AP, Reuters "
            "and the 3 December wires.", load(SANS, 12), fill=GREY)

    page.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", page.size)


if __name__ == "__main__":
    main()
