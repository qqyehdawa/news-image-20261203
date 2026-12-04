#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page as a 1024x1024 PNG.

Every story is real news from 3 December 2026, verified against its source.
The picture is drawn entirely with Pillow: no network access, no photos,
no external assets beyond the DejaVu fonts shipped with the system.
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SERIF_BOLD = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"

INK = (18, 18, 18)
PAPER = (250, 247, 238)
GREY = (90, 90, 90)
RULE = (40, 40, 40)
RED = (150, 30, 25)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Wrap text so every line fits within max_width pixels."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, text, fnt, box, fill=INK, leading=1.25):
    """Draw wrapped text inside box (x, y, w, h); shrink font until it fits."""
    x, y, w, h = box
    size = fnt.size
    while size > 10:
        f = font(fnt.path, size)
        lines = wrap(draw, text, f, w)
        total = int(len(lines) * size * leading)
        if total <= h:
            break
        size -= 1
    f = font(fnt.path, size)
    lines = wrap(draw, text, f, w)
    cy = y
    for line in lines:
        draw.text((x, cy), line, font=f, fill=fill)
        cy += int(size * leading)
    return cy


def draw_story(draw, box, kicker, headline, body, source,
               head_size=30, body_size=19, dark=False):
    """One story block: kicker, headline, body, source line."""
    x, y, w, h = box
    fg = PAPER if dark else INK
    sub = GREY if not dark else (200, 200, 200)
    draw.text((x, y), kicker, font=font(SANS_BOLD, 15), fill=RED if not dark else (255, 180, 160))
    hy = y + 24
    # Headline: shrink until it fits in at most two lines.
    size = head_size
    while size > 16:
        f = font(SERIF_BOLD, size)
        if len(wrap(draw, headline, f, w)) <= 2:
            break
        size -= 2
    f = font(SERIF_BOLD, size)
    lines = wrap(draw, headline, f, w)
    cy = hy
    for line in lines:
        draw.text((x, cy), line, font=f, fill=fg)
        cy += int(size * 1.15)
    body_top = cy + 8
    end = draw_wrapped(draw, body, font(SERIF, body_size),
                       (x, body_top, w, y + h - body_top - 24), fill=fg)
    draw.text((x, y + h - 20), "Source: " + source,
              font=font(SANS, 13), fill=sub)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    margin = 36
    inner = W - 2 * margin

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 118], fill=INK)
    d.text((W // 2, 18), "THE WORLD IN ONE PICTURE",
           font=font(SERIF_BOLD, 52), fill=PAPER, anchor="ma")
    d.line([margin, 84, W - margin, 84], fill=PAPER, width=1)
    d.text((margin, 92), "THURSDAY 3 DECEMBER 2026",
           font=font(SANS_BOLD, 16), fill=PAPER)
    d.text((W - margin, 92), "6 STORIES", font=font(SANS_BOLD, 16),
           fill=PAPER, anchor="ra")

    # ---- Lead story -----------------------------------------------------
    lead_y = 140
    lead_h = 268
    d.rectangle([margin, lead_y, W - margin, lead_y + lead_h],
                outline=RULE, width=2)
    # Small drawn scene: sea, mine, explosion burst on the right.
    scene_x0, scene_y0 = W - margin - 250, lead_y + 14
    scene_x1, scene_y1 = W - margin - 14, lead_y + lead_h - 14
    d.rectangle([scene_x0, scene_y0, scene_x1, scene_y1], fill=(214, 228, 235))
    # waves
    for wy in range(scene_y0 + 150, scene_y1 - 8, 18):
        d.arc([scene_x0 + 8, wy, scene_x0 + 78, wy + 22], 200, 340, fill=(70, 110, 140), width=3)
        d.arc([scene_x0 + 90, wy, scene_x0 + 160, wy + 22], 200, 340, fill=(70, 110, 140), width=3)
        d.arc([scene_x0 + 172, wy, scene_x0 + 228, wy + 22], 200, 340, fill=(70, 110, 140), width=3)
    # mine: spiked circle
    cx, cy = scene_x0 + 118, scene_y0 + 88
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        d.line([cx + 26 * math.cos(a), cy + 26 * math.sin(a),
                cx + 44 * math.cos(a), cy + 44 * math.sin(a)],
               fill=INK, width=4)
    d.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], fill=INK)
    # explosion burst above the mine
    bx, by = cx, scene_y0 + 26
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        d.line([bx + 8 * math.cos(a), by + 8 * math.sin(a),
                bx + 24 * math.cos(a), by + 24 * math.sin(a)],
               fill=RED, width=5)
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(230, 120, 40))

    draw_story(
        d,
        (margin + 16, lead_y + 16, W - 2 * margin - 280, lead_h - 32),
        "STRAIT OF HORMUZ",
        "Tanker explodes on a sea mine",
        "An oil tanker explodes and catches fire after hitting a mine "
        "while leaving the Strait of Hormuz, Iran's Revolutionary Guard says.",
        "Reuters via Just Security",
        head_size=40, body_size=20,
    )
    d.line([margin, lead_y + lead_h + 14, W - margin, lead_y + lead_h + 14],
           fill=RULE, width=2)

    # ---- Two-by-two grid ------------------------------------------------
    grid_y = lead_y + lead_h + 30
    grid_h = 380
    cell_w = (inner - 24) // 2
    cell_h = (grid_h - 16) // 2
    stories = [
        ("UKRAINE",
         "Kyiv mall strike kills four",
         "A Russian strike hits a Kyiv shopping centre, killing at least "
         "four; the German embassy is damaged.",
         "Kyiv mayor / Reuters"),
        ("NEPAL",
         "4,000 flood missing declared dead",
         "Nepal declares nearly 4,000 people missing since August's floods "
         "legally dead.",
         "AP"),
        ("SAUDI ARABIA",
         "Houthi missile debris hits Riyadh",
         "Debris from an intercepted Houthi missile hits an office tower "
         "in Riyadh, injuring four people.",
         "Al Jazeera"),
        ("ISRAEL",
         "Eisenkot bid back on track",
         "PM-elect Gadi Eisenkot's bid to unseat Netanyahu is back on "
         "track as allies break ranks.",
         "Just Security"),
    ]
    for i, (kicker, head, body, src) in enumerate(stories):
        cx0 = margin + (i % 2) * (cell_w + 24)
        cy0 = grid_y + (i // 2) * (cell_h + 16)
        if i % 2 == 1:
            d.line([cx0 - 12, cy0, cx0 - 12, cy0 + cell_h], fill=RULE, width=1)
        if i >= 2:
            d.line([margin, cy0 - 8, W - margin, cy0 - 8], fill=RULE, width=1)
        draw_story(d, (cx0, cy0, cell_w, cell_h), kicker, head, body, src)

    # ---- Bottom strip: sixth story --------------------------------------
    strip_y = grid_y + grid_h + 18
    strip_h = H - strip_y - 24
    d.rectangle([0, strip_y, W, strip_y + strip_h], fill=INK)
    draw_story(
        d,
        (margin, strip_y + 18, inner, strip_h - 36),
        "DENMARK & FRANCE",
        "Nuclear deterrence pact signed",
        "Denmark and France sign a declaration to cooperate on nuclear "
        "deterrence.",
        "Just Security",
        head_size=34, body_size=20, dark=True,
    )

    img.save(OUT, "PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
