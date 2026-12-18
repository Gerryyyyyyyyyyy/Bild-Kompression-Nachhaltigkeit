import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Ordner für die Diagramme erstellen
Path("plots").mkdir(exist_ok=True)

# Messergebnisse der Bildkompression einlesen
compression = pd.read_csv(
    "results/compression.csv"
)

# Ergebnisse der Qualitätsmessung einlesen
quality = pd.read_csv(
    "results/quality.csv"
)

# Beide Tabellen anhand der eindeutigen variant_id verbinden.
# Dadurch werden jeder komprimierten Bildvariante
# die entsprechenden PSNR- und SSIM-Werte zugeordnet
#
# validate="one_to_one" überprüft, ob jede variant_id
# in beiden Tabellen höchstens einmal vorkommt
# Doppelte IDs würden zu einem Fehler führen
df = compression.merge(
    quality,
    on="variant_id",
    validate="one_to_one"
)

# Dateigrößen von Bytes in Kilobytes umrechne
df["size_kb"] = df["size_bytes"] / 1000

# Zusammengeführte Ergebnisse als CSV speichern
df.to_csv(
    "results/combined.csv",
    index=False
)

# Ergebnisse nach Bildformat gruppieren
# Für jedes Format entsteht eine eigene Punktreihe
# innerhalb desselben Diagramms
for fmt, group in df.groupby("format"):

    # Streudiagramm erstellen:
    # X-Achse = Dateigröße in KB
    # Y-Achse = Bildqualität anhand des SSIM-Werts
    # Jeder Punkt entspricht einer komprimierten Bildvariante
    plt.scatter(
        group["size_kb"],
        group["ssim"],
        label=fmt
    )

# Achsenbeschriftungen und Diagrammtitel festlegen
plt.xlabel("Dateigröße (KB)")
plt.ylabel("Bildqualität (SSIM)")
plt.title("Dateigröße und Bildqualität")

# Legende zur Unterscheidung der Bildformate anzeigen
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

# Diagramm als PNG mit hoher Auflösung speichern.
# 300 DPI eignen sich für das spätere Poster
plt.savefig(
    "plots/quality_vs_size.png",
    dpi=300
)

# Fertiges Diagramm in einem Fenster anzeigen
plt.show()
