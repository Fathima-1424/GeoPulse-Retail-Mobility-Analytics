
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "geopulse_cleaned_pings.csv"
BASE = ROOT / "cannibalization"
OUT = BASE / "outputs"
REPORTS = BASE / "reports"
CHARTS = BASE / "visualizations"

for folder in [OUT, REPORTS, CHARTS]:
    folder.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)

df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")
df["Latitude"] = pd.to_numeric(df["Latitude"], errors="coerce")
df["Longitude"] = pd.to_numeric(df["Longitude"], errors="coerce")

df = df.dropna(subset=[
    "DeviceID", "Timestamp", "Latitude", "Longitude"
]).copy()

df["Date"] = df["Timestamp"].dt.date
df["Week"] = df["Timestamp"].dt.to_period("W").astype(str)

# Device visit frequency
device_frequency = (
    df.groupby("DeviceID")
    .size()
    .reset_index(name="gps_records")
)

device_frequency["visitor_category"] = "Single-device"
device_frequency.to_csv(
    OUT / "device_visit_frequency.csv", index=False
)

# Daily movement
daily = (
    df.groupby("Date")
    .agg(
        total_records=("DeviceID", "size"),
        unique_devices=("DeviceID", "nunique")
    )
    .reset_index()
)

# Weekly movement
weekly = (
    df.groupby("Week")
    .agg(
        total_records=("DeviceID", "size"),
        unique_devices=("DeviceID", "nunique")
    )
    .reset_index()
)

weekly.to_csv(
    OUT / "weekly_cannibalization_metrics.csv", index=False
)

# Multi-store analysis cannot be calculated without store coordinates.
summary = pd.DataFrame([{
    "total_records": len(df),
    "unique_devices": df["DeviceID"].nunique(),
    "daily_periods": len(daily),
    "weekly_periods": len(weekly),
    "multi_store_devices": "Pending store coordinates",
    "multi_store_percentage": "Not calculable yet"
}])

summary.to_csv(
    OUT / "validated_device_summary.csv", index=False
)

# Chart 1: Device record distribution
plt.figure(figsize=(9, 5))
plt.hist(device_frequency["gps_records"], bins=20)
plt.title("Device GPS Record Frequency")
plt.xlabel("Number of GPS records")
plt.ylabel("Number of devices")
plt.tight_layout()
plt.savefig(CHARTS / "multi_store_device_distribution.png")
plt.close()

# Chart 2: Weekly movement
plt.figure(figsize=(10, 5))
plt.plot(
    weekly["Week"],
    weekly["unique_devices"],
    marker="o"
)
plt.title("Weekly Unique Device Movement")
plt.xlabel("Week")
plt.ylabel("Unique devices")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(CHARTS / "device_visit_frequency.png")
plt.close()

# Chart 3: Daily movement
plt.figure(figsize=(10, 5))
plt.plot(
    daily["Date"].astype(str),
    daily["unique_devices"],
    marker="o"
)
plt.title("Daily Unique Device Movement")
plt.xlabel("Date")
plt.ylabel("Unique devices")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(CHARTS / "store_pair_overlap_chart.png")
plt.close()

# Analysis report
with open(REPORTS / "cannibalization_analysis_report.txt", "w") as f:
    f.write("GEOPULSE CANNIBALIZATION ANALYSIS\n")
    f.write("=" * 40 + "\n")
    f.write(f"GPS records: {len(df)}\n")
    f.write(f"Unique devices: {df['DeviceID'].nunique()}\n")
    f.write(f"Daily periods: {len(daily)}\n")
    f.write(f"Weekly periods: {len(weekly)}\n")
    f.write("Multi-store percentage: Pending store coordinates\n")

# Business insights
with open(REPORTS / "business_insights_report.txt", "w") as f:
    f.write("GEOPULSE BUSINESS INSIGHTS\n")
    f.write("=" * 40 + "\n")
    f.write(f"Total GPS records: {len(df)}\n")
    f.write(f"Unique devices: {df['DeviceID'].nunique()}\n")
    f.write("Daily and weekly device movement has been generated.\n")
    f.write("Store cannibalization requires valid store coordinates.\n")

print("Cannibalization analysis completed.")
print(summary.to_string(index=False))
