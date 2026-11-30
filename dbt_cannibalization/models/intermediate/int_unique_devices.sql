
{{ config(materialized='table') }}

SELECT
    device_id,
    COUNT(*) AS total_gps_pings,
    MIN(event_timestamp) AS first_seen_timestamp,
    MAX(event_timestamp) AS last_seen_timestamp,
    COUNT(DISTINCT ST_ASWKT(location)) AS distinct_observed_locations

FROM {{ ref('stg_gps_pings') }}

GROUP BY device_id
