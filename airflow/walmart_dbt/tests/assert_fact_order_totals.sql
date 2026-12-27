-- Every order of orders_t must be in the fact table with the same gross total,
-- and the fact table must not hold any other order. Both sides have one row per
-- order before the join, so no amount is multiplied.
--
-- Scope: all orders, whatever their status or activity flag. obt_b and
-- fact_orders filter nothing, so nothing justifies a missing order.
WITH expected AS (
    SELECT order_id, total_amount, TRUE AS in_silver
    FROM {{ ref('orders_t') }}
),

actual AS (
    SELECT
        order_id,
        SUM(sales_amount) AS lines_amount,
        -- SUM ignores NULL: count them so they are not read as zero.
        COUNT(*) - COUNT(sales_amount) AS null_amounts,
        TRUE AS in_gold
    FROM {{ ref('fact_orders') }}
    GROUP BY order_id
),

compared AS (
    SELECT
        COALESCE(expected.order_id, actual.order_id) AS order_id,
        expected.total_amount,
        actual.lines_amount,
        CASE
            WHEN actual.in_gold IS NULL THEN 'order missing from Gold'
            WHEN expected.in_silver IS NULL THEN 'order unknown in Silver'
            WHEN expected.total_amount IS NULL OR actual.null_amounts > 0 THEN 'NULL amount'
            WHEN ABS(expected.total_amount - actual.lines_amount) > 0.01 THEN 'different total'
        END AS anomaly
    FROM expected
    FULL OUTER JOIN actual
        ON actual.order_id = expected.order_id
)

SELECT order_id, total_amount, lines_amount, anomaly
FROM compared
WHERE anomaly IS NOT NULL
