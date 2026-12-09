# Week 4 - Day 1: Pipeline Refresh and Validation

## Objective
To refresh the existing dbt models and validate the GPS data stored in Snowflake.

## Activities Completed
- Checked Python environment.
- Verified Snowflake connection using dbt debug.
- Refreshed existing staging and intermediate dbt models.
- Executed dbt data tests.
- Validated raw GPS records in Snowflake.
- Checked unique devices and null values.

## Expected Validation Results
- Total GPS Records: 100000
- Unique Devices: 1000
- Null Device IDs: 0
- Null Latitudes: 0
- Null Longitudes: 0

## Conclusion
The Day 1 activity focuses on refreshing the existing data pipeline and validating the data stored in Snowflake.
## Mobility Analytics Mart Development

### Objective
To create device-level mobility summary and aggregated location mobility overview using dbt.

### Activities Completed
- Created the marts directory.
- Developed device-level mobility summary model.
- Developed location mobility overview model.
- Integrated existing intermediate dbt models.
- Added schema tests for data validation.
- Executed dbt models in Snowflake.
- Validated the generated analytical tables.

### Expected Outcome
Device-level mobility information and aggregated location activity are organized into analytical mart tables.

### Conclusion
The mobility analytics mart models provide structured data for further analysis and dashboard development.