
{{ config(materialized='table') }}

WITH device_store AS (

    SELECT DISTINCT
        device_id,
        store_id
    FROM {{ ref('fct_device_store_visits') }}

),

store_pairs AS (

    SELECT
        a.store_id AS store_a_id,
        b.store_id AS store_b_id,
        COUNT(DISTINCT a.device_id) AS shared_visitors

    FROM device_store a

    INNER JOIN device_store b
        ON a.device_id = b.device_id
       AND a.store_id < b.store_id

    GROUP BY
        a.store_id,
        b.store_id

),

store_counts AS (

    SELECT
        store_id,
        COUNT(DISTINCT device_id) AS unique_visitors
    FROM device_store
    GROUP BY store_id

)

SELECT
    p.store_a_id,
    p.store_b_id,
    a.unique_visitors AS store_a_unique_visitors,
    b.unique_visitors AS store_b_unique_visitors,
    p.shared_visitors,

    a.unique_visitors
        + b.unique_visitors
        - p.shared_visitors AS combined_unique_visitors,

    ROUND(
        p.shared_visitors * 1.0 /
        NULLIF(
            a.unique_visitors
            + b.unique_visitors
            - p.shared_visitors,
            0
        ),
        4
    ) AS jaccard_similarity

FROM store_pairs p

INNER JOIN store_counts a
    ON p.store_a_id = a.store_id

INNER JOIN store_counts b
    ON p.store_b_id = b.store_id
