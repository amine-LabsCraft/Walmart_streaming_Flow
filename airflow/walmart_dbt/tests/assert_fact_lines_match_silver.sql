-- Line-by-line reconciliation with order_items_t. It reports a missing, extra
-- or duplicated line, a line attached to another order, and a changed key,
-- status, purchase date or quantity. An equal order total hides none of them.
--
-- Scope: lines whose order exists in orders_t. A line without its order cannot
-- be joined in obt_b; the relationships test of order_items_t reports it.
WITH expected AS (
    SELECT
        items.order_item_id,
        items.order_id,
        items.product_id,
        orders.customer_id,
        orders.store_id,
        orders.employee_id,
        orders.order_timestamp,
        orders.payment_method,
        orders.order_status,
        items.quantity,
        items.unit_price
    FROM {{ ref('order_items_t') }} AS items
    JOIN {{ ref('orders_t') }} AS orders
        ON orders.order_id = items.order_id
),

actual AS (
    SELECT
        fact.*,
        profile.payment_method,
        profile.order_status,
        COUNT(*) OVER (PARTITION BY fact.order_item_id) AS copies
    FROM {{ ref('fact_orders') }} AS fact
    LEFT JOIN {{ ref('dim_order_profile') }} AS profile
        ON profile.order_profile_key = fact.order_profile_key
),

compared AS (
    SELECT
        COALESCE(expected.order_item_id, actual.order_item_id) AS order_item_id,
        expected.order_id AS expected_order_id,
        actual.order_id AS fact_order_id,
        CASE
            WHEN actual.copies IS NULL THEN 'line missing from Gold'
            WHEN actual.order_item_id IS NULL THEN 'NULL line key'
            WHEN expected.order_item_id IS NULL THEN 'line unknown in Silver'
            WHEN actual.copies > 1 THEN 'duplicated line'
            WHEN NOT (actual.order_id <=> expected.order_id) THEN 'line attached to another order'
            WHEN NOT (actual.product_id <=> expected.product_id)
              OR NOT (actual.customer_id <=> expected.customer_id)
              OR NOT (actual.store_id <=> expected.store_id)
              OR NOT (actual.employee_id <=> expected.employee_id)
                THEN 'different dimension key'
            WHEN NOT (actual.payment_method <=> expected.payment_method)
              OR NOT (actual.order_status <=> expected.order_status)
                THEN 'different payment or status'
            WHEN NOT (actual.order_timestamp <=> expected.order_timestamp)
              OR NOT (actual.date_key <=> CAST(date_format(expected.order_timestamp, 'yyyyMMdd') AS INT))
              OR NOT (actual.time_key <=> HOUR(expected.order_timestamp))
                THEN 'different purchase date'
            WHEN NOT (actual.quantity <=> expected.quantity)
              OR NOT (actual.unit_price <=> expected.unit_price)
                THEN 'different quantity or price'
        END AS anomaly
    FROM expected
    FULL OUTER JOIN actual
        ON actual.order_item_id = expected.order_item_id
)

SELECT order_item_id, expected_order_id, fact_order_id, anomaly
FROM compared
WHERE anomaly IS NOT NULL
