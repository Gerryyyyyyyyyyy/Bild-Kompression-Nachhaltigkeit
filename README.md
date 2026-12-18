
# Nachhaltigkeit moderner Bildkompressionsverfahren

## Projektbeschreibung

Block A – Computergrafik mit Schwerpunkt Kompression

Im Rahmen dieses Gruppenprojekts untersuchen wir die
Bildkompressionsverfahren JPEG, WebP und AVIF hinsichtlich
ihrer Bildqualität, Speicherplatzeffizienz und ihres
Energieaufwands.

Ziel ist es herauszufinden, ob moderne Kompressionsverfahren
tatsächlich Ressourcen und Energie einsparen oder ob der
Aufwand lediglich auf andere Verarbeitungsschritte verlagert
wird.

Neben der Kompression und Dekompression werden objektive
Bildqualitätsmetriken, subjektive Nutzerbewertungen und
eine energetische Break-even-Analyse betrachtet.

## Voraussetzungen

- Python 3.12 (empfohlen)
- Git
- HWiNFO64 für die Energiemessung
- Visual Studio Code oder eine andere Entwicklungsumgebung

Zusätzliche externe Messtechnik ist nicht erforderlich,
sofern geeignete CPU-Sensoren verfügbar sind.

## Installation

Repository klonen:

```bash
git clone <repository-url>
cd <repository-name>
```

Virtuelle Python-Umgebung erstellen:

```bash
py -3.12 -m venv .venv
```

Virtuelle Umgebung unter Windows (CMD) aktivieren:

```bash
.venv\Scripts\activate
```

Benötigte Python-Bibliotheken installieren:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Projektstruktur

```text
Bildkompression/
├── data/
│   ├── original/
│   └── compressed/
├── results/
├── plots/
├── compression.py
├── benchmark.py
├── quality.py
├── analysis.py
├── break_even.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Testdatensatz

Die Originalbilder werden im Ordner data/original/
als PNG-Dateien gespeichert.

Für erste Versuche wird der Kodak Lossless Image Dataset
verwendet:

https://r0k.us/graphics/kodak/

Der Datensatz soll im weiteren Projektverlauf um
unterschiedliche Bildmotive, Detailgrade und Auflösungen
erweitert werden.

## Verwendung

### 1. Bildkompression

```bash
python compression.py
```

Komprimiert die Originalbilder in JPEG, WebP und AVIF
mit den Qualitätsparametern 20, 40, 60, 80 und 95.

Erfasst werden:

- Dateigröße in Bytes
- Kompressionszeit in Millisekunden
- Dekompressionszeit in Millisekunden
- Bildformat und Qualitätsparameter
- Bildabmessungen

Ausgabe: results/compression.csv

### 2. Energiemessung

```bash
python benchmark.py
```

Führt wiederholt Bildkompressionen über einen festgelegten
Zeitraum durch.

Vor dem Start muss die Sensoraufzeichnung in HWiNFO64
aktiviert werden.

Das zu untersuchende Bildformat, die Qualitätsstufe und
die Messdauer können im Skript eingestellt werden.

Die Energie wird näherungsweise aus der CPU-Leistungsaufnahme
und der Messdauer bestimmt.

### 3. Bildqualitätsbewertung

```bash
python quality.py
```

Vergleicht die komprimierten Bilder mit den Originalbildern
anhand folgender Qualitätsmetriken:

- PSNR (Peak Signal-to-Noise Ratio)
- SSIM (Structural Similarity Index Measure)

Ausgabe: results/quality.csv

### 4. Datenauswertung

```bash
python analysis.py
```

Verbindet die Kompressionsdaten mit den Qualitätsmessungen
und erstellt Diagramme zur Visualisierung der Ergebnisse.

Ausgaben:

- results/combined.csv
- plots/quality_vs_size.png

### 5. Break-even-Analyse

```bash
python break_even.py
```

Untersucht modellbasiert, ab welcher Anzahl von Bildabrufen
sich ein höherer initialer Kompressionsaufwand durch
geringere Datenübertragungsmengen amortisieren könnte.

Aktuell werden hierfür fiktive Testdaten verwendet.

## Reihenfolge der Ausführung

Für die Kompressions- und Qualitätsanalyse:

```bash
python compression.py
python quality.py
python analysis.py
```

Der Benchmark und die Break-even-Analyse können unabhängig
davon ausgeführt werden. Der Benchmark benötigt lediglich
vorhandene Originalbilder.

## Arbeitsaufteilung

Das Projekt umfasst insgesamt 160 Arbeitsstunden,
aufgeteilt auf vier Gruppenmitglieder mit jeweils 40 Stunden.

| Person | Aufgabenbereich |
|--------|-----------------|
| 1 | Bildkompression und Datensatz |
| 2 | Energiemessung und Performance |
| 3 | Bildqualität und Nutzerstudie |
| 4 | Datenvisualisierung und Break-even-Analyse |

Die einzelnen Bereiche werden möglichst parallel entwickelt
und anschließend zusammengeführt.

## Entwicklungsstand

Das Repository enthält derzeit einen ersten Prototyp.

- [x] Grundlegende Projektstruktur
- [x] Implementierung der Bildkompression
- [x] Grundlegender Kompressionsbenchmark
- [x] Implementierung von PSNR und SSIM
- [x] Grundlegende Datenvisualisierung
- [x] Break-even-Modell mit Testdaten
- [ ] Vollständiger Testdatensatz
- [ ] Untersuchung verschiedener Auflösungen
- [ ] Standardisierung der Encoder-Einstellungen
- [ ] Automatisierte Auswertung der Energiemessungen
- [ ] Dekompressionsbenchmark
- [ ] Wiederholungsmessungen
- [ ] Vergleich bei gleicher tatsächlicher Bildqualität
- [ ] Durchführung einer Nutzerstudie
- [ ] Statistische Gesamtauswertung
- [ ] Break-even-Analyse mit realen Messdaten
- [ ] Wissenschaftliches Poster

## Einschränkungen

Die softwarebasierte Energiemessung erfasst näherungsweise
den Energieaufwand der CPU und nicht den Gesamtenergieverbrauch
des Computers.

Die Qualitätsparameter der verschiedenen Bildformate sind
nicht unmittelbar miteinander vergleichbar. Die abschließende
Auswertung erfolgt daher anhand der tatsächlich gemessenen
Bildqualität.

Die Energie der Datenübertragung wird anhand von
Literaturwerten und Modellannahmen untersucht.

## Quellen

- Kodak Image Dataset:
  https://r0k.us/graphics/kodak/

- Pillow:
  https://pillow.readthedocs.io/

- Scikit-image:
  https://scikit-image.org/

- HWiNFO:
  https://www.hwinfo.com/

## Projektstatus

In Entwicklung.
