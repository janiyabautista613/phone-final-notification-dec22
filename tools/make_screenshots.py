# SPDX-License-Identifier: MIT
"""Render the README screenshots from the actual entry line.

Draws a phone lock-screen mock (screenshots/preview.png) and a gate
validation card (screenshots/validation.png) with Pillow. The text in
both images is imported from main.py, so a screenshot can never drift
from the submitted line.
"""

import os
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PIL import Image, ImageDraw, ImageFont

from main import LINE, MAX_CHARS, validate

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "screenshots")

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/truetype/noto"]


def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
             "NotoSans-Bold.ttf" if bold else "NotoSans-Regular.ttf"]
    for directory in FONT_DIRS:
        for name in names:
            path = os.path.join(directory, name)
            if os.path.exists(path):
                return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def gradient(width, height, top, bottom):
    image = Image.new("RGB", (width, height), top)
    draw = ImageDraw.Draw(image)
    for y in range(height):
        ratio = y / max(height - 1, 1)
        color = tuple(int(top[i] + (bottom[i] - top[i]) * ratio) for i in range(3))
        draw.line([(0, y), (width, y)], fill=color)
    return image


def phone_screenshot():
    width, height = 760, 1180
    image = gradient(width, height, (27, 16, 58), (6, 34, 43))
    draw = ImageDraw.Draw(image, "RGBA")
    # phone body + screen
    draw.rounded_rectangle([90, 40, 670, 1140], 70, fill=(18, 18, 28),
                           outline=(90, 90, 115), width=3)
    draw.rounded_rectangle([112, 62, 648, 1118], 56, fill=(24, 18, 62))
    screen = gradient(536, 1056, (36, 18, 67), (6, 34, 43))
    mask = Image.new("L", (536, 1056), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, 536, 1056], 56, fill=255)
    image.paste(screen, (112, 62), mask)
    draw = ImageDraw.Draw(image, "RGBA")
    # status bar + dying battery
    draw.text((150, 92), "11:47", font=font(30, True), fill=(244, 242, 255))
    draw.text((520, 92), "3%", font=font(30, True), fill=(255, 93, 93))
    draw.rounded_rectangle([568, 96, 622, 122], 6, outline=(255, 255, 255, 190), width=3)
    draw.rectangle([572, 100, 578, 118], fill=(255, 69, 69))
    draw.rectangle([625, 103, 630, 115], fill=(255, 255, 255, 190))
    # clock
    draw.text((380, 210), "11:47", font=font(118), fill=(244, 242, 255), anchor="ma")
    draw.text((380, 350), "Tuesday, December 22", font=font(30),
              fill=(200, 196, 230), anchor="ma")
    # final notification card
    draw.rounded_rectangle([146, 440, 614, 880], 36, fill=(255, 255, 255, 38),
                           outline=(255, 255, 255, 60), width=2)
    draw.text((178, 472), "FINAL NOTIFICATION", font=font(23, True), fill=(255, 179, 179))
    draw.text((582, 472), "now", font=font(23), fill=(200, 196, 230), anchor="ra")
    y = 530
    for chunk in textwrap.wrap(LINE, width=22):
        draw.text((178, y), chunk, font=font(34, True), fill=(255, 255, 255))
        y += 50
    draw.text((380, 950), f"One sentence  ·  {len(LINE)} / {MAX_CHARS} characters",
              font=font(27), fill=(142, 240, 200), anchor="ma")
    draw.text((380, 995), "Gate: UTF-8 text, 1-140 characters", font=font(25),
              fill=(200, 196, 230), anchor="ma")
    draw.rounded_rectangle([313, 1078, 447, 1086], 4, fill=(255, 255, 255, 220))
    return image


def validation_screenshot():
    validate(LINE)
    width, height = 1100, 560
    image = gradient(width, height, (14, 14, 24), (20, 26, 48))
    draw = ImageDraw.Draw(image, "RGBA")
    draw.text((60, 48), "GATE CHECK", font=font(28, True), fill=(142, 240, 200))
    draw.text((60, 96), "Your Phone at 3%: A One-Line Comedy Contest",
              font=font(34, True), fill=(244, 242, 255))
    y = 170
    for chunk in textwrap.wrap('"' + LINE + '"', width=58):
        draw.text((60, y), chunk, font=font(32), fill=(255, 255, 255))
        y += 46
    rows = [
        ("Characters", f"{len(LINE)} / {MAX_CHARS}", True),
        ("Sentences", "1", True),
        ("Encoding", "UTF-8, single line", True),
        ("Output", "/output/entry.txt", True),
    ]
    y += 26
    for label, value, ok in rows:
        draw.text((60, y), "PASS" if ok else "FAIL", font=font(26, True),
                  fill=(142, 240, 200) if ok else (255, 93, 93))
        draw.text((170, y), label, font=font(26), fill=(200, 196, 230))
        draw.text((470, y), value, font=font(26, True), fill=(255, 255, 255))
        y += 44
    return image


def main():
    os.makedirs(OUT, exist_ok=True)
    phone_screenshot().save(os.path.join(OUT, "preview.png"))
    validation_screenshot().save(os.path.join(OUT, "validation.png"))
    print("wrote screenshots/preview.png and screenshots/validation.png")


if __name__ == "__main__":
    main()
