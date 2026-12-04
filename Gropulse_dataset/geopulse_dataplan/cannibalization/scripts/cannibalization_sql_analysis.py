from pathlib import Path
import sqlite3
import pandas as pd

# Folder locations
CANNIBALIZATION_DIR = Path(__file__).resolve().parents[1]

SQL_DIR = CANNIBALIZATION_DIR / "sql"
OUTPUT_DIR = CANNIBALIZATION_DIR / "outputs"
REPORT_DIR = CANNIBALIZATION_DIR / "reports"

INPUT_FILE = OUTPUT_DIR / "gps_store_geofence_matches.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Input validation
if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Input file not found: {INPUT_FILE}"
    )

# Load GPS-store mapping results
gps_matches = pd.read_csv(INPUT_FILE)

required_columns = [
    "DeviceID",
    "StoreID",
    "StoreName",
    "Timestamp"
]

for column in required_columns:
    if column not in gps_matches.columns:
        raise ValueError(f"Missing column: {column}")

# Create temporary SQL database
connection = sqlite3.connect(":memory:")

gps_matches.to_sql(
    "gps_store_geofence_matches",
    connection,
    if_exists="replace",
    index=False
)

def execute_sql(filename):
    sql_file = SQL_DIR / filename

    if not sql_file.exists():
        raise FileNotFoundError(
            f"SQL file missing: {sql_file}"
        )

    query = sql_file.read_text(encoding="utf-8")

    return pd.read_sql_query(query, connection)

# Model 1: Daily device-store visits
daily_visits = execute_sql(
    "01_device_store_visits.sql"
)

daily_visits.to_sql(
    "device_store_visits_by_day",
    connection,
    if_exists="replace",
    index=False
)

daily_visits.to_csv(
    OUTPUT_DIR / "device_store_visits_by_day.csv",
    index=False
)

# Model 2: Device multi-store summary
device_summary = execute_sql(
    "02_device_multi_store_summary.sql"
)

device_summary.to_csv(
    OUTPUT_DIR / "device_multi_store_summary.csv",
    index=False
)

# Model 3: Store pair overlap
store_overlap = execute_sql(
    "03_store_pair_overlap.sql"
)

store_overlap.to_csv(
    OUTPUT_DIR / "store_pair_overlap.csv",
    index=False
)

# Model 4: Daily multi-store trend
daily_trend = execute_sql(
    "04_daily_multi_store_trend.sql"
)

daily_trend.to_csv(
    OUTPUT_DIR / "daily_multi_store_trend.csv",
    index=False
)

# Calculate overall metrics
total_devices = len(device_summary)

if total_devices > 0:
    multiple_store_devices = int(
        device_summary["VisitedMultipleStores"].sum()
    )

    percentage = (
        multiple_store_devices / total_devices
    ) * 100
else:
    multiple_store_devices = 0
    percentage = 0.0

# Create report
report_file = REPORT_DIR / "cannibalization_sql_report.txt"

with open(report_file, "w", encoding="utf-8") as report:
    report.write("CANNIBALIZATION SQL ANALYSIS REPORT\n")
    report.write("===================================\n\n")

    report.write(
        f"GPS-store matched records: {len(gps_matches)}\n"
    )
    report.write(
        f"Devices mapped to stores: {total_devices}\n"
    )
    report.write(
        f"Devices visiting multiple stores: "
        f"{multiple_store_devices}\n"
    )
    report.write(
        f"Multiple-store device percentage: "
        f"{percentage:.2f}%\n"
    )
    report.write(
        f"Store pairs with shared devices: "
        f"{len(store_overlap)}\n\n"
    )

    if gps_matches.empty:
        report.write(
            "No GPS-store matches are available.\n"
            "Actual store coordinates are required before "
            "real cannibalization results can be calculated.\n"
        )
    else:
        report.write(
            "SQL analysis completed using GPS-store matched data.\n"
        )

    report.write(
        "\nNote: Device overlap is a mobility indicator. "
        "It does not independently prove sales cannibalization.\n"
    )

connection.close()

print("Cannibalization SQL analysis completed!")
print("Daily device visits:", len(daily_visits))
print("Devices analysed:", total_devices)
print("Multiple-store devices:", multiple_store_devices)
print("Store pairs:", len(store_overlap))
print("SQL outputs and report generated successfully.")