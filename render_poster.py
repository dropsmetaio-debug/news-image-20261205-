#!/usr/bin/env python3
"""Render the entry poster: the world news of Saturday, 5 December 2026
on a single front-page-style image.

This is the design tool used to produce entry.png. It is NOT the entry
program (that is main.py, which runs in the make.fun sandbox with the
standard library only). This script needs Pillow and is run once, at
build time, on the developer machine.

Stories (all reported on 5 December 2026):
  1. A U.S. F-16 fighter jet went down near the Strait of Hormuz; the
     pilot ejected and was rescued by a U.S. drone boat (Reuters, Sky
     News, CBS, Fox News).
  2. Riots across Indonesia's Papua region killed at least 62 people
     and displaced thousands (multiple wire reports).
  3. Former U.S. national security adviser John Bolton was sentenced
     to six months in federal prison for retaining classified
     information (AP).
  4. U.S.-brokered trilateral talks on Ukraine wrapped up in Abu
     Dhabi; U.S. envoys headed to Moscow and Dublin while Russian
     missiles struck homes in Kyiv.
  5. An explosion at Russia's Sarov nuclear weapons research centre
     killed five employees.
  Ticker: a fire in a Chinese traffic tunnel killed 26; President
  Trump asked Congress for a $1.5 trillion defence budget.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 244, 233)
INK = (20, 22, 26)
NAVY = (22, 50, 79)
NAVY_LIGHT = (215, 227, 240)
RED = (179, 32, 44)
RED_LIGHT = (255, 150, 138)
GREY = (74, 78, 84)
STEEL = (148, 178, 205)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, y, text, fnt, fill):
    box = draw.textbbox((0, 0), text, font=fnt)
    w = box[2] - box[0]
    draw.text(((W - w) / 2 - box[0], y), text, font=fnt, fill=fill)
    return box[3] - box[1]


def wrapped(draw, xy, text, fnt, fill, max_w, leading):
    """Draw word-wrapped text; return the y just past the last line."""
    x, y = xy
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def draw_jet(draw, ox, oy, scale, fill):
    """A simple side-profile fighter-jet silhouette."""
    pts = [
        (300, 46), (238, 31), (168, 27), (138, 8), (118, 12), (128, 27),
        (74, 31), (26, 39), (38, 46), (26, 53), (74, 61), (126, 65),
        (112, 82), (132, 84), (160, 65), (238, 61),
    ]
    draw.polygon([(ox + x * scale, oy + y * scale) for x, y in pts], fill=fill)
    wing = [(178, 56), (128, 92), (158, 92), (206, 58)]
    draw.polygon([(ox + x * scale, oy + y * scale) for x, y in wing], fill=fill)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 44                      # page margin
    cw = W - 2 * m              # content width

    # --- masthead ---------------------------------------------------
    masthead = " ".join("THE WORLD IN ONE PAGE")
    centered(d, 26, masthead, font(SANS_B, 27), INK)
    d.rectangle([m, 74, W - m, 80], fill=RED)
    d.rectangle([m, 86, W - m, 88], fill=INK)

    # --- date --------------------------------------------------------
    centered(d, 100, "SATURDAY, 5 DECEMBER 2026", font(SERIF_B, 51), NAVY)
    centered(d, 168, "The day's biggest stories, on a single page",
             font(SANS, 24), GREY)
    d.rectangle([m, 206, W - m, 208], fill=INK)

    # --- lead story --------------------------------------------------
    top, bot = 222, 532
    d.rectangle([m, top, W - m, bot], fill=NAVY)
    pad = 28
    x = m + pad
    d.text((x, top + 20), "LEAD STORY — THE STRAIT OF HORMUZ",
           font=font(SANS_B, 25), fill=RED_LIGHT)
    d.text((x, top + 58), "U.S. F-16 JET DOWN", font=font(SERIF_B, 63), fill=(255, 255, 255))
    d.text((x, top + 134), "NEAR HORMUZ", font=font(SERIF_B, 63), fill=(255, 255, 255))
    wrapped(d, (x, top + 224),
            "The pilot ejected safely and was rescued by a U.S. drone "
            "boat. Cause unknown.",
            font(SANS, 26), NAVY_LIGHT, 540, 36)
    draw_jet(d, 626, top + 216, 1.0, STEEL)
    for i, wy in enumerate((top + 282, top + 296)):
        d.arc([648 + i * 26, wy, 972 - i * 10, wy + 22], 180, 360, fill=STEEL, width=4)

    # --- four-story grid ---------------------------------------------
    stories = [
        ("INDONESIA — PAPUA",
         "Papua riots kill at least 62",
         "Two days of unrest left at least 62 dead and thousands "
         "displaced."),
        ("UNITED STATES",
         "Bolton sentenced to 6 months",
         "Ex-national security adviser jailed over classified "
         "documents; fined $2.25M."),
        ("UKRAINE WAR",
         "Talks move to Moscow & Dublin",
         "Abu Dhabi talks wrapped up; Russian missiles struck homes "
         "in Kyiv."),
        ("RUSSIA",
         "Blast at nuclear centre kills 5",
         "An explosion at Russia's Sarov nuclear research centre "
         "killed five staff."),
    ]
    col_w = (cw - 24) // 2
    rows_y = (550, 724)
    for i, (label, head, body) in enumerate(stories):
        cx = m + (i % 2) * (col_w + 24)
        cy = rows_y[i // 2]
        d.rectangle([cx, cy, cx + col_w, cy + 3], fill=INK)
        d.text((cx, cy + 10), label, font=font(SANS_B, 21), fill=RED)
        y = wrapped(d, (cx, cy + 40), head, font(SERIF_B, 31), INK, col_w, 36)
        wrapped(d, (cx, y + 5), body, font(SANS, 20), GREY, col_w, 25)

    # --- ticker -------------------------------------------------------
    d.rectangle([m, 898, W - m, 968], fill=INK)
    centered(d, 908, "ALSO TODAY", font(SANS_B, 21), RED_LIGHT)
    centered(d, 936,
             "Tunnel fire in China kills 26  •  Trump seeks $1.5 trillion defence budget",
             font(SANS_B, 23), (255, 255, 255))

    # --- footer -------------------------------------------------------
    centered(d, 980,
             "Compiled from Reuters, AP, BBC, Sky News and Al Jazeera reports",
             font(SANS, 19), GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
