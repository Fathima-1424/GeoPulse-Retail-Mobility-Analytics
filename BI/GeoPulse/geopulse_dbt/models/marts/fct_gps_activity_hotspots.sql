
{{ config(materialized = 'table') }}

WITH gps_points AS (
    SELECT
        DEVICE_ID,
        LATITUDE,
        LONGITUDE,
        EVENT_TIMESTAMP,
        SPEED_KMH,

        ROUND(LATITUDE, 3) AS GRID_LATITUDE,
        ROUND(LONGITUDE, 3) AS GRID_LONGITUDE

    FROM {{ ref('fct_gps_movement_map') }}

    WHERE LATITUDE IS NOT NULL
      AND LONGITUDE IS NOT NULL
),

location_activity AS (
    SELECT
        GRID_LATITUDE,
        GRID_LONGITUDE,

        COUNT(*) AS GPS_RECORD_COUNT,

        COUNT(DISTINCT DEVICE_ID) AS ACTIVE_DEVICE_COUNT,

        ROUND(AVG(SPEED_KMH), 2) AS AVG_SPEED_KMH,

        ROUND(MAX(SPEED_KMH), 2) AS MAX_SPEED_KMH,

        MIN(EVENT_TIMESTAMP) AS FIRST_ACTIVITY_TIMESTAMP,

        MAX(EVENT_TIMESTAMP) AS LAST_ACTIVITY_TIMESTAMP

    FROM gps_points

    GROUP BY
        GRID_LATITUDE,
        GRID_LONGITUDE
),

ranked_hotspots AS (
    SELECT
        *,

        RANK() OVER (
            ORDER BY GPS_RECORD_COUNT DESC
        ) AS ACTIVITY_RANK

    FROM location_activity
)

SELECT *
FROM ranked_hotspots
