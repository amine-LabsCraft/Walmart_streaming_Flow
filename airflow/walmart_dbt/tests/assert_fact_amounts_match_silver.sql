-- Gross, net and returned amounts of every line, recomputed from the Silver
-- lines, statuses and activity flags. Nothing here reads dim_order_profile or
-- another Gold measure, so an error in Gold cannot validate itself.
--
--   gross    : every line, whatever the status
--   net      : Completed order, with the order and the line both active
--   returned : Returned order, every line (as in fact_orders, the activity
--              flags do not apply)
--
-- Gold copies these amounts without computing them: the comparison is exact.
-- The one-cent tolerance stays where a sum meets a header total
-- (assert_fact_order_totals).
WITH expected AS (
    SELECT
        items.order_item_id,
        items.order_id,
        items.line_amount AS gross_amount,
        CASE
            WHEN orders.order_status = 'Completed'
             AND orders.is_active = 'Y'
             AND items.is_active = 'Y'
            THEN items.line_amount
            ELSE 0
        END AS net_amount,
        CASE WHEN orders.order_status = 'Returned' THEN items.line_amount ELSE 0 END AS returned_amount
    FROM {{ ref('order_items_t') }} AS items
    JOIN {{ ref('orders_t') }} AS orders
        ON orders.order_id = items.order_id
),

-- One row per line: a duplicated line shows up as a doubled amount.
actual AS (
    SELECT
        order_item_id,
        MIN(order_id) AS order_id,
        SUM(sales_amount) AS gross_amount,
        SUM(net_sales_amount) AS net_amount,
        SUM(returned_amount) AS returned_amount
    FROM {{ ref('fact_orders') }}
    GROUP BY order_item_id
)

SELECT
    COALESCE(expected.order_id, actual.order_id) AS order_id,
    COALESCE(expected.order_item_id, actual.order_item_id) AS order_item_id,
    expected.gross_amount AS expected_gross,
    actual.gross_amount AS fact_gross,
    expected.net_amount AS expected_net,
    actual.net_amount AS fact_net,
    expected.returned_amount AS expected_returned,
    actual.returned_amount AS fact_returned
FROM expected
FULL OUTER JOIN actual
    ON actual.order_item_id = expected.order_item_id
WHERE NOT (actual.gross_amount <=> expected.gross_amount)
   OR NOT (actual.net_amount <=> expected.net_amount)
   OR NOT (actual.returned_amount <=> expected.returned_amount)
