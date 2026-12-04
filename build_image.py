#!/usr/bin/env python3
"""Build entry.png: a 1024x1024 newspaper front page summing up 3 Dec 2026 world news.
Stories verified from news search on 2026-12-04 (see README.md)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

# Masthead
d.rectangle([0, 0, W, 118], fill=(12, 12, 12))
d.text((32, 18), "THE WORLD IN ONE PICTURE", font=font(SERIF, 44), fill="white")
d.text((32, 76), "THURSDAY  3  DECEMBER  2026", font=font(BOLD, 26), fill=(255, 210, 63))
d.text((W - 32, 76), "6 STORIES", font=font(BOLD, 26), fill="white", anchor="ra")

# Lead story: Iran / Strait of Hormuz
d.rectangle([0, 118, W, 380], fill=(245, 240, 230))
d.rectangle([0, 118, W, 126], fill=(178, 34, 34))
d.text((32, 140), "1  •  STRAIT OF HORMUZ", font=font(BOLD, 26), fill=(178, 34, 34))
d.text((32, 172), "Tanker explodes on a sea mine", font=font(BOLD, 52), fill="black")
for i, line in enumerate(wrap(d, "An oil tanker explodes and catches fire after hitting a mine while leaving the Strait of Hormuz, Iran's Revolutionary Guard says.", font(REG, 30), W - 64)):
    d.text((32, 240 + i * 38), line, font=font(REG, 30), fill=(40, 40, 40))

stories = [
    ("2  •  UKRAINE", "Kyiv mall strike kills four", "A Russian strike hits a Kyiv shopping centre, killing at least four; the German embassy is damaged.", (0, 90, 160)),
    ("3  •  NEPAL", "4,000 flood missing declared dead", "Nepal declares nearly 4,000 people missing since August's floods legally dead.", (178, 34, 34)),
    ("4  •  SAUDI ARABIA", "Houthi missile debris hits Riyadh", "Debris from an intercepted Houthi missile hits an office tower in Riyadh, injuring four people.", (120, 70, 0)),
    ("5  •  ISRAEL", "Eisenkot bid back on track", "PM-elect Gadi Eisenkot's bid to unseat Netanyahu is back on track as allies break ranks.", (0, 90, 160)),
]
# 2x2 grid
gx, gy, gw, gh = 0, 380, W // 2, 252
for idx, (label, head, body, color) in enumerate(stories):
    x = gx + (idx % 2) * gw
    y = gy + (idx // 2) * gh
    d.rectangle([x, y, x + gw - 2, y + 5], fill=color)
    d.text((x + 24, y + 18), label, font=font(BOLD, 23), fill=color)
    for i, line in enumerate(wrap(d, head, font(BOLD, 34), gw - 48)):
        d.text((x + 24, y + 52 + i * 42), line, font=font(BOLD, 34), fill="black")
    n_head = len(wrap(d, head, font(BOLD, 34), gw - 48))
    for j, line in enumerate(wrap(d, body, font(REG, 25), gw - 48)):
        d.text((x + 24, y + 52 + n_head * 42 + 6 + j * 32), line, font=font(REG, 25), fill=(50, 50, 50))
    if idx % 2 == 0:
        d.line([x + gw - 1, y, x + gw - 1, y + gh], fill=(220, 220, 220), width=2)
    d.line([x, y + gh - 1, x + gw, y + gh - 1], fill=(220, 220, 220), width=2)

# Bottom strip: Denmark / France
d.rectangle([0, 884, W, H], fill=(12, 12, 12))
d.text((32, 900), "6  •  DENMARK & FRANCE", font=font(BOLD, 24), fill=(255, 210, 63))
d.text((32, 930), "Nuclear deterrence pact signed", font=font(BOLD, 36), fill="white")
d.text((32, 978), "Denmark and France sign a declaration to cooperate on nuclear deterrence.", font=font(REG, 26), fill=(210, 210, 210))

img.save("/home/hatch/workspace/goals/make-fun-weekly-bounty-program/files/news-image-20261203/entry.png", "PNG", optimize=True)
print("saved")
