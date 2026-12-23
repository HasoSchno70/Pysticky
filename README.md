# PySticky

*Deutsch | [English](README.en.md)*

**Muster für Kreuzstich und Diamond Painting entwerfen**: von Hand zeichnen
oder ein Bild umwandeln lassen, in der Vorschau ansehen, wie es gestickt
aussieht, und als Anleitung mit Garnliste ausgeben.

[![CI](https://github.com/HasoSchno70/Pysticky/actions/workflows/ci.yml/badge.svg)](https://github.com/HasoSchno70/Pysticky/actions/workflows/ci.yml)
[![Neueste Fassung](https://img.shields.io/github/v/release/HasoSchno70/Pysticky?label=Fassung&color=2e9e6b)](https://github.com/HasoSchno70/Pysticky/releases/latest)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776ab)
![PySide6 6.6+](https://img.shields.io/badge/PySide6-6.6%2B-41cd52)
![Lizenz MIT](https://img.shields.io/badge/Lizenz-MIT-blue)

![PySticky mit dem Muster „Ballonfahrt“](docs/screenshots/de/editor.png)

Geschrieben in Python mit PySide6. Dasselbe Programm gibt es auch in
[Drachenhauch](https://github.com/HasoSchno70/Drachenhauch), einem modernen
BASIC: [Glutfaden](https://github.com/HasoSchno70/Glutfaden). Beide lesen
dieselben `.pxs`-Dateien.

## Bilder

| | |
|---|---|
| **Ein Bild importieren**<br>![Bild importieren](docs/screenshots/de/import.png) | **Garn-Vorrat und was noch fehlt**<br>![Garn-Vorratsliste](docs/screenshots/de/vorrat.png) |
| **So sieht es gestickt aus**<br>![Vorschau auf Aida-Stoff](docs/screenshots/de/vorschau.png) | **Garnverbrauch und Kosten**<br>![Garnverbrauch](docs/screenshots/de/statistik.png) |

**Diamond Painting:** dasselbe Muster mit Steinchen statt Stichen

![Diamond-Painting-Modus](docs/screenshots/de/diamond.png)

**Die Anleitung als PDF:** Deckblatt, Garnliste und eine der Musterseiten

![Drei Seiten der Anleitung](docs/screenshots/de/pdf.png)

Das Motiv ist eine eigene Zeichnung und liegt bei
([ballonfahrt.svg](docs/screenshots/ballonfahrt.svg)). Zum Nachmachen das Bild
als PNG mit 120 × 90 Stichen, höchstens 32 Farben, ohne Dithering und mit
Confetti 3 importieren.

## Was es kann

- **Zeichnen:** Stift, Füllen, Linien, Formen, Text und Farbverlauf; ganze,
  halbe, Viertel- und Dreiviertelstiche, Rückstiche, Knoten, Perlen und
  Drills. Dazu Ebenen und Spiegeln beim Zeichnen.
- **Garne:** 19 Paletten, darunter DMC, Anchor, Madeira, Perlen von Mill Hill
  und drei für Diamond Painting. Farben ersetzen, zusammenführen oder in ein
  anderes Fabrikat umrechnen, zwei Garne in einer Nadel mischen.
- **Importieren:** Bilder mit Vorschau und Ausschnitt, außerdem Muster als
  XSD, PAT und OXS.
- **Ausgeben:** druckfertige Anleitung als PDF oder HTML, auf Wunsch mit
  Passwort und Wasserzeichen; dazu Bilddateien und OXS.
- **Sticken:** Fortschritt abhaken, Stickzeit messen, Garnbedarf, Kosten und
  Einkaufsliste, Aufteilung auf mehrere Rahmen.
- **Erweitern:** eigene Plugins in Python; Oberfläche deutsch und englisch,
  dunkel und hell.

**Alles im Einzelnen steht im [Handbuch](docs/handbuch.md).**

## Loslegen

**Unter Windows** `PySticky-Setup.exe` von der
[Release-Seite](https://github.com/HasoSchno70/Pysticky/releases/latest)
installieren oder `PySticky.exe` ohne Installation starten.

**Aus dem Quelltext** (Python 3.10 oder neuer):

```bash
git clone https://github.com/HasoSchno70/Pysticky.git
cd Pysticky
python -m venv .venv
.venv\Scripts\activate          # Linux: source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Bei jeder Änderung laufen die Tests unter Windows und Linux. Für den Mac
gibt es keine Tests.

## Die wichtigsten Tasten

| Taste | |
|---|---|
| `Strg+I` | Bild importieren |
| `F5` | Vorschau, wie es gestickt aussieht |
| `Strg+D` | zwischen Kreuzstich und Diamond Painting wechseln |
| `Strg+R` | Farbe ersetzen |
| `Strg+M` | Sticken-Modus |
| `Strg+Umschalt+G`, `Strg+Umschalt+I` | Statistik, Garn-Vorrat |
| `Strg+E`, `Strg+Umschalt+E` | als HTML, als PDF ausgeben |
| `F1` | alle Tasten |

Alle Tasten lassen sich in den Einstellungen ändern.

## Mitentwickeln

```bash
pip install -e ".[dev]"
pytest tests/
```

Der Aufbau steht in [ARCHITECTURE.md](ARCHITECTURE.md), der Bau der `.exe` in
[BUILD.md](BUILD.md), wie man mitmacht in [CONTRIBUTING.md](CONTRIBUTING.md).
Es gilt der [Verhaltenskodex](CODE_OF_CONDUCT.md); Sicherheitslücken bitte wie
in [SECURITY.md](SECURITY.md) melden. Was sich wann geändert hat, steht im
[Changelog](CHANGELOG.md). Die Bilder oben macht `python scripts/screenshots.py`.

## Lizenz

[MIT](LICENSE)
