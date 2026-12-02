
{{ config(materialized='table') }}

WITH device_store_counts AS (

    SELECT
        device_id,
        COUNT(DISTINCT store_id) AS total_stores_visited,
        SUM(gps_ping_count) AS total_gps_pings,
        MIN(first_visit_timestamp) AS first_visit_timestamp,
        MAX(last_visit_timestamp) AS last_visit_timestamp

    FROM {{ ref('fct_device_store_visits') }}

    GROUP BY device_id

)

SELECT
    device_id,
    total_stores_visited,
    total_gps_pings,
    first_visit_timestamp,
    last_visit_timestamp,

    CASE
        WHEN total_stores_visited > 1 THEN 'Multi-store'
        WHEN total_stores_visited = 1 THEN 'Single-store'
        ELSE 'Unknown'
    END AS device_category

FROM device_store_counts
