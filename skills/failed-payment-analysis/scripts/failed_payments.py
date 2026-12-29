#!/usr/bin/env python3
"""Recovery figures from a CSV of invoices that failed at least once. Standard library only.

Example:
  python failed_payments.py invoices.csv --as-of 2026-12-29 --window 30
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
from statistics import median

LOST = {"void", "voided", "uncollectible", "canceled", "cancelled", "lost"}
SMALL = 20


def day(value):
    value = (value or "").strip()
    return date.fromisoformat(value[:10]) if value else None


def money(value, cents):
    amount = Decimal((value or "").strip().replace(",", "").lstrip("$€£"))
    if not amount.is_finite() or amount < 0:
        raise InvalidOperation
    return amount / 100 if cents else amount


def summary(rows, as_of, window):
    count = defaultdict(int)
    total = defaultdict(Decimal)
    for r in rows:
        count[r["outcome"]] += 1
        total[r["outcome"]] += r["amount"]
    mature = [r for r in rows if (as_of - r["failed"]).days >= window]
    won = [r for r in mature if r["outcome"] == "recovered"]
    days = [(r["paid"] - r["failed"]).days for r in rows if r["outcome"] == "recovered"]
    due = sum((r["amount"] for r in mature), Decimal(0))
    return {
        "failed": len(rows),
        "failed_amount": str(sum((r["amount"] for r in rows), Decimal(0))),
        **{k: {"invoices": count[k], "amount": str(total[k])} for k in ("recovered", "open", "lost")},
        "mature_invoices": len(mature),
        "recovery_rate": round(len(won) / len(mature), 4) if mature else None,
        "recovery_rate_by_amount": round(float(sum((r["amount"] for r in won), Decimal(0)) / due), 4) if due else None,
        "median_days_to_recover": median(days) if days else None,
        "too_small_to_compare": len(mature) < SMALL,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--as-of", required=True, help="date of the export, YYYY-MM-DD")
    p.add_argument("--window", type=int, default=30, help="days before a failed payment counts as mature")
    p.add_argument("--cents", action="store_true", help="amounts are in the smallest currency unit")
    names = {"invoice": "invoice_id", "customer": "customer_id", "amount": "amount", "currency": "currency",
             "failed": "failed_at", "paid": "paid_at", "status": "status", "code": "decline_code"}
    for flag, default in names.items():
        p.add_argument("--" + flag, default=default, help=f"column name (default {default})")
    a = p.parse_args()
    as_of = day(a.as_of)

    with open(a.file, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = [getattr(a, k) for k in ("invoice", "amount", "failed", "paid") if getattr(a, k) not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"Missing columns: {', '.join(missing)}. Found: {', '.join(reader.fieldnames or [])}")
        raw = list(reader)

    invoices, skipped = {}, defaultdict(int)
    for r in raw:
        try:
            failed, paid = day(r[a.failed]), day(r[a.paid])
            amount = money(r[a.amount], a.cents)
        except (ValueError, InvalidOperation):
            skipped["unreadable date or amount"] += 1
            continue
        key = (r[a.invoice] or "").strip()
        if not key:
            skipped["no invoice ID"] += 1
            continue
        if not failed:
            skipped["never failed"] += 1
            continue
        if failed > as_of:
            skipped["failed after the as-of date"] += 1
            continue
        if paid and paid < failed:
            skipped["paid before it failed"] += 1
            continue
        if paid and paid > as_of:
            paid = None
        old = invoices.get(key)
        if old:  # several rows for one invoice: keep the first failure and any payment
            skipped["extra rows for the same invoice"] += 1
            old["failed"] = min(old["failed"], failed)
            old["paid"] = old["paid"] or paid
            old["status"] = (r.get(a.status) or old["status"]).strip().lower()
            continue
        invoices[key] = {"invoice": key, "customer": (r.get(a.customer) or "").strip(), "amount": amount, "failed": failed, "paid": paid,
                         "currency": (r.get(a.currency) or "unknown").strip().upper(), "status": (r.get(a.status) or "").strip().lower(),
                         "code": (r.get(a.code) or "").strip() or "no code"}

    groups = defaultdict(list)
    for r in invoices.values():
        r["outcome"] = "recovered" if r["paid"] else "lost" if r["status"] in LOST else "open"
        groups[r["currency"]].append(r)

    out = {"as_of": str(as_of), "window_days": a.window, "rows_read": len(raw), "skipped": dict(skipped), "currencies": {}}
    for currency, rows in sorted(groups.items()):
        codes = defaultdict(list)
        for r in rows:
            codes[r["code"]].append(r)
        still = sorted((r for r in rows if r["outcome"] == "open"), key=lambda r: (-r["amount"], r["failed"]))
        out["currencies"][currency] = {
            **summary(rows, as_of, a.window),
            "by_code": {c: summary(x, as_of, a.window) for c, x in sorted(codes.items(), key=lambda i: -len(i[1]))},
            "contact_first": [{"invoice": r["invoice"], "customer": r["customer"], "amount": str(r["amount"]), "days_open": (as_of - r["failed"]).days,
                               "code": r["code"], "past_window": (as_of - r["failed"]).days >= a.window} for r in still[:10]],
        }
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
