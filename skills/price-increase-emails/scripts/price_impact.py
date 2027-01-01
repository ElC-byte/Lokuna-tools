#!/usr/bin/env python3
"""Shows who is hit by a price change, and how many can leave before it costs you money. Standard library only.

python price_impact.py customers.csv [--today 2026-12-30] [--notice 30] [--large 0.25]

customers.csv  customer_id, plan, current, new (both per month), renews_on (optional), promised (optional: yes if you
               told them their price would stay)
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file")
    p.add_argument("--today", type=date.fromisoformat, default=date.today())
    p.add_argument("--notice", type=int, default=30)
    p.add_argument("--large", type=float, default=.25)
    a = p.parse_args()
    with open(a.file, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or any(c not in rows[0] for c in ("customer_id", "plan", "current", "new")):
        sys.exit("Need the columns customer_id, plan, current, new")
    plans, ups, same, down, soon, promised, seen = defaultdict(list), [], 0, 0, [], [], set()
    for r in rows:
        i = r["customer_id"].strip()
        if i in seen:
            sys.exit(f"{i} is in the file twice")
        seen.add(i)
        try:
            old, new = float(r["current"]), float(r["new"])
        except ValueError:
            sys.exit(f"{i}: the prices have to be numbers")
        if new <= old:
            same, down = same + (new == old), down + (new < old)
            continue
        ups.append((i, r["plan"], old, new))
        plans[r["plan"]].append((old, new))
        if (r.get("promised") or "").strip().lower() in ("yes", "true", "1"):
            promised.append(i)
        if (r.get("renews_on") or "").strip():
            days = (date.fromisoformat(r["renews_on"].strip()) - a.today).days
            if 0 <= days < a.notice:
                soon.append({"customer_id": i, "days": days})
    if not ups:
        sys.exit("Nobody's price goes up")

    def group(g):
        old, new = sum(o for o, _ in g), sum(n for _, n in g)
        return {"customers": len(g), "now": round(old, 2), "after_if_all_stay": round(new, 2), "extra_a_month": round(new - old, 2), "average_rise": round(new / old - 1, 3) if old else None, "can_lose_before_worse_off": round(1 - old / new, 3)}
    rise = lambda u: u[3] / u[2] - 1 if u[2] else float("inf")
    big = sorted((u for u in ups if rise(u) >= a.large), key=lambda u: -(u[3] - u[2]))
    print(json.dumps({
        "price_goes_up": group([(o, n) for _, _, o, n in ups]), "stays_the_same": same, "goes_down": down, "plans": {k: group(v) for k, v in sorted(plans.items())},
        "large_rises": {"rule": f"{a.large:.0%} or more", "customers": len(big), "write_to_first": [{"customer_id": i, "plan": pl, "now": o, "new": n, "rise": round(n / o - 1, 3) if o else None} for i, pl, o, n in big[:15]]},
        "promised_the_old_price": promised, "renew_before_notice_is_up": sorted(soon, key=lambda x: x["days"]),
        "how_to_read": "can_lose_before_worse_off is the share of this revenue that can leave before you earn less than today. It's a limit, not a forecast, and it ignores the cost of serving them.",
    }, indent=2))


if __name__ == "__main__":
    main()
