
from pathlib import Path
import pandas as pd

# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]
GPS_FILE = BASE_DIR / "data" / "geopulse_cleaned_pings.csv"

CANNIB_DIR = BASE_DIR / "cannibalization"
OUTPUT_DIR = CANNIB_DIR / "outputs"
REPORT_DIR = CANNIB_DIR / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load GPS data
df = pd.read_csv(GPS_FILE)

required_columns = ["DeviceID", "Latitude", "Longitude", "Timestamp"]

for column in required_columns:
    if column not in df.columns:
        raise ValueError(f"Missing required column: {column}")

df["Timestamp"] = pd.to_datetime(df["Timestamp"], errors="coerce")
df = df.dropna(subset=["DeviceID", "Timestamp"]).copy()

# Extract time details
df["Date"] = df["Timestamp"].dt.date.astype(str)
df["Hour"] = df["Timestamp"].dt.hour
df["DayOfWeek"] = df["Timestamp"].dt.day_name()

def get_daypart(hour):
    if 5 <= hour <= 8:
        return "Early Morning"
    elif 9 <= hour <= 11:
        return "Morning"
    elif 12 <= hour <= 16:
        return "Afternoon"
    elif 17 <= hour <= 20:
        return "Evening"
    else:
        return "Night"

df["Daypart"] = df["Hour"].apply(get_daypart)

# 1. Hourly GPS activity
hourly = (
    df.groupby("Hour")
    .agg(
        TotalGPSRecords=("DeviceID", "count"),
        UniqueDevices=("DeviceID", "nunique")
    )
    .reset_index()
    .sort_values("Hour")
)

hourly.to_csv(
    OUTPUT_DIR / "gps_hourly_activity.csv",
    index=False
)

# 2. Daypart activity
daypart_order = [
    "Early Morning", "Morning", "Afternoon", "Evening", "Night"
]

daypart = (
    df.groupby("Daypart")
    .agg(
        TotalGPSRecords=("DeviceID", "count"),
        UniqueDevices=("DeviceID", "nunique")
    )
    .reindex(daypart_order)
    .fillna(0)
    .reset_index()
)

daypart.to_csv(
    OUTPUT_DIR / "gps_daypart_activity.csv",
    index=False
)

# 3. Daily activity
daily = (
    df.groupby("Date")
    .agg(
        TotalGPSRecords=("DeviceID", "count"),
        UniqueDevices=("DeviceID", "nunique")
    )
    .reset_index()
    .sort_values("Date")
)

daily.to_csv(
    OUTPUT_DIR / "gps_daily_activity.csv",
    index=False
)

# 4. Peak activity hours
peak_hours = hourly.sort_values(
    "TotalGPSRecords",
    ascending=False
).head(5)

peak_hours.to_csv(
    OUTPUT_DIR / "gps_peak_activity_hours.csv",
    index=False
)

# Generate report
peak_hour = int(hourly.loc[
    hourly["TotalGPSRecords"].idxmax(), "Hour"
])

peak_daypart = daypart.loc[
    daypart["TotalGPSRecords"].idxmax(), "Daypart"
]

report = f"""
TIME-BASED GPS ACTIVITY ANALYSIS REPORT

Total GPS Records: {len(df)}
Unique Devices: {df['DeviceID'].nunique()}
Date Range: {df['Timestamp'].min()} to {df['Timestamp'].max()}

Peak Activity Hour: {peak_hour}:00
Most Active Daypart: {peak_daypart}

Generated Outputs:
1. gps_hourly_activity.csv
2. gps_daypart_activity.csv
3. gps_daily_activity.csv
4. gps_peak_activity_hours.csv

Note:
This analysis measures GPS ping activity.
It does not represent confirmed store visits or
store-level customer traffic because verified
store coordinates are not available yet.
"""

(REPORT_DIR / "time_based_store_analysis_report.txt").write_text(
    report,
    encoding="utf-8"
)

print("Time-based GPS activity analysis completed!")
print(f"Total GPS records: {len(df)}")
print(f"Unique devices: {df['DeviceID'].nunique()}")
print(f"Peak activity hour: {peak_hour}:00")
print(f"Most active daypart: {peak_daypart}")
print("Output files and report generated successfully.")
