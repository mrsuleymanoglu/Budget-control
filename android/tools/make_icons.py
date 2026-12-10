#!/usr/bin/env python3
"""Generate the Budget Control launcher icons (green rounded square / circle
with a white euro sign) for every density. Runs in CI before the build so no
binary images need to be committed to the repo.

Usage: python3 android/tools/make_icons.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

GREEN = (11, 122, 92, 255)  # app accent #0b7a5c
SIZES = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}

ROOT = os.path.join(os.path.dirname(__file__), "..", "app", "src", "main", "res")
FONT_PATHS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
]


def find_font():
    for p in FONT_PATHS:
        if os.path.exists(p):
            return p
    raise SystemExit("DejaVuSans-Bold.ttf not found")


def main():
    font_path = find_font()
    for density, px in SIZES.items():
        # The mipmap folders are not stored in the repo (they only hold
        # generated files), so create them before saving into them.
        os.makedirs(os.path.join(ROOT, f"mipmap-{density}"), exist_ok=True)
        # Square launcher icon: green rounded square, white euro sign.
        img = Image.new("RGBA", (px, px), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        draw.rounded_rectangle(
            [0, 0, px - 1, px - 1], radius=int(px * 0.22), fill=GREEN
        )
        font = ImageFont.truetype(font_path, int(px * 0.62))
        bbox = draw.textbbox((0, 0), "\u20ac", font=font)
        w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
        x = (px - w) / 2 - bbox[0]
        y = (px - h) / 2 - bbox[1] - px * 0.02
        draw.text((x, y), "\u20ac", font=font, fill=(255, 255, 255, 255))
        img.save(os.path.join(ROOT, f"mipmap-{density}", "ic_launcher.png"))

        # Round launcher icon: green circle, white euro sign.
        img2 = Image.new("RGBA", (px, px), (0, 0, 0, 0))
        draw2 = ImageDraw.Draw(img2)
        draw2.ellipse([0, 0, px - 1, px - 1], fill=GREEN)
        draw2.text((x, y), "\u20ac", font=font, fill=(255, 255, 255, 255))
        img2.save(os.path.join(ROOT, f"mipmap-{density}", "ic_launcher_round.png"))

    print("Launcher icons generated.")


if __name__ == "__main__":
    main()
