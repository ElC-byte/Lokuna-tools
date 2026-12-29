#!/usr/bin/env python3
"""Churn metrics from a customer CSV. Standard library only; reads one file and prints JSON.

Example:
  python churn_metrics.py data.csv --start 2026-10-01 --end 2026-11-01 --by plan
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

SMALL = 20


def parse_date(value):
    value = (value or "").strip()
    return date.fromisoformat(value[:10]) if value else None


def parse_money(value):
    value = (value or "").strip().replace(",", "").lstrip("$€£")
    if not value:
        return None
    try:
        amount = Decimal(value)
    except InvalidOperation:
        return None
    return amount if amount.is_finite() and amount >= 0 else None


def rate(part, whole):
    return round(float(Decimal(part) / Decimal(whole)), 6) if whole else None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--start", required=True, help="first day of the period, YYYY-MM-DD")
    p.add_argument("--end", required=True, help="day after the period ends, YYYY-MM-DD")
    p.add_argument("--by", action="append", default=[], help="segment column; repeat for more")
    p.add_argument("--id", default="customer_id")
    p.add_argument("--started", default="started_at")
    p.add_argument("--cancelled", default="cancelled_at")
    p.add_argument("--mrr-start", default="mrr_start")
    p.add_argument("--mrr-end", default="mrr_end")
    a = p.parse_args()

    try:
        start, end = parse_date(a.start), parse_date(a.end)
    except ValueError:
        sys.exit("Dates must look like 2026-10-01.")
    if not start or not end or start >= end:
        sys.exit("--start must be earlier than --end.")

    try:
        with open(a.file, newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            columns, rows = reader.fieldnames or [], list(reader)
    except (OSError, UnicodeDecodeError, csv.Error) as error:
        sys.exit(f"Could not read the file: {error}")
    missing = [c for c in [a.id, a.started, a.cancelled, *a.by] if c not in columns]
    if missing:
        sys.exit(f"Missing columns: {', '.join(missing)}. Found: {', '.join(columns)}")

    skipped, seen, cohort = defaultdict(int), set(), []
    for row in rows:
        cid = (row[a.id] or "").strip()
        if not cid:
            skipped["no customer ID"] += 1
            continue
        if cid in seen:
            skipped["duplicate customer ID"] += 1
            continue
        try:
            began, left = parse_date(row[a.started]), parse_date(row[a.cancelled])
        except ValueError:
            skipped["unreadable date"] += 1
            continue
        if not began:
            skipped["no start date"] += 1
            continue
        if left and left < began:
            skipped["cancelled before it started"] += 1
            continue
        seen.add(cid)
        if began < start and (left is None or left >= start):
            cohort.append((row, left is not None and left < end))

    lost = sum(1 for _, gone in cohort if gone)
    out = {
        "period": {"from": a.start, "up_to_not_including": a.end},
        "cohort": "customers who started before the period and were active when it began",
        "rows_in_file": len(rows),
        "rows_left_out": dict(skipped),
        "customers_at_start": len(cohort),
        "customers_lost": lost,
        "customer_churn_rate": rate(lost, len(cohort)),
        "warnings": [],
    }
    if not cohort:
        out["warnings"].append("No customers were active at the start, so rates are undefined.")
    elif len(cohort) < SMALL:
        out["warnings"].append(f"Only {len(cohort)} customers at the start. One customer moves the rate a lot.")

    if a.mrr_start in columns and cohort:
        priced = [(parse_money(r[a.mrr_start]), r, gone) for r, gone in cohort]
        unknown = sum(1 for m, _, _ in priced if m is None)
        priced = [x for x in priced if x[0] is not None]
        total = sum((m for m, _, _ in priced), Decimal(0))
        cancelled = sum((m for m, _, gone in priced if gone), Decimal(0))
        out["starting_mrr"], out["cancelled_mrr"] = float(total), float(cancelled)
        out["gross_revenue_churn"] = rate(cancelled, total)
        if unknown:
            out["warnings"].append(f"{unknown} customers have no usable starting MRR and are left out of the revenue numbers.")
        if a.mrr_end in columns:
            ends = [(m, parse_money(r[a.mrr_end])) for m, r, gone in priced if not gone]
            blank = sum(1 for _, e in ends if e is None)
            if blank:
                out["warnings"].append(f"{blank} active customers have no usable ending MRR, so GRR and NRR are not calculated.")
            else:
                down = sum((m - e for m, e in ends if e < m), Decimal(0))
                up = sum((e - m for m, e in ends if e > m), Decimal(0))
                out["downgraded_mrr"], out["upgraded_mrr"] = float(down), float(up)
                out["gross_revenue_retention"] = rate(total - cancelled - down, total)
                out["net_revenue_retention"] = rate(total - cancelled - down + up, total)
        else:
            out["warnings"].append("No ending MRR column, so GRR and NRR are not calculated.")

    for column in a.by:
        groups = defaultdict(lambda: [0, 0])
        for row, gone in cohort:
            group = groups[(row[column] or "").strip() or "(blank)"]
            group[0] += 1
            group[1] += gone
        out.setdefault("segments", {})[column] = [
            {"segment": k, "customers_at_start": n, "lost": g, "churn_rate": rate(g, n), "too_small_to_compare": n < SMALL}
            for k, (n, g) in sorted(groups.items(), key=lambda kv: -kv[1][0])
        ]
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
