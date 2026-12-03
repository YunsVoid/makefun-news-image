#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news summary image (1024x1024 PNG).

One deterministic render: same bytes every run. Run with:
    python3 draw.py            # writes entry.png beside this file
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 40
CONTENT_W = W - 2 * MARGIN

PAPER = (250, 246, 238)      # warm newsprint cream
INK = (27, 42, 74)           # deep navy
RED = (185, 28, 28)          # headline red
GREY = (90, 90, 88)
RULE = (27, 42, 74)
TAG_COLORS = {
    "USA": (27, 42, 74),
    "ASIA": (13, 116, 110),
    "MIDDLE EAST": (180, 120, 10),
    "EUROPE": (37, 99, 235),
    "AMERICAS": (34, 139, 60),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_TITLE = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 58)
F_DATE = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 38)
F_SUB = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 23)
F_HEAD = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 29)
F_BODY = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 22)
F_TAG = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 17)
F_FOOT = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 18)

STORIES = [
    ("USA", "Senate passes Epstein-files bill; now with Trump",
     "Senators vote to let states and victims sue for the release of Epstein records."),
    ("ASIA", "Xi and Kim agree to tighten China\u2013North Korea ties",
     "Kim\u2019s first state visit to China in 15 years ends with a pledge of closer cooperation."),
    ("MIDDLE EAST", "Trump authorizes US military aid to Syria",
     "Washington backs Damascus with new military assistance."),
    ("ASIA", "India votes to expand parliament to 850 seats",
     "Lok Sabha passes delimitation bill and a 33% women\u2019s quota."),
    ("EUROPE", "EU navy boards ship in shadow-fleet crackdown",
     "European naval force stops a vessel in the Indian Ocean over Russian oil sanctions."),
    ("AMERICAS", "Haiti opens new public hospital",
     "A rare win over gang violence as a major hospital opens its doors."),
]


def wrap(draw, text, font, max_width):
    """Greedy word wrap returning lines that fit max_width pixels."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def center(draw, y, text, font, fill):
    x = (W - draw.textlength(text, font=font)) / 2
    draw.text((x, y), text, font=font, fill=fill)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    center(d, 34, "THE WORLD IN ONE DAY", F_TITLE, INK)
    center(d, 108, "THURSDAY, 3 DECEMBER 2026", F_DATE, RED)
    # double rule under masthead
    d.line([(MARGIN, 168), (W - MARGIN, 168)], fill=RULE, width=3)
    d.line([(MARGIN, 174), (W - MARGIN, 174)], fill=RULE, width=1)

    center(d, 188, "Six stories that defined the day \u2014 from Washington to Beijing,",
           F_SUB, GREY)
    center(d, 216, "Delhi to Port-au-Prince", F_SUB, GREY)

    # Story rows
    y = 258
    row_h = 116
    for i, (tag, head, body) in enumerate(STORIES):
        # region tag chip
        chip_w = d.textlength(tag, font=F_TAG) + 20
        d.rounded_rectangle([MARGIN, y, MARGIN + chip_w, y + 28], radius=6,
                            fill=TAG_COLORS[tag])
        d.text((MARGIN + 10, y + 5), tag, font=F_TAG, fill=(255, 255, 255))
        # headline
        d.text((MARGIN, y + 34), head, font=F_HEAD, fill=INK)
        # summary, wrapped to two lines
        lines = wrap(d, body, F_BODY, CONTENT_W)
        by = y + 70
        for line in lines[:2]:
            d.text((MARGIN, by), line, font=F_BODY, fill=(60, 60, 58))
            by += 27
        # divider between rows
        if i < len(STORIES) - 1:
            d.line([(MARGIN, y + row_h - 12), (W - MARGIN, y + row_h - 12)],
                   fill=(200, 192, 178), width=1)
        y += row_h

    # Footer
    d.line([(MARGIN, 968), (W - MARGIN, 968)], fill=RULE, width=1)
    center(d, 978, "Sources: Associated Press \u00b7 Agence France-Presse \u00b7 Reuters",
           F_FOOT, GREY)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
