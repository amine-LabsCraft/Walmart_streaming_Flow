"""Defects injected one at a time into a valid Gold fact table.

A defect rewrites the whole table with a SELECT, so the same definition runs on
every engine.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from support.ticket import CONTROL, TICKET

Change = tuple[str, dict[str, str]]


@dataclass(frozen=True)
class Defect:
    remove: str | None = None           # rows to drop
    change: Change | None = None        # rows to alter, {column: expression}
    add: Change | None = None           # rows to copy, with altered columns
    keys: tuple[int, ...] = field(default=())


def _line(number: int) -> str:
    return f"order_item_id = {number}"


ORDER = f"order_id = {TICKET}"

DEFECTS: dict[str, Defect] = {
    "commande entierement disparue": Defect(remove=ORDER),
    "commande orpheline": Defect(add=(_line(2), {"order_id": "9999", "order_item_id": "900"})),
    "ligne manquante": Defect(remove=_line(2)),
    "doublon": Defect(add=(_line(3), {})),
    "substitution a total egal": Defect(change=(_line(2), {"order_item_id": "902"})),
    "lignes echangees entre deux tickets": Defect(change=(
        "order_item_id IN (2, 4)",
        {"order_id": f"CASE order_item_id WHEN 2 THEN {CONTROL} ELSE {TICKET} END"},
    )),
    "montant brut NULL": Defect(change=(_line(3), {"sales_amount": "NULL"})),
    "tous les montants bruts NULL": Defect(change=(ORDER, {"sales_amount": "NULL"})),
    "identifiant de ligne NULL": Defect(change=(_line(3), {"order_item_id": "NULL"})),
    "faux net": Defect(change=(_line(1), {"net_sales_amount": "0"})),
    "faux retour": Defect(change=(_line(1), {"returned_amount": "sales_amount"})),
    "net compense entre deux lignes": Defect(change=(
        "order_item_id IN (1, 2)",
        {"net_sales_amount": "CASE order_item_id WHEN 1 THEN 19.90 ELSE 12.94 END"},
    )),
    "date d'achat deplacee": Defect(change=(ORDER, {"date_key": "20261013"})),
    "statut different de la source": Defect(change=(ORDER, {"order_profile_key": "54"})),
    "quantite modifiee": Defect(change=(_line(1), {"quantity": "1"})),
    "table de faits vide": Defect(remove="TRUE"),
}


def inject(engine: Any, valid: Any, target: Any, defect: Defect) -> None:
    """Rebuild ``target`` from ``valid`` with one defect."""
    columns = list(engine.query(f"SELECT * FROM {valid} LIMIT 1")[0])

    def altered(changes: dict[str, str], where: str) -> str:
        return ", ".join(
            f"CASE WHEN {where} THEN {changes[name]} ELSE {name} END AS {name}"
            if name in changes else name
            for name in columns
        )

    where, changes = defect.change or ("FALSE", {})
    statement = f"SELECT {altered(changes, where)} FROM {valid}"
    if defect.remove:
        statement += f" WHERE NOT ({defect.remove})"
    if defect.add:
        where, changes = defect.add
        statement += f" UNION ALL SELECT {altered(changes, where)} FROM {valid} WHERE {where}"
    engine.create_table(target, statement)
