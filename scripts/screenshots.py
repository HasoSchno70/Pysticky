"""Macht die Bilder für das README neu.

    python scripts/screenshots.py          # nach docs/screenshots/de und docs/screenshots/en
    python scripts/screenshots.py de       # nur eine Sprache

Das Fenster öffnet sich dabei von selbst. Einstellungen, Garn-Vorrat und
Versionen liegen in einem Wegwerf-Ordner, die eigenen bleiben unberührt.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).parent.parent
MOTIV = ROOT / "docs" / "screenshots" / "ballonfahrt.svg"


def _privat(ordner: Path) -> None:
    """Lenkt QSettings und AppData in den Wegwerf-Ordner."""
    from PySide6.QtCore import QSettings, QStandardPaths

    QStandardPaths.setTestModeEnabled(True)
    ini, nutzer = QSettings.Format.IniFormat, QSettings.Scope.UserScope
    QSettings.setPath(ini, nutzer, str(ordner))
    original = QSettings.__init__

    def init(self, *args, **kwargs):
        if args and isinstance(args[0], str) and not kwargs:
            original(self, ini, nutzer, *args)
        else:
            original(self, *args, **kwargs)

    QSettings.__init__ = init


def bilder(sprache: str, ordner: Path) -> None:
    _privat(ordner)
    from PySide6.QtCore import QEventLoop, QSettings, QSize, QTimer
    from PySide6.QtGui import QColor, QImage, QPainter
    from PySide6.QtPdf import QPdfDocument
    from PySide6.QtSvg import QSvgRenderer
    from PySide6.QtWidgets import QTabWidget

    sys.path.insert(0, str(ROOT / "src"))
    import pysticky.core.inventory as inventory
    from pysticky.app import PySticky
    from pysticky.config import APP_NAME, ORG_NAME
    from pysticky.core import get_palette_manager
    from pysticky.core.image_import import ImportSettings, import_image
    from pysticky.io.pdf_export import export_pdf

    inventory.get_inventory_path = lambda: ordner / "vorrat.json"
    einst = QSettings(ORG_NAME, APP_NAME)
    einst.setValue("ui_language", sprache)
    einst.setValue("theme", "dark")
    einst.sync()

    programm = PySticky([])
    programm.init()
    fenster = programm.main_window
    ziel = ROOT / "docs" / "screenshots" / sprache
    ziel.mkdir(parents=True, exist_ok=True)

    def warte(ms: int) -> None:
        schleife = QEventLoop()
        QTimer.singleShot(ms, schleife.quit)
        schleife.exec()

    def foto(ding, name: str, breite: int = 0, hoehe: int = 0) -> None:
        if breite:
            ding.resize(breite, hoehe)
        ding.show()
        warte(700)
        assert ding.grab().save(str(ziel / f"{name}.png")), name
        print(sprache, name, flush=True)

    # Das Motiv als Bild, wie es ein Mensch importieren würde
    bild = QImage(QSize(1200, 900), QImage.Format.Format_RGB32)
    bild.fill(QColor("white"))
    maler = QPainter(bild)
    QSvgRenderer(str(MOTIV)).render(maler)
    maler.end()
    quelle = ordner / ("Ballonfahrt.png" if sprache == "de" else "Balloon ride.png")
    bild.save(str(quelle))

    get_palette_manager().load_all()
    muster = import_image(
        quelle,
        ImportSettings(width=120, height=90, max_colors=32, confetti_min_run_size=3),
    )
    muster.name = "Ballonfahrt" if sprache == "de" else "Balloon ride"

    fenster.resize(1500, 950)
    fenster.show()
    fenster.set_pattern(muster)
    fenster._unsaved_changes = False
    fenster._update_title()
    fenster.info_panel.parentWidget().raise_()
    warte(600)
    foto(fenster, "editor")

    from pysticky.ui.dialogs import (
        ImageImportDialog,
        InventoryDialog,
        PatternPreviewDialog,
        PatternStatisticsDialog,
    )

    dialog = ImageImportDialog(fenster)
    dialog._load_image_from_path(str(quelle))
    dialog.spin_width.setValue(120)
    dialog.spin_colors.setValue(32)
    dialog.spin_confetti.setValue(3)
    warte(1500)
    foto(dialog, "import")
    dialog.close()

    dialog = PatternPreviewDialog(muster, fenster)
    foto(dialog, "vorschau", 1200, 900)
    dialog.close()

    dialog = PatternStatisticsDialog(muster, fenster)
    dialog.findChild(QTabWidget).setCurrentIndex(2)  # Garnverbrauch
    foto(dialog, "statistik")
    dialog.close()

    # Ein Vorrat, der für einen Teil der Farben reicht
    vorrat = inventory.Inventory()
    for i, eintrag in enumerate(muster.color_entries):
        garn = eintrag.thread
        vorrat.set(garn.manufacturer, garn.catalog_number, [2, 1, 0, 3, 1][i % 5], garn.name)
    vorrat.save()
    dialog = InventoryDialog(muster, fenster)
    foto(dialog, "vorrat")
    dialog.close()

    # Die Anleitung: Deckblatt, Legende und eine Musterseite nebeneinander
    pdf = ordner / f"{muster.name}.pdf"
    assert export_pdf(muster, pdf)
    dokument = QPdfDocument()
    dokument.load(str(pdf))
    print("Seiten", dokument.pageCount())
    breite, hoehe, luft = 560, 792, 24
    blatt = QImage(3 * breite + 4 * luft, hoehe + 2 * luft, QImage.Format.Format_RGB32)
    blatt.fill(QColor("#cdd5de"))
    maler = QPainter(blatt)
    for i, seite in enumerate([0, 2, 5]):
        x = luft + i * (breite + luft)
        maler.fillRect(x, luft, breite, hoehe, QColor("white"))
        maler.drawImage(x, luft, dokument.render(seite, QSize(breite, hoehe)))
    maler.end()
    blatt.save(str(ziel / "pdf.png"))
    dokument.close()

    fenster._on_toggle_diamond_view(True)
    fenster.canvas.zoom_fit()
    warte(400)
    foto(fenster, "diamond")
    sys.stdout.flush()
    if sys.platform == "win32":
        # Beim gewöhnlichen Ende stürzt Qt nach dem Zeichnen der PDF-Seiten ab
        import ctypes

        kernel = ctypes.WinDLL("kernel32")
        kernel.TerminateProcess(ctypes.c_void_p(-1), 0)
    os._exit(0)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--einzeln":
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            bilder(sys.argv[2], Path(tmp))
    for code in sys.argv[1:] or ["de", "en"]:
        # je Sprache ein eigener Prozess: die Texte stehen ab dem Start fest
        subprocess.run([sys.executable, __file__, "--einzeln", code], check=True)
