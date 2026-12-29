#!/usr/bin/env python3
"""Checks which signals separated customers who left from those who stayed. Standard library only.

One row per customer: numeric signal columns from a past date, and a column that is 1 if they left afterwards.

Example:
  python signal_check.py snapshot.csv --left left
"""
import argparse
import csv
import json
import sys


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--left", default="left", help="column that is 1 if the customer left, else 0")
    p.add_argument("--signals", nargs="*", help="columns to test; the default is every numeric column")
    a = p.parse_args()
    with open(a.file, newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    if not rows or a.left not in rows[0]:
        sys.exit(f"Need a column named {a.left}.")
    if any((r[a.left] or "").strip() not in ("0", "1") for r in rows):
        sys.exit(f"{a.left} must be 0 or 1 in every row.")

    def number(text):
        try:
            return float((text or "").strip())
        except ValueError:
            return None

    names = a.signals or [c for c in rows[0] if c and c != a.left and all(number(r[c]) is not None for r in rows if (r[c] or "").strip()) and any((r[c] or "").strip() for r in rows)]
    lost = sum(int(r[a.left]) for r in rows)
    out = []
    for name in names:
        if name not in rows[0]:
            sys.exit(f"No column named {name}.")
        known = sorted(((v, int(r[a.left])) for r in rows if (v := number(r[name])) is not None), key=lambda x: x[0])
        if len({v for v, _ in known}) < 2:
            continue
        low, high = known[len(known) // 3][0], known[2 * len(known) // 3][0]
        if low == high:  # mostly one value, such as a yes or no column
            parts = {f"below {low:g}": [x for x in known if x[0] < low], f"exactly {low:g}": [x for x in known if x[0] == low], f"above {low:g}": [x for x in known if x[0] > low]}
        else:
            parts = {f"below {low:g}": [x for x in known if x[0] < low], f"{low:g} to below {high:g}": [x for x in known if low <= x[0] < high], f"{high:g} and above": [x for x in known if x[0] >= high]}
        groups = [{"range": k, "customers": len(g), "left": sum(x[1] for x in g), "rate": round(sum(x[1] for x in g) / len(g), 4)} for k, g in parts.items() if g]
        rates = [g["rate"] for g in groups]
        out.append({"signal": name, "missing": len(rows) - len(known), "spread": round(max(rates) - min(rates), 4), "groups": groups, "small_groups": any(g["customers"] < 20 for g in groups)})
    print(json.dumps({"customers": len(rows), "left": lost, "overall_rate": round(lost / len(rows), 4), "too_few_lost_to_rely_on": lost < 30,
                      "signals": sorted(out, key=lambda s: -s["spread"])}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
