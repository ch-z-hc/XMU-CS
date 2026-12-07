#!/usr/bin/env python3
"""Export the app's SVG artwork. Install CairoSVG to regenerate the PNGs."""

from pathlib import Path
from xml.etree import ElementTree

import cairosvg


ASSETS = Path(__file__).resolve().parents[1] / "assets"


def main():
    artwork = ElementTree.parse(ASSETS / "icon-source.svg").getroot()
    for name, size, view_box, background in (
        ("favicon.png", 64, "0 0 96 96", None),
        ("apple-touch-icon.png", 180, "-14 -14 124 124", "#ffffff"),
        ("icon-192.png", 192, "-8 -8 112 112", None),
        ("icon-512.png", 512, "-8 -8 112 112", None),
        # Keep the mark inside the Android adaptive icon safe zone on a white tile.
        ("icon-512-maskable.png", 512, "-20 -20 136 136", "#ffffff"),
    ):
        artwork.set("viewBox", view_box)
        cairosvg.svg2png(
            bytestring=ElementTree.tostring(artwork),
            write_to=str(ASSETS / name),
            output_width=size,
            output_height=size,
            background_color=background,
        )


if __name__ == "__main__":
    main()
