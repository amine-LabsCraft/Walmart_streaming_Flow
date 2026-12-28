"""An invented network of 25 stores, and the expected figures of any selection.

The lines are drawn with a fixed seed: every status, both channels, inactive
orders and lines, then six copies of the 42 $ ticket, one per situation. They
go through the project's dbt SQL. ``expected`` recomputes the indicators in
plain Python from the source lines, without the SQL or the DAX.
"""

from __future__ import annotations

import csv
import datetime as dt
import random
from dataclasses import dataclass, replace
from decimal import Decimal
from pathlib import Path
from typing import Any, Iterable

START, PRIOR_START = dt.date(2026, 7, 13), dt.date(2026, 4, 13)
END = dt.date(2026, 10, 11)
LAST_ORDER = dt.datetime(2026, 10, 18, 7, 27)
CREATED = "2026-10-18 12:00:00"

STORES = {
    "Alberta": ["Calgary", "Edmonton", "Red Deer"],
    "Colombie-Britannique": ["Burnaby", "Kelowna", "Surrey"],
    "Manitoba": ["Brandon", "Winnipeg"],
    "Nouveau-Brunswick": ["Fredericton", "Moncton"],
    "Nouvelle-Écosse": ["Halifax", "Sydney"],
    "Ontario": ["Barrie", "Brampton", "Hamilton", "London", "Ottawa", "Toronto"],
    "Québec": ["Gatineau", "Laval", "Lévis", "Sherbrooke"],
    "Saskatchewan": ["Regina", "Saskatoon"],
    "Terre-Neuve-et-Labrador": ["Saint-Jean"],
}
CATEGORIES = {
    "Grocery": "Épicerie", "Home": "Maison et entretien", "Clothing": "Vêtements",
    "Electronics": "Électronique", "Sports": "Sports et plein air", "Toys": "Jouets",
}
BRANDS = {
    "Grocery": ["Great Value", "Produits frais", "Marque A"], "Home": ["Mainstays", "Marque B"],
    "Clothing": ["George", "Marque C"], "Electronics": ["onn.", "Marque D"],
    "Sports": ["Athletic Works", "Marque E"], "Toys": ["Adventure Force", "Marque F"],
}
CHANNELS = {True: "En ligne", False: "En magasin"}
TICKET_LINES = [(1, 2, "6.47"), (2, 1, "19.90"), (3, 1, "9.16")]  # product, quantity, price: 42 $
# order -> status, order active, first line active
TICKETS = {
    4201: ("Completed", "Y", "Y"), 4202: ("Returned", "Y", "Y"), 4203: ("Pending", "Y", "Y"),
    4204: ("Cancelled", "Y", "Y"), 4205: ("Completed", "N", "Y"), 4206: ("Completed", "Y", "N"),
}
CAMILLE = 9001
MONDAY = dt.datetime(2026, 10, 5, 14, 5)
INDICATORS = {
    "net": "CA net", "placed": "Commandes passées", "paid": "Commandes payées",
    "units": "Articles vendus", "basket": "Panier moyen", "returned": "Montant retourné",
    "rate": "Taux de retour en valeur", "buyers": "Clients acheteurs",
}


@dataclass(frozen=True)
class Line:
    order_item_id: int
    order_id: int
    customer_id: int
    store: str
    province: str
    category: str
    product_id: int
    brand: str
    when: dt.datetime
    payment: str
    status: str
    order_active: str
    line_active: str
    quantity: int
    price: Decimal

    @property
    def amount(self) -> Decimal:
        return self.quantity * self.price

    @property
    def channel(self) -> str:
        return CHANNELS[self.payment == "Online"]

    @property
    def sold(self) -> bool:
        return self.status == "Completed" and self.order_active == self.line_active == "Y"


@dataclass(frozen=True)
class Selection:
    """The same filters for the source lines, the Gold SQL and the report."""

    start: dt.date | None = None
    end: dt.date | None = None
    province: str | None = None
    store: str | None = None
    channel: str | None = None
    category: str | None = None
    orders: tuple[int, ...] = ()

    def keeps(self, line: Line) -> bool:
        return (
            (self.start is None or self.start <= line.when.date() <= self.end)
            and self.province in (None, line.province)
            and self.store in (None, line.store)
            and self.channel in (None, line.channel)
            and self.category in (None, line.category)
            and (not self.orders or line.order_id in self.orders)
        )

    def _columns(self) -> dict[str, str]:
        store = self.store and f"Walmart Supercentre {self.store}"
        columns = {
            "dim_store.store_province": self.province, "dim_store.store_name": store,
            "dim_order_profile.channel_label": self.channel, "dim_product.category_label": self.category,
        }
        return {name: value for name, value in columns.items() if value}

    def sql(self) -> str:
        parts = [f"{name} = '{value}'" for name, value in self._columns().items()]
        if self.start:
            parts.append(f"dim_date.date BETWEEN DATE '{self.start}' AND DATE '{self.end}'")
        if self.orders:
            parts.append(f"fact_orders.order_id IN ({', '.join(map(str, self.orders))})")
        return " AND ".join(parts) or "TRUE"

    def dax(self) -> list[str]:
        parts = [f'{name.replace(".", "[")}] = "{value}"' for name, value in self._columns().items()]
        if self.start:
            days = ", ".join(f"DATE ( {day.year}, {day.month}, {day.day} )" for day in (self.start, self.end))
            parts.append(f"DATESBETWEEN ( dim_date[date], {days} )")
        if self.orders:
            parts.append(f"fact_orders[order_id] IN {{ {', '.join(map(str, self.orders))} }}")
        return parts


def products() -> list[tuple[int, str, str, str, Decimal]]:
    """The three articles of the ticket, then 63 invented ones."""
    draw = random.Random(42)
    fixed = [(1, "Article 01", "Grocery", "Great Value", Decimal("6.47")),
             (2, "Article 02", "Home", "Mainstays", Decimal("19.90")),
             (3, "Article 03", "Grocery", "Great Value", Decimal("9.16"))]
    names = list(CATEGORIES)
    for number in range(4, 67):
        category = names[number % 6]
        price = Decimal(draw.randrange(199, 60000 if category == "Electronics" else 6000)) / 100
        fixed.append((number, f"Article {number:02}", category, draw.choice(BRANDS[category]), price))
    return fixed


def shop_lines(orders: int = 2400) -> list[Line]:
    draw = random.Random(2026)
    stores = [(city, province) for province, cities in STORES.items() for city in cities]
    catalogue = {number: (category, brand, price) for number, _, category, brand, price in products()}
    first, seconds = dt.datetime(2026, 3, 2, 7), int((LAST_ORDER - dt.datetime(2026, 3, 2, 7)).total_seconds())
    lines: list[Line] = []

    def add(order: int, customer: int, store: tuple[str, str], when: dt.datetime, payment: str,
            status: str, active: str, items: Iterable[tuple[int, int, Decimal, str]]) -> None:
        for product, quantity, price, line_active in items:
            category, brand, _ = catalogue[product]
            lines.append(Line(
                len(lines) + 1, order, customer, *store, CATEGORIES[category], product, brand, when,
                payment, status, active, line_active, quantity, price,
            ))

    for order in range(1, orders + 1):
        when = first + dt.timedelta(seconds=draw.randrange(seconds))
        when = when.replace(hour=draw.choice(range(7, 23)), microsecond=0)
        if when > LAST_ORDER:
            when = LAST_ORDER
        add(
            order, 1 + int(240 * draw.random() ** 1.6), draw.choice(stores), when,
            draw.choices(["Debit Card", "Credit Card", "Cash", "Gift Card", "Online"], [40, 25, 15, 8, 12])[0],
            draw.choices(["Completed", "Pending", "Cancelled", "Returned"], [84, 4, 6, 6])[0],
            draw.choices("YN", [97, 3])[0],
            [(product, draw.randint(1, 4), catalogue[product][2], draw.choices("YN", [96, 4])[0])
             for product in draw.sample(range(1, 67), draw.randint(1, 5))],
        )
    for order, (status, active, first_line) in TICKETS.items():
        add(order, CAMILLE, ("Laval", "Québec"), MONDAY, "Online", status, active, [
            (product, quantity, Decimal(price), first_line if product == 1 else "Y")
            for product, quantity, price in TICKET_LINES
        ])
    return lines


def return_order(lines: list[Line], order: int) -> list[Line]:
    """The same purchases, once the source has marked an order as returned."""
    return [replace(line, status="Returned") if line.order_id == order else line for line in lines]


def seed_shop(project: Any, lines: list[Line], folder: Path, registered: dict[int, str] | None = None) -> None:
    """Write the Bronze tables the project declares as sources.

    ``registered`` gives the registration time of some clients, who may never have bought.
    """
    registered = registered or {}
    cities = {city: number for number, city in enumerate(
        (city for group in STORES.values() for city in group), start=1)}
    provinces = {city: province for province, group in STORES.items() for city in group}
    stamps = {"created_timestamp": CREATED, "updated_timestamp": CREATED, "is_active": "Y"}
    place = {"city": "Laval", "province": "Québec", "country": "Canada"}
    orders: dict[int, dict[str, Any]] = {}
    for line in lines:
        order = orders.setdefault(line.order_id, {
            "order_id": line.order_id, "customer_id": line.customer_id, "store_id": cities[line.store],
            "order_timestamp": line.when, "payment_method": line.payment, "order_status": line.status,
            "total_amount": Decimal(0), **stamps, "is_active": line.order_active,
            # A cashier serves the store, a preparer the online orders.
            "employee_id": 2 * cities[line.store] - (line.payment != "Online"), "change_version": line.order_id,
        })
        order["total_amount"] += line.amount
    tables = {
        "customers": [{"customer_id": number, "first_name": "Client", "last_name": f"{number:04}",
                       "email": f"client{number}@example.invalid", "phone": "000", **place, **stamps,
                       "created_timestamp": registered.get(number, CREATED)}
                      for number in sorted({line.customer_id for line in lines} | registered.keys())],
        "stores": [{"store_id": number, "store_name": f"Walmart Supercentre {city}", "city": city,
                    "province": provinces[city], "country": "Canada", **stamps}
                   for city, number in cities.items()],
        "products": [{"product_id": number, "product_name": name, "category": category, "brand": brand,
                      "price": price, **stamps} for number, name, category, brand, price in products()],
        "employees": [{"employee_id": 2 * store - 1 + role, "store_id": store, "first_name": "Personne",
                       "last_name": f"{store:02}", "email": f"equipe{store}-{role}@example.invalid",
                       "job_title": title, "salary": Decimal(1), **stamps}
                      for store in cities.values()
                      for role, title in enumerate(("Caissière", "Préparateur de commandes en ligne"))],
        "orders": list(orders.values()),
        "order_items": [{"order_item_id": line.order_item_id, "order_id": line.order_id,
                         "product_id": line.product_id, "quantity": line.quantity, "unit_price": line.price,
                         "line_amount": line.amount, **stamps, "is_active": line.line_active,
                         "change_version": line.order_item_id} for line in lines],
    }
    amounts = {"total_amount": "DECIMAL(12,2)", "price": "DECIMAL(10,2)", "salary": "DECIMAL(10,2)",
               "unit_price": "DECIMAL(10,2)", "line_amount": "DECIMAL(12,2)", "phone": "VARCHAR",
               "last_name": "VARCHAR"}
    connection = project.engine.connection
    for (_, table), relation in project.sources.items():
        path, rows = folder / f"{table}.csv", tables[table]
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, rows[0])
            writer.writeheader()
            writer.writerows(rows)
        types = ", ".join(f"'{name}': '{kind}'" for name, kind in amounts.items() if name in rows[0])
        connection.execute(f"CREATE SCHEMA IF NOT EXISTS {relation.database}.{relation.schema}")
        connection.execute(
            f"CREATE OR REPLACE TABLE {relation} AS SELECT * FROM "
            f"read_csv('{path.as_posix()}', header = true, types = {{{types}}})"
        )


def expected(lines: Iterable[Line], selection: Selection = Selection()) -> dict[str, Any]:
    """The indicators of a selection. None: nothing to measure. 0: measured, and equal to zero."""
    chosen = [line for line in lines if selection.keeps(line)]
    sold = [line for line in chosen if line.sold]
    returned = [line for line in chosen if line.status == "Returned"]
    if not chosen:
        return dict.fromkeys(INDICATORS)
    net, back = sum(line.amount for line in sold), sum(line.amount for line in returned)
    paid = len({line.order_id for line in sold})
    return {
        "net": Decimal(net),
        "placed": len({line.order_id for line in chosen}),
        "paid": paid,
        "units": sum(line.quantity for line in sold),
        "basket": net / paid if paid else None,
        "returned": Decimal(back),
        "rate": back / (net + back) if net + back else None,
        "buyers": len({line.customer_id for line in sold}),
    }
