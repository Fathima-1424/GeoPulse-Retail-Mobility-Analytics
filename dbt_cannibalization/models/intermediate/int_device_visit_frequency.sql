
{{ config(materialized='table') }}

SELECT
    device_id,
    ST_ASWKT(location) AS observed_location,
    TO_DATE(event_timestamp) AS activity_date,
    COUNT(*) AS daily_gps_ping_count,
    MIN(event_timestamp) AS first_seen_timestamp,
    MAX(event_timestamp) AS last_seen_timestamp

FROM {{ ref('stg_gps_pings') }}

WHERE location IS NOT NULL

GROUP BY
    device_id,
    ST_ASWKT(location),
    TO_DATE(event_timestamp)
