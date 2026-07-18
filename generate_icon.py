#!/usr/bin/env python3
"""128x128 Forge Dark icon — anvil/flame mark on #0d1117."""
from pathlib import Path
from PIL import Image, ImageDraw

SIZE = 128
BG = "#0d1117"
CORAL = "#ff7b72"
BLUE = "#58a6ff"
STEEL = "#8b949e"


def main() -> None:
    im = Image.new("RGBA", (SIZE, SIZE), BG)
    d = ImageDraw.Draw(im)
    # Anvil base
    d.rounded_rectangle([28, 78, 100, 98], radius=4, fill=STEEL)
    d.polygon([(40, 78), (88, 78), (78, 52), (50, 52)], fill="#6e7681")
    # Coral spark / flame
    d.ellipse([54, 28, 74, 52], fill=CORAL)
    d.polygon([(64, 18), (70, 36), (58, 36)], fill=BLUE)
    out = Path(__file__).parent / "icon.png"
    im.save(out, "PNG")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
