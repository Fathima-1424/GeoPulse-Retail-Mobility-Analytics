{{ config(materialized='table') }}

SELECT
    mobility_category,
    COUNT(DISTINCT device_id) AS total_devices,
    SUM(total_gps_pings) AS total_gps_pings,

    ROUND(
        AVG(active_duration_minutes),
        2
    ) AS avg_active_duration_minutes,

    ROUND(
        AVG(distinct_observed_locations),
        2
    ) AS avg_observed_locations

FROM {{ ref('mart_device_mobility_summary') }}

GROUP BY mobility_category