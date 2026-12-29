#!/usr/bin/env python3
"""Monthly MRR movements, GRR and NRR from customer_id, month, mrr rows. Standard library only; prints JSON.

Example:
  python mrr_movement.py mrr.csv
"""
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation


def following(month):
    y, m = map(int, month.split("-"))
    return f"{y + m // 12}-{m % 12 + 1:02d}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--id", default="customer_id")
    p.add_argument("--month", default="month")
    p.add_argument("--mrr", default="mrr")
    a = p.parse_args()

    data = defaultdict(lambda: defaultdict(Decimal))
    with open(a.file, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in (a.id, a.month, a.mrr) if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"Missing columns: {', '.join(missing)}. Found: {', '.join(reader.fieldnames or [])}")
        for n, r in enumerate(reader, 2):
            month, who = (r[a.month] or "").strip()[:7], (r[a.id] or "").strip()
            try:
                value = Decimal((r[a.mrr] or "0").strip().replace(",", "").lstrip("$€£") or "0")
            except InvalidOperation:
                sys.exit(f"Row {n}: {r[a.mrr]!r} isn't a number.")
            if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", month) or not who:
                sys.exit(f"Row {n}: needs a customer ID and a month like 2026-11.")
            if not value.is_finite() or value < 0:
                sys.exit(f"Row {n}: MRR can't be negative.")
            data[month][who] += value  # several plans for one customer add up

    months = sorted(data)
    if len(months) < 2:
        sys.exit("At least two months are needed.")
    for x, y in zip(months, months[1:]):
        if following(x) != y:
            sys.exit(f"No rows between {x} and {y}. Add the missing months, or every customer looks churned.")

    ever = {w for w, v in data[months[0]].items() if v}
    out = []
    for x, y in zip(months, months[1:]):
        before, after = data[x], data[y]
        moves = {k: Decimal(0) for k in ("new", "returning", "expansion", "contraction", "churned")}
        changes, lost = [], 0
        for who in set(before) | set(after):
            b, c = before.get(who, Decimal(0)), after.get(who, Decimal(0))
            if b == c:
                continue
            kind = ("returning" if who in ever else "new") if not b else "churned" if not c else "expansion" if c > b else "contraction"
            lost += kind == "churned"
            moves[kind] += abs(c - b)
            changes.append({"customer": who, "movement": kind, "amount": str(c - b)})
        opening, closing = sum(before.values(), Decimal(0)), sum(after.values(), Decimal(0))
        assert opening + moves["new"] + moves["returning"] + moves["expansion"] - moves["contraction"] - moves["churned"] == closing
        kept = opening - moves["contraction"] - moves["churned"]
        out.append({"month": y, "opening": str(opening), **{k: str(v) for k, v in moves.items()}, "closing": str(closing),
                    "grr": round(float(kept / opening), 4) if opening else None,
                    "nrr": round(float((kept + moves["expansion"]) / opening), 4) if opening else None,
                    "customers_at_start": sum(1 for v in before.values() if v), "customers_lost": lost,
                    "largest_changes": sorted(changes, key=lambda i: (-abs(Decimal(i["amount"])), i["customer"]))[:5]})
        ever |= {w for w, v in after.items() if v}
    print(json.dumps({"note": "Rates are monthly. Customers who paid before the first month in the file count as new if they return.", "months": out}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
