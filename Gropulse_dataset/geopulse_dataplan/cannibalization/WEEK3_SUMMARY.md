# GeoPulse - Week 3 Summary

## Day 1 - GPS Data Readiness
- Validated 100,000 GPS records from 1,000 devices.
- Checked missing values, invalid coordinates and duplicate records.
- Created GPS data readiness and store location reports.

## Day 2 - Store Visit Mapping
- Developed store visit mapping scripts.
- Created SQL queries for multi-store device analysis.
- Generated store overlap and daily trend outputs.
- Prepared cannibalization analysis reports.

## Day 3 - Snowflake and dbt
- Configured Snowflake connection with dbt.
- Registered GEOPULSE_DB.RAW.GPS_PINGS as a source.
- Created the stg_gps_pings staging model.
- Successfully created RAW.STG_GPS_PINGS view.
- Executed four NOT NULL data quality tests.
- All four tests passed.

## Technologies
Python, SQL, Snowflake, dbt, Git and GitHub.

## Pending Dependency
Actual store coordinates are required to complete reliable store-level geofence matching and cannibalization analysis.

## Outcome
GPS data preparation, store visit analysis workflow and dbt staging validation were completed for Week 3.
