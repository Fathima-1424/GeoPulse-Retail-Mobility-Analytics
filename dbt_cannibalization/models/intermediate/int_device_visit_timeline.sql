
{{ config(materialized='table') }}

SELECT
    device_id,
    ST_ASWKT(location) AS observed_location,
    event_timestamp,

    ROW_NUMBER() OVER (
        PARTITION BY device_id
        ORDER BY event_timestamp
    ) AS event_sequence,

    LAG(event_timestamp) OVER (
        PARTITION BY device_id
        ORDER BY event_timestamp
    ) AS previous_event_timestamp

FROM {{ ref('stg_gps_pings') }}

WHERE location IS NOT NULL
