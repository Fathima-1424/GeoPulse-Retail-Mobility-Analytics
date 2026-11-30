
{{ config(materialized = 'table') }}

WITH device_rankings AS (
    SELECT
        DEVICE_ID,
        MOBILITY_SEGMENT,
        TOTAL_DISTANCE_KM,
        AVG_SPEED_KMH,
        MAX_SPEED_KMH,
        TOTAL_GPS_PINGS,

        -- Overall distance rankings
        RANK() OVER (
            ORDER BY TOTAL_DISTANCE_KM DESC
        ) AS DISTANCE_RANK,

        DENSE_RANK() OVER (
            ORDER BY TOTAL_DISTANCE_KM DESC
        ) AS DENSE_DISTANCE_RANK,

        ROW_NUMBER() OVER (
            ORDER BY TOTAL_DISTANCE_KM DESC, DEVICE_ID
        ) AS DISTANCE_ROW_NUMBER,

        -- Ranking within each mobility segment
        RANK() OVER (
            PARTITION BY MOBILITY_SEGMENT
            ORDER BY TOTAL_DISTANCE_KM DESC
        ) AS SEGMENT_DISTANCE_RANK,

        -- Speed rankings
        RANK() OVER (
            ORDER BY AVG_SPEED_KMH DESC
        ) AS AVG_SPEED_RANK,

        RANK() OVER (
            ORDER BY MAX_SPEED_KMH DESC
        ) AS MAX_SPEED_RANK,

        -- Relative distance ranking
        PERCENT_RANK() OVER (
            ORDER BY TOTAL_DISTANCE_KM
        ) AS DISTANCE_PERCENT_RANK

    FROM {{ ref('fct_device_mobility_segments') }}
)

SELECT *
FROM device_rankings
