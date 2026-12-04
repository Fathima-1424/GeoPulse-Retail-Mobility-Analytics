
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "cannibalization"
OUT = BASE / "outputs"
REPORTS = BASE / "reports"
CHARTS = BASE / "visualizations"

STORE_FILE = BASE / "store_locations.csv"
if not STORE_FILE.exists():
    STORE_FILE = ROOT / "store_locations.csv"

OUT.mkdir(parents=True, exist_ok=True)
REPORTS.mkdir(parents=True, exist_ok=True)
CHARTS.mkdir(parents=True, exist_ok=True)

if STORE_FILE.exists():
    stores = pd.read_csv(STORE_FILE)
else:
    stores = pd.DataFrame()

has_store_data = (
    not stores.empty
    and {"StoreID", "Latitude", "Longitude"}.issubset(stores.columns)
)

overlap = pd.DataFrame(columns=[
    "store_a", "store_b", "shared_devices"
])

overlap.to_csv(
    OUT / "validated_store_overlap.csv", index=False
)

plt.figure(figsize=(8, 5))
if has_store_data:
    plt.scatter(stores["Longitude"], stores["Latitude"])
    plt.title("Store Location Distribution")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
else:
    plt.text(
        0.5, 0.5,
        "Store coordinates unavailable\nOverlap analysis pending",
        ha="center", va="center"
    )
    plt.title("Store Pair Overlap - Pending Data")

plt.tight_layout()
plt.savefig(CHARTS / "store_pair_overlap_chart.png")
plt.close()

with open(REPORTS / "store_overlap_report.txt", "w") as f:
    f.write("STORE OVERLAP VALIDATION\n")
    f.write("=" * 35 + "\n")

    if has_store_data:
        f.write(f"Available stores: {len(stores)}\n")
        f.write("Store locations found. Geofence matching is required.\n")
    else:
        f.write("Store location data is missing or header-only.\n")
        f.write("Store-pair overlap cannot be calculated reliably.\n")

    f.write("No artificial zero overlap values have been generated.\n")

print("Store overlap validation completed.")
print("Store data available:", has_store_data)
