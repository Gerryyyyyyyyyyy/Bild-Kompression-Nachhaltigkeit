import numpy as np
import matplotlib.pyplot as plt

# Vorläufige, fiktive Energiewerte in Joule
# Diese werden später durch unsere Messdaten
# und geeignete Literaturwerte ersetzt

# JPEG: Energieaufwand für einmalige Kompression
jpeg_encode = 2

# JPEG: Energieaufwand für Dekompression pro Abruf
jpeg_decode = 0.2

# JPEG: Energieaufwand für Datenübertragung pro Abruf
jpeg_transfer = 0.8

# Entsprechende Energiewerte für AVIF
avif_encode = 12
avif_decode = 0.5
avif_transfer = 0.3

# Array mit allen ganzzahligen Abrufzahlen von 0 bis 200
downloads = np.arange(0, 201)

# Gesamtenergie für JPEG berechnen

# Die Kompression erfolgt nur einmal
# Datenübertragung und Dekompression erfolgen
# in diesem vereinfachten Modell bei jedem Abruf

# NumPy berechnet die Formel automatisch für
# sämtliche Abrufzahlen im downloads-Array
jpeg_total = jpeg_encode + downloads * (
    jpeg_decode + jpeg_transfer
)

# Gesamtenergie für AVIF nach demselben Prinzip berechnen
avif_total = avif_encode + downloads * (
    avif_decode + avif_transfer
)

# Beide Energieverläufe als Liniendiagramm darstellen
# Der Schnittpunkt der Linien entspricht dem Break-even
plt.plot(downloads, jpeg_total, label="JPEG")
plt.plot(downloads, avif_total, label="AVIF")

# Achsenbeschriftungen festlegen
plt.xlabel("Anzahl der Bildabrufe")
plt.ylabel("Energieaufwand (J)")

# Titel und Legende hinzufügen
plt.title("Energetische Break-even-Analyse")
plt.legend()
plt.grid(alpha=0.3)
plt.show()
