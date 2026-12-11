
{{ config(materialized='table') }}

SELECT
    observed_location,
    COUNT(DISTINCT device_id) AS unique_devices,
    SUM(total_gps_pings) AS total_gps_pings,
    ROUND(
        SUM(total_gps_pings) * 1.0
        / NULLIF(COUNT(DISTINCT device_id), 0),
        2
    ) AS avg_pings_per_device

FROM {{ ref('int_device_store_visits') }}

GROUP BY observed_location