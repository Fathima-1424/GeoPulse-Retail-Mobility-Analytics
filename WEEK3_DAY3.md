# Day 3 – dbt Setup and Staging Models

## Goal
Python-la clean panna GPS data-va dbt use panni SQL models-ah transform pannanum.

## Enna work pannanum?

1. dbt project create panni configure pannanum.
2. Store locations details database-la load pannanum.
3. GPS events data-va database-la load pannanum.
4. Device endha store/location-ku visit pannuchu nu data prepare pannanum.
5. SQL use panni column names standardize pannanum.
6. Null values and duplicate records irukka nu check pannanum.
7. dbt tests run panni data correct-ah irukka nu verify pannanum.

## Create panna vendiya files

- `stg_gps_pings.sql` – GPS data clean panni standardize pannanum.
- `stg_store_locations.sql` – Store details clean pannanum.
- `stg_device_store_visits.sql` – Device-store visit data prepare pannanum.
- `staging.yml` – dbt data tests define pannanum.
- `store_locations.csv` – Store details save pannanum.
- `dbt_project.yml` – dbt project settings configure pannanum.
- `README.md` – Project setup and execution details explain pannanum.

## Additional Validation Reports

- `dbt_setup_report.txt` – dbt setup details record pannanum.
- `staging_validation_report.txt` – Null checks, duplicate checks and dbt test results record pannanum.

## Expected Outcome

GPS data, store details and device-store visit data dbt use panni staging models-ah transform panni validate pannanum.