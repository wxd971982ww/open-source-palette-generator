# Open Source Color Palette Generator

A tiny, dependency-free Python tool that turns one base color into a
ready-to-use palette — built for **MLH Global Hack Week: Open Source Week**.

Give it a hex color, get back the base color plus a tint, a shade, a
complementary color and an analogous color.

## Quick start

```bash
python palette.py "#3B82F6"
```

```text
          base: #3B82F6
          tint: #B5D0FC
         shade: #0845AA
 complementary: #F6AF3B
     analogous: #513BF6
```

JSON output (handy for piping into other tools):

```bash
python palette.py 3B82F6 --json
```

## Why

Designers and front-end developers often need a few harmonious colors
fast, without opening a heavy design tool. This script does it in one
command, with nothing to install.

## How it works

Colors are converted from RGB to HLS with Python's built-in `colorsys`
module. Tints/shades shift lightness, complementary/analogous colors
rotate the hue, then everything is converted back to hex.

## Tests

```bash
python -m unittest
```

## Contributing

Issues and pull requests are welcome. Please keep the tool
dependency-free and add a test for any new palette rule.

## License

MIT — see [LICENSE](LICENSE).
