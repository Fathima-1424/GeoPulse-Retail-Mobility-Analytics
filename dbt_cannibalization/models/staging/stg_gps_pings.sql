{{ config(materialized='view') }}

SELECT
    TRIM(DEVICE_ID) AS device_id,
    LATITUDE AS latitude,
    LONGITUDE AS longitude,
    EVENT_TIMESTAMP AS event_timestamp,
    LOCATION AS location,
    LOADED_AT AS loaded_at

FROM {{ source('geopulse_raw', 'gps_pings') }}

WHERE DEVICE_ID IS NOT NULL
  AND LATITUDE IS NOT NULL
  AND LONGITUDE IS NOT NULL
  AND EVENT_TIMESTAMP IS NOT NULL
