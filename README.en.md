# PySticky

*[Deutsch](README.md) | English*

**Design patterns for cross-stitch and diamond painting**: draw by hand or
convert a picture, preview what it will look like when stitched, and export it
as instructions with a thread list.

[![CI](https://github.com/HasoSchno70/Pysticky/actions/workflows/ci.yml/badge.svg)](https://github.com/HasoSchno70/Pysticky/actions/workflows/ci.yml)
[![Latest release](https://img.shields.io/github/v/release/HasoSchno70/Pysticky?label=release&color=2e9e6b)](https://github.com/HasoSchno70/Pysticky/releases/latest)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776ab)
![PySide6 6.6+](https://img.shields.io/badge/PySide6-6.6%2B-41cd52)
![MIT license](https://img.shields.io/badge/license-MIT-blue)

![PySticky with the pattern "Balloon ride"](docs/screenshots/en/editor.png)

Written in Python with PySide6. The same program also exists in
[Drachenhauch](https://github.com/HasoSchno70/Drachenhauch), a modern BASIC:
[Glutfaden](https://github.com/HasoSchno70/Glutfaden). Both read the same
`.pxs` files.

## Screenshots

| | |
|---|---|
| **Importing a picture**<br>![Import a picture](docs/screenshots/en/import.png) | **Your threads and what is missing**<br>![Thread inventory](docs/screenshots/en/vorrat.png) |
| **What it looks like stitched**<br>![Preview on Aida fabric](docs/screenshots/en/vorschau.png) | **Thread usage and cost**<br>![Thread usage](docs/screenshots/en/statistik.png) |

**Diamond painting:** the same pattern with drills instead of stitches

![Diamond painting mode](docs/screenshots/en/diamond.png)

**The instructions as a PDF:** cover, thread list and one of the pattern pages

![Three pages of the instructions](docs/screenshots/en/pdf.png)

The picture is our own drawing and is included
([ballonfahrt.svg](docs/screenshots/ballonfahrt.svg)). To repeat this, import it
as a PNG at 120 × 90 stitches, at most 32 colors, no dithering, confetti 3.

## What it does

- **Drawing:** pencil, fill, lines, shapes, text and gradient; full, half,
  quarter and three-quarter stitches, backstitches, knots, beads and drills.
  Plus layers and mirrored drawing.
- **Threads:** 19 palettes, among them DMC, Anchor, Madeira, Mill Hill beads and
  three for diamond painting. Replace or merge colors, convert to another
  brand, blend two threads in one needle.
- **Importing:** pictures with preview and crop, and patterns as XSD, PAT and
  OXS.
- **Exporting:** print-ready instructions as PDF or HTML, with password and
  watermark if you like; also image files and OXS.
- **Stitching:** tick off progress, measure stitching time, thread usage, cost
  and shopping list, split a pattern across several hoops.
- **Extending:** your own plugins in Python; interface in German and English,
  dark and light.

**The details are in the [manual](docs/handbuch.en.md).**

## Getting started

**On Windows**, install `PySticky-Setup.exe` from the
[release page](https://github.com/HasoSchno70/Pysticky/releases/latest), or
start `PySticky.exe` without installing anything.

**From source** (Python 3.10 or newer):

```bash
git clone https://github.com/HasoSchno70/Pysticky.git
cd Pysticky
python -m venv .venv
.venv\Scripts\activate          # Linux: source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Every change is tested on Windows and Linux. There are no tests
for the Mac.

## Main shortcuts

| Key | |
|---|---|
| `Ctrl+I` | import a picture |
| `F5` | preview what it looks like stitched |
| `Ctrl+D` | switch between cross-stitch and diamond painting |
| `Ctrl+R` | replace a color |
| `Ctrl+M` | stitching mode |
| `Ctrl+Shift+G`, `Ctrl+Shift+I` | statistics, thread inventory |
| `Ctrl+E`, `Ctrl+Shift+E` | export as HTML, as PDF |
| `F1` | all shortcuts |

All shortcuts can be changed in the settings.

## Contributing

```bash
pip install -e ".[dev]"
pytest tests/
```

The structure is described in [ARCHITECTURE.en.md](ARCHITECTURE.en.md), building
the `.exe` in [BUILD.en.md](BUILD.en.md), and how to take part in
[CONTRIBUTING.en.md](CONTRIBUTING.en.md). The
[code of conduct](CODE_OF_CONDUCT.en.md) applies; please report vulnerabilities
as described in [SECURITY.en.md](SECURITY.en.md). Changes are listed in the
[changelog](CHANGELOG.en.md). `python scripts/screenshots.py` makes the pictures
above.

## License

[MIT](LICENSE)
