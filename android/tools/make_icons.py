#!/usr/bin/env python3
"""Generate the Budget launcher icons from the approved BUDG€T logo
(piggy bank + script wordmark, green frame) for every density.

The logo itself is embedded as base64 in logo_b64.txt next to this script,
so no binary images need to be committed to the repo. Runs in CI before
the build; the mipmap folders are created here because git does not store
them (they only hold generated files).

Usage: python3 android/tools/make_icons.py
"""
import base64
import io
import os
from PIL import Image, ImageDraw

SIZES = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "app", "src", "main", "res")


def load_logo():
    path = os.path.join(HERE, "logo_b64.txt")
    if not os.path.exists(path):
        raise SystemExit(f"Logo file not found: {path}")
    with open(path) as f:
        raw = base64.b64decode(f.read().strip())
    logo = Image.open(io.BytesIO(raw)).convert("RGBA")
    return logo


def main():
    logo = load_logo()
    for density, px in SIZES.items():
        # The mipmap folders are not stored in the repo (they only hold
        # generated files), so create them before saving into them.
        os.makedirs(os.path.join(ROOT, f"mipmap-{density}"), exist_ok=True)

        # Square launcher icon: the full logo, scaled to the density.
        icon = logo.resize((px, px), Image.LANCZOS)
        icon.save(os.path.join(ROOT, f"mipmap-{density}", "ic_launcher.png"))

        # Round launcher icon: the logo cropped to a circle.
        mask = Image.new("L", (px, px), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, px - 1, px - 1], fill=255)
        round_icon = Image.new("RGBA", (px, px), (0, 0, 0, 0))
        round_icon.paste(icon, (0, 0), mask)
        round_icon.save(
            os.path.join(ROOT, f"mipmap-{density}", "ic_launcher_round.png")
        )

    print("Launcher icons generated from the BUDG€T logo.")


if __name__ == "__main__":
    main()
