
{{ config(materialized='table') }}

SELECT
    device_id,
    ST_ASWKT(location) AS observed_location,
    COUNT(*) AS total_gps_pings,
    MIN(event_timestamp) AS first_visit_timestamp,
    MAX(event_timestamp) AS last_visit_timestamp

FROM {{ ref('stg_gps_pings') }}

WHERE location IS NOT NULL

GROUP BY
    device_id,
    ST_ASWKT(location)
