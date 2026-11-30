
{{ config(materialized='table') }}

SELECT
    device_id,
    COUNT(DISTINCT observed_location) AS unique_location_count,
    SUM(total_gps_pings) AS total_gps_pings,

    CASE
        WHEN COUNT(DISTINCT observed_location) > 1
            THEN 'Multi-location'
        WHEN COUNT(DISTINCT observed_location) = 1
            THEN 'Single-location'
        ELSE 'Unknown'
    END AS device_category

FROM {{ ref('int_device_store_visits') }}

GROUP BY device_id
