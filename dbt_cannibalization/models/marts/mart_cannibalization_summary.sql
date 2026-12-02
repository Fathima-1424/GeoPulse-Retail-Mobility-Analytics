
{{ config(materialized='table') }}

WITH total_devices AS (

    SELECT COUNT(DISTINCT device_id) AS total_unique_devices
    FROM {{ ref('dim_device') }}

),

device_categories AS (

    SELECT
        COUNT(DISTINCT CASE
            WHEN device_category = 'Single-store' THEN device_id
        END) AS single_store_devices,

        COUNT(DISTINCT CASE
            WHEN device_category = 'Multi-store' THEN device_id
        END) AS multi_store_devices

    FROM {{ ref('mart_multi_store_devices') }}

)

SELECT
    t.total_unique_devices,
    c.single_store_devices,
    c.multi_store_devices,

    t.total_unique_devices
        - c.single_store_devices
        - c.multi_store_devices AS unclassified_devices,

    ROUND(
        100.0 * c.single_store_devices
        / NULLIF(t.total_unique_devices, 0), 2
    ) AS single_store_percentage,

    ROUND(
        100.0 * c.multi_store_devices
        / NULLIF(t.total_unique_devices, 0), 2
    ) AS multi_store_percentage

FROM total_devices t
CROSS JOIN device_categories c
