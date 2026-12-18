import pandas as pd
import numpy as np
from PIL import Image

# Funktionen zur objektiven Bewertung der Bildqualität
from skimage.metrics import (
    peak_signal_noise_ratio,
    structural_similarity
)

# Ergebnisse der Bildkompression einlesen
df = pd.read_csv("results/compression.csv")

# Liste zum Sammeln der Qualitätsmessungen
results = []

# Jede Zeile der CSV-Datei durchlaufen
# Jede Zeile entspricht einer komprimierten Bildvariante
for _, row in df.iterrows():

    # Originalbild laden und in RGB umwandeln
    # NumPy wandelt das Bild in ein mehrdimensionales Array um,
    # damit die einzelnen Pixel mathematisch verglichen werden können
    original = np.array(
        Image.open(row["original_path"]).convert("RGB")
    )

    # Komprimiertes Bild auf dieselbe Weise vorbereiten
    compressed = np.array(
        Image.open(row["compressed_path"]).convert("RGB")
    )

    # PSNR berechnen (Peak Signal-to-Noise Ratio)
    # Vergleicht die pixelweisen Abweichungen zwischen
    # dem Originalbild und dem komprimierten Bild
    # Ein höherer Wert bedeutet geringere Abweichungen
    # data_range=255 entspricht einem 8-Bit-Farbkanal

    # Je höher der PSNR-Wert, desto besser die Qualität des komprimierten Bildes
    psnr = peak_signal_noise_ratio(
        original,
        compressed,
        data_range=255
    )

    # SSIM berechnen (Structural Similarity Index Measure)
    # Berücksichtigt Helligkeit, Kontrast und Bildstrukturen
    
    # channel_axis=2 gibt an, dass sich die RGB-Farbkanäle
    # auf der dritten Achse des NumPy-Arrays befinden
    # Array-Aufbau: Höhe x Breite x Farbkanäle

    # Ein Wert nahe 1 steht für eine hohe Ähnlichkeit
    ssim = structural_similarity(
        original,
        compressed,
        data_range=255,
        channel_axis=2
    )

    # Qualitätswerte zusammen mit der eindeutigen
    # ID der Bildvariante speichern
    # Über diese ID können die Ergebnisse später mit
    # compression.csv zusammengeführt werden
    results.append({
        "variant_id": row["variant_id"],
        "psnr": psnr,
        "ssim": ssim
    })

    # Berechnete Qualitätswerte im Terminal ausgeben
    print(row["variant_id"], psnr, ssim)

# Qualitätsmessungen als CSV-Datei exportieren
pd.DataFrame(results).to_csv(
    "results/quality.csv",
    index=False
)

print("Qualitätsanalyse abgeschlossen.")
