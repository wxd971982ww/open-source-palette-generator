#!/usr/bin/env python3
"""Open Source Color Palette Generator.

Given a base color in hex format (e.g. #3B82F6), generate a small,
ready-to-use color palette: the base color, a lighter tint, a darker
shade, a complementary color and an analogous color.

No third-party dependencies. Python 3.9+.

Usage:
    python palette.py "#3B82F6"
    python palette.py 3B82F6 --json
"""

from __future__ import annotations

import argparse
import colorsys
import json
import sys


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    if len(value) != 6:
        raise ValueError(f"expected a 6-digit hex color, got {value!r}")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def rgb_to_hex(r: float, g: float, b: float) -> str:
    clamp = lambda c: max(0, min(255, round(c * 255)))  # noqa: E731
    return "#{:02X}{:02X}{:02X}".format(clamp(r), clamp(g), clamp(b))


def shift_lightness(h: float, l: float, s: float, delta: float) -> str:
    return rgb_to_hex(*colorsys.hls_to_rgb(h, max(0.0, min(1.0, l + delta)), s))


def rotate_hue(h: float, l: float, s: float, degrees: float) -> str:
    return rgb_to_hex(*colorsys.hls_to_rgb((h + degrees / 360.0) % 1.0, l, s))


def generate_palette(base_hex: str) -> dict[str, str]:
    r, g, b = hex_to_rgb(base_hex)
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    return {
        "base": rgb_to_hex(r / 255, g / 255, b / 255),
        "tint": shift_lightness(h, l, s, +0.25),
        "shade": shift_lightness(h, l, s, -0.25),
        "complementary": rotate_hue(h, l, s, 180),
        "analogous": rotate_hue(h, l, s, 30),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("color", help="base color, e.g. #3B82F6")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = parser.parse_args(argv)

    try:
        palette = generate_palette(args.color)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(palette, indent=2))
    else:
        for name, value in palette.items():
            print(f"{name:>14}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
