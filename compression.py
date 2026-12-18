
from pathlib import Path
from PIL import Image
import pandas as pd
from time import perf_counter
from io import BytesIO

# Pfade zu den Eingabe- und Ausgabeordnern
INPUT = Path("data/original")
OUTPUT = Path("data/compressed")
RESULTS = Path("results")

# Zu untersuchende Bildformate und Qualitätsparameter
FORMATS = ["JPEG", "WEBP", "AVIF"]
QUALITIES = [20, 40, 60, 80, 95]

# Ausgabeordner erstellen, falls sie noch nicht existieren
OUTPUT.mkdir(parents=True, exist_ok=True)
RESULTS.mkdir(exist_ok=True)

# Liste zum Sammeln aller Messergebnisse
results = []

# Alle PNG-Dateien aus dem Originalordner durchlaufen
for path in sorted(INPUT.glob("*.png")):

    # Bild laden und in einen einheitlichen RGB-Farbraum umwandeln
    image = Image.open(path).convert("RGB")

    # Jedes Bild mit jedem Format und jeder Qualitätsstufe komprimieren
    for fmt in FORMATS:
        for quality in QUALITIES:

            # Eindeutige ID zur späteren Zuordnung der Bildvariante
            variant_id = (
                f"{path.stem}_{fmt.lower()}_q{quality}"
            )

            # Dateinamen der komprimierten Variante erzeugen
            filename = OUTPUT / (
                f"{variant_id}.{fmt.lower()}"
            )

            # Temporärer Speicher im RAM.
            # Dadurch beeinflusst die Schreibgeschwindigkeit
            # der SSD oder Festplatte die Zeitmessung weniger
            buffer = BytesIO()

            # Startzeit der Kompression erfassen
            start = perf_counter()

            # Bild mit ausgewähltem Format und Qualitätsparameter
            # komprimieren und zunächst im RAM speichern
            image.save(
                buffer,
                format=fmt,
                quality=quality
            )

            # Kompressionsdauer berechnen von Sekunden in Millisekunden 
            encode_ms = (perf_counter() - start) * 1000

            # Komprimierte Bilddaten aus dem RAM auslesen
            compressed = buffer.getvalue()

            # Komprimiertes Bild dauerhaft speichern
            filename.write_bytes(compressed)

            # Startzeit der Dekompression erfassen
            start = perf_counter()

            # Komprimierte Bilddaten wieder als Bild öffnen.
            # load() erzwingt die vollständige Dekodierung,
            # da Image.open() allein das Bild noch nicht
            # vollständig dekodiert
            with Image.open(BytesIO(compressed)) as decoded:
                decoded.load()

            # Dekompressionsdauer in Millisekunden
            decode_ms = (perf_counter() - start) * 1000

            # Messergebnisse als Dictionary speichern.
            # Jeder Eintrag entspricht einer komprimierten Bildvariante
            results.append({
                "variant_id": variant_id,
                "image_id": path.stem,
                "original_path": str(path),
                "compressed_path": str(filename),
                "format": fmt,
                "quality": quality,
                "width": image.width,
                "height": image.height,
                "size_bytes": len(compressed),
                "encode_ms": encode_ms,
                "decode_ms": decode_ms
            })

            # Fortschritt im Terminal anzeigen
            print(f"Fertig: {variant_id}")

# Programm abbrechen, wenn keine Testbilder gefunden wurden
if not results:
    raise SystemExit("Keine PNG-Testbilder gefunden.")

# Liste in eine Tabelle umwandeln und als CSV exportieren.
# index=False verhindert eine zusätzliche Index-Spalte
pd.DataFrame(results).to_csv(
    RESULTS / "compression.csv",
    index=False
)

print("Kompression abgeschlossen.")
