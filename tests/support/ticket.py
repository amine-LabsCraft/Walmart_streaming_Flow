"""Reference data: Camille's 42 $ ticket and a control order.

Three lines of 12.94 $, 19.90 $ and 9.16 $ (the first one holds two units at
6.47 $), bought on Monday 2026-10-12 at 14:05, store local time. Everything
here is fictitious.
"""

from __future__ import annotations

from typing import Any

TICKET = 4201
CONTROL = 4202
NEW_ORDER = 4203
PURCHASE = "2026-10-12 14:05:00"
CREATED = "2026-10-12 18:05:00"  # technical UTC time
LATER = "2026-10-13 14:20:00"


def rows(
    status: str = "Completed",
    order_active: str = "Y",
    first_line_active: str = "Y",
    ticket_total: str = "42.00",
    next_hour: bool = False,
) -> dict[str, str]:
    """Bronze tables as Databricks SELECT statements.

    ``next_hour`` adds what the source writes before the following run: the
    ticket changes again and a new order appears.
    """
    now = f"TIMESTAMP '{CREATED}'"
    changed, version = (f"TIMESTAMP '{LATER}'", 5010) if next_hour else (now, 5001)
    lines = [
        (1, TICKET, 101, 2, "6.47", "12.94", first_line_active, 5002),
        (2, TICKET, 102, 1, "19.90", "19.90", "Y", 5003),
        (3, TICKET, 103, 1, "9.16", "9.16", "Y", 5004),
        (4, CONTROL, 102, 1, "19.90", "19.90", "Y", 5006),
        (5, CONTROL, 103, 1, "9.16", "9.16", "Y", 5007),
    ]
    if next_hour:
        lines.append((6, NEW_ORDER, 103, 2, "9.16", "18.32", "Y", 5012))
    new_order = f""",
            ({NEW_ORDER}, 523, 3, TIMESTAMP '2026-10-13 09:30:00', 'Cash', 'Completed',
             CAST(18.32 AS DECIMAL(12,2)), {changed}, {changed}, 'Y', 32, 5011)""" if next_hour else ""
    return {
        "customers": f"""SELECT * FROM VALUES
            (CAST(522 AS BIGINT), 'Camille', 'Exemple', 'camille@example.invalid', '000', 'Laval', 'Québec', 'Canada', {now}, {now}, 'Y'),
            (523, 'Client', 'Temoin', 'temoin@example.invalid', '000', 'Laval', 'Québec', 'Canada', {now}, {now}, 'Y')
            AS t(customer_id, first_name, last_name, email, phone, city, province, country,
                 created_timestamp, updated_timestamp, is_active)""",
        "stores": f"""SELECT * FROM VALUES
            (CAST(3 AS BIGINT), 'Walmart Supercentre Laval', 'Laval', 'Québec', 'Canada', {now}, {now}, 'Y')
            AS t(store_id, store_name, city, province, country, created_timestamp, updated_timestamp, is_active)""",
        "products": f"""SELECT * FROM VALUES
            (CAST(101 AS BIGINT), 'Article 01', 'Grocery', 'Great Value', CAST(6.47 AS DECIMAL(10,2)), {now}, {now}, 'Y'),
            (102, 'Article 02', 'Home', 'Mainstays', CAST(19.90 AS DECIMAL(10,2)), {now}, {now}, 'Y'),
            (103, 'Article 03', 'Grocery', 'Great Value', CAST(9.16 AS DECIMAL(10,2)), {now}, {now}, 'Y')
            AS t(product_id, product_name, category, brand, price, created_timestamp, updated_timestamp, is_active)""",
        "employees": f"""SELECT * FROM VALUES
            (CAST(31 AS BIGINT), CAST(3 AS BIGINT), 'Preparateur', 'Exemple', 'p@example.invalid',
             'Préparateur de commandes en ligne', CAST(36000 AS DECIMAL(10,2)), {now}, {now}, 'Y'),
            (32, 3, 'Caisse', 'Exemple', 'c@example.invalid', 'Caissière', CAST(33000 AS DECIMAL(10,2)), {now}, {now}, 'Y')
            AS t(employee_id, store_id, first_name, last_name, email, job_title, salary,
                 created_timestamp, updated_timestamp, is_active)""",
        "orders": f"""SELECT * FROM VALUES
            (CAST({TICKET} AS BIGINT), CAST(522 AS BIGINT), CAST(3 AS BIGINT), TIMESTAMP '{PURCHASE}', 'Online', '{status}',
             CAST({ticket_total} AS DECIMAL(12,2)), {now}, {changed}, '{order_active}', CAST(31 AS BIGINT), CAST({version} AS BIGINT)),
            ({CONTROL}, 523, 3, TIMESTAMP '2026-10-12 15:10:00', 'Cash', 'Completed',
             CAST(29.06 AS DECIMAL(12,2)), {now}, {now}, 'Y', 32, 5005){new_order}
            AS t(order_id, customer_id, store_id, order_timestamp, payment_method, order_status,
                 total_amount, created_timestamp, updated_timestamp, is_active, employee_id, change_version)""",
        "order_items": "SELECT * FROM VALUES " + ", ".join(
            f"(CAST({line} AS BIGINT), CAST({order} AS BIGINT), CAST({product} AS BIGINT), {quantity}, "
            f"CAST({price} AS DECIMAL(10,2)), CAST({amount} AS DECIMAL(12,2)), {now}, {now}, '{active}', "
            f"CAST({version} AS BIGINT))"
            for line, order, product, quantity, price, amount, active, version in lines
        ) + """ AS t(order_item_id, order_id, product_id, quantity, unit_price, line_amount,
                 created_timestamp, updated_timestamp, is_active, change_version)""",
    }


def seed(project: Any, **case: Any) -> None:
    """Write the Bronze tables the project declares as sources."""
    tables = rows(**case)
    for (_, table), relation in project.sources.items():
        project.engine.create_table(relation, tables[table])
