
# GeoPulse – Day 4: Unique Device Tracking

## Objective
To identify unique GPS devices and analyse their
observed location activity and movement timeline.

## Work Completed
- Identified unique DeviceIDs.
- Calculated total GPS pings per device.
- Identified first and last observed timestamps.
- Aggregated repeated observations by location.
- Calculated distinct observed location counts.
- Classified devices into single-location and multi-location groups.
- Created device activity timelines.

## dbt Models
1. int_unique_devices
2. int_device_store_visits
3. int_device_visit_frequency
4. int_device_store_counts
5. int_device_visit_timeline

## Execution Results
- Total GPS records: 100,000
- Unique devices: 1,000
- Models executed: 5
- Successful models: 5
- Failed models: 0

## Data Limitation
Store coordinates are not yet available.
Observed GPS locations are not verified store visits.
Actual store-level analysis requires verified store
coordinates and geofence matches.

## Technologies
Snowflake, dbt, SQL and Python.
