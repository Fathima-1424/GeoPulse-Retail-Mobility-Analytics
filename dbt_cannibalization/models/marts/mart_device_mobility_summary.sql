{{ config(materialized='table') }}

SELECT
    device_id,
    total_gps_pings,
    first_seen_timestamp,
    last_seen_timestamp,
    distinct_observed_locations,
    DATEDIFF(
        'minute',
        first_seen_timestamp,
        last_seen_timestamp
    ) AS active_duration_minutes,
    CASE
        WHEN distinct_observed_locations > 1 THEN 'Multi-location'
        WHEN distinct_observed_locations = 1 THEN 'Single-location'
        ELSE 'Unknown'
    END AS mobility_category
FROM {{ ref('int_unique_devices') }}