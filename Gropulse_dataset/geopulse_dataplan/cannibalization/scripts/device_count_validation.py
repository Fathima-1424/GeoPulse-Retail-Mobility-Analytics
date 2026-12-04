
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "geopulse_cleaned_pings.csv"
OUT = ROOT / "cannibalization" / "outputs"
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)

required = ["DeviceID", "Latitude", "Longitude", "Timestamp"]
missing = [c for c in required if c not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")

df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")
df["Latitude"] = pd.to_numeric(df["Latitude"], errors="coerce")
df["Longitude"] = pd.to_numeric(df["Longitude"], errors="coerce")

valid = df.dropna(subset=required).copy()

summary = pd.DataFrame([{
    "total_records": len(df),
    "valid_records": len(valid),
    "invalid_records": len(df) - len(valid),
    "unique_devices": valid["DeviceID"].nunique(),
    "duplicate_rows": int(df.duplicated().sum()),
    "duplicate_device_records": int(valid.duplicated(
        subset=["DeviceID", "Timestamp", "Latitude", "Longitude"]
    ).sum())
}])

summary.to_csv(OUT / "validated_device_summary.csv", index=False)

print(summary.to_string(index=False))
print("\nDevice count validation completed.")
