#!/usr/bin/env python3
"""Monthly signup cohorts from a customer CSV. Standard library only; prints a table, or JSON with --json.

Example:
  python cohorts.py customers.csv --as-of 2026-12-31 --by plan
"""
import argparse
import csv
import json
import sys
from calendar import monthrange
from collections import defaultdict
from datetime import date


def day(value):
    value = (value or "").strip()
    return date.fromisoformat(value[:10]) if value else None


def add_months(start, months):
    y, m = divmod(start.year * 12 + start.month - 1 + months, 12)
    return date(y, m + 1, min(start.day, monthrange(y, m + 1)[1]))


def table(rows, as_of, limit):
    cohorts = defaultdict(list)
    for start, end in rows:
        cohorts[f"{start:%Y-%m}"].append((start, end))
    out = []
    for name, people in sorted(cohorts.items()):
        cells = []
        for m in range(1, limit + 1):
            if any(add_months(s, m) > as_of for s, _ in people):
                break  # someone hasn't reached this month yet, so the cell would be partial
            kept = sum(1 for s, e in people if e is None or e >= add_months(s, m))
            cells.append({"month": m, "kept": kept, "rate": round(kept / len(people), 4)})
        out.append({"cohort": name, "customers": len(people), "months": cells})
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--as-of", required=True, help="date of the export, YYYY-MM-DD")
    p.add_argument("--id", default="customer_id")
    p.add_argument("--started", default="started_at")
    p.add_argument("--cancelled", default="cancelled_at")
    p.add_argument("--by", help="column to split by, such as plan")
    p.add_argument("--months", type=int, default=12)
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    as_of = day(a.as_of)

    groups, seen, skipped = defaultdict(list), set(), defaultdict(int)
    with open(a.file, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in (a.id, a.started, a.cancelled, a.by) if c and c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"Missing columns: {', '.join(missing)}. Found: {', '.join(reader.fieldnames or [])}")
        for r in reader:
            key = (r[a.id] or "").strip()
            try:
                start, end = day(r[a.started]), day(r[a.cancelled])
            except ValueError:
                skipped["unreadable date"] += 1
                continue
            if not key or not start:
                skipped["no ID or start date"] += 1
            elif key in seen:
                skipped["duplicate ID"] += 1
            elif start > as_of:
                skipped["starts after the as-of date"] += 1
            elif end and end < start:
                skipped["ends before it starts"] += 1
            else:
                seen.add(key)
                groups[(r[a.by] or "").strip() or "blank" if a.by else "all"].append((start, end if end and end <= as_of else None))

    result = {"as_of": str(as_of), "customers": len(seen), "skipped": dict(skipped), "groups": {g: table(rows, as_of, a.months) for g, rows in sorted(groups.items())}}
    if a.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return
    print(f"As of {as_of}. {len(seen)} customers. Skipped: {dict(skipped) or 'none'}")
    for group, cohorts in result["groups"].items():
        widest = max((len(c["months"]) for c in cohorts), default=0)
        print(f"\n{group}\n| Cohort | Customers |" + "".join(f" M{m} |" for m in range(1, widest + 1)))
        print("| --- | --- |" + " --- |" * widest)
        for c in cohorts:
            cells = [f" {x['rate']:.0%} |" for x in c["months"]] + ["  |"] * (widest - len(c["months"]))
            print(f"| {c['cohort']} | {c['customers']} |" + "".join(cells))


if __name__ == "__main__":
    main()
