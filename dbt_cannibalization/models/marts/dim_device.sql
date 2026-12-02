
{{ config(materialized='table') }}

SELECT
    device_id,
    total_gps_pings,
    first_seen_timestamp,
    last_seen_timestamp,
    distinct_observed_locations
FROM {{ ref('int_unique_devices') }}
