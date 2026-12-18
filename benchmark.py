from PIL import Image
from io import BytesIO
from pathlib import Path
from time import perf_counter
from datetime import datetime

# Einstellungen für den Benchmark
DURATION = 60       # Angestrebte Messdauer in Sekunden
FORMAT = "JPEG"     # Zu untersuchendes Bildformat MUSS FÜR JEDES FORMAT AUS DER LISTE FORMATS ANGEGEBEN WERDEN
QUALITY = 80        # Qualitätsparameter der Kompression

# Alle Originalbilder vor Beginn der Messung laden
# Dadurch wird verhindert, dass das wiederholte Einlesen
# von der Festplatte die Messung unnötig beeinflusst
images = [
    Image.open(path).convert("RGB")
    for path in Path("data/original").glob("*.png")
]

# Überprüfen, ob mindestens ein Testbild vorhanden ist
if not images:
    raise SystemExit("Keine Testbilder gefunden.")

# Zähler für die Anzahl der durchgeführten Kompressionen
count = 0

# Auf Benutzereingabe warten, damit vorher die
# HWiNFO-Aufzeichnung gestartet werden kann
input("HWiNFO-Aufzeichnung starten und Enter drücken.")

# Aktuelle Uhrzeit ausgeben.
# Diese wird später benötigt, um den Messzeitraum
# in der HWiNFO-CSV-Datei zu identifizieren
print("Start:", datetime.now().isoformat())

# Startzeit für die genaue Laufzeitmessung
start = perf_counter()

# Kompressionen wiederholen, bis die festgelegte
# Benchmarkdauer erreicht oder überschritten wurde
while perf_counter() - start < DURATION:

    # Bilder nacheinander ausgewählt
    # Sobald das letzte Bild erreicht wurde, beginnt
    # die Auswahl wieder beim ersten Bild
    image = images[count % len(images)]

    # Temporären Speicher im RAM erstellen
    # Die Bilder werden nicht auf die Festplatte geschrieben,
    # da hauptsächlich der Kompressionsaufwand untersucht wird
    buffer = BytesIO()

    # Ausgewähltes Bild komprimieren
    image.save(
        buffer,
        format=FORMAT,
        quality=QUALITY
    )

    # Anzahl der abgeschlossenen Kompressionen erhöhen
    count += 1

# Tatsächliche Laufzeit berechnen
# Sie kann etwas größer als DURATION sein,
# da die letzte Kompression vollständig beendet wird
elapsed = perf_counter() - start

# Endzeit zur Zuordnung der HWiNFO-Messwerte ausgeben
print("Ende:", datetime.now().isoformat())

# Ergebnisse des Benchmarks ausgeben
print("Format:", FORMAT)
print("Dauer:", elapsed, "Sekunden")
print("Verarbeitete Bilder:", count)

# Durchsatz berechnen:
# Anzahl der verarbeiteten Bilder pro Sekunde
print("Bilder pro Sekunde:", count / elapsed)
