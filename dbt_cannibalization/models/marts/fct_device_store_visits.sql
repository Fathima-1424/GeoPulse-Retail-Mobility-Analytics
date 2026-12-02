
{{ config(materialized='table') }}

SELECT
    gps.device_id,
    store.store_id,
    store.store_name,
    TO_DATE(gps.event_timestamp) AS visit_date,

    COUNT(*) AS gps_ping_count,

    MIN(gps.event_timestamp) AS first_visit_timestamp,
    MAX(gps.event_timestamp) AS last_visit_timestamp,

    MIN(
        ST_DISTANCE(
            gps.location,
            ST_MAKEPOINT(store.longitude, store.latitude)
        )
    ) AS minimum_distance_meters

FROM {{ ref('stg_gps_pings') }} AS gps

INNER JOIN {{ ref('dim_store') }} AS store
    ON ST_DISTANCE(
        gps.location,
        ST_MAKEPOINT(store.longitude, store.latitude)
    ) <= store.geofence_radius_meters

WHERE gps.location IS NOT NULL

GROUP BY
    gps.device_id,
    store.store_id,
    store.store_name,
    TO_DATE(gps.event_timestamp)
