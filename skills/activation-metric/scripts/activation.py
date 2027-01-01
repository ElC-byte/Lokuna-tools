#!/usr/bin/env python3
"""Compares early actions by how well they mark the customers who stayed. Standard library only.

python activation.py customers.csv events.csv --as-of 2026-12-30 [--keep 90] [--windows 3,7,14] [--counts 1,2,3]

customers.csv  customer_id, signed_up, left_at (blank if still a customer)
events.csv     customer_id, event, at
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date, timedelta


def rows(path, need):
    with open(path, encoding="utf-8-sig", newline="") as f:
        out = list(csv.DictReader(f))
    if not out or any(c not in out[0] for c in need):
        sys.exit(f"{path} needs rows with the columns {', '.join(need)}")
    return out


def day(text):
    return date.fromisoformat(text.strip()[:10])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("customers")
    p.add_argument("events")
    p.add_argument("--as-of", type=day, required=True)
    p.add_argument("--keep", type=int, default=90, help="days a customer has to last to count as stayed")
    p.add_argument("--windows", default="3,7,14")
    p.add_argument("--counts", default="1,2,3")
    a = p.parse_args()
    people, too_new = {}, 0
    for r in rows(a.customers, ["customer_id", "signed_up", "left_at"]):
        start, end = day(r["signed_up"]), day(r["left_at"]) if r["left_at"].strip() else None
        if start + timedelta(a.keep) > a.as_of:
            too_new += 1
            continue
        people[r["customer_id"]] = (start, end)
    if not people:
        sys.exit("Nobody signed up long enough ago")
    did = defaultdict(list)
    for r in rows(a.events, ["customer_id", "event", "at"]):
        if r["customer_id"] in people:
            did[r["event"], r["customer_id"]].append((day(r["at"]) - people[r["customer_id"]][0]).days)
    stayed = {c: e is None or (e - s).days >= a.keep for c, (s, e) in people.items()}
    middle = sorted(s for s, _ in people.values())[len(people) // 2]

    def table(group, event, window, count):
        box = [[0, 0], [0, 0]]
        for c in group:
            hit = sum(0 <= d < window for d in did.get((event, c), [])) >= count
            box[not hit][not stayed[c]] += 1
        (yes_stay, yes_left), (no_stay, no_left) = box
        yes, no = yes_stay + yes_left, no_stay + no_left
        gap = yes_stay / yes - no_stay / no if yes and no else None
        return yes_stay, yes_left, no_stay, no_left, gap

    out = []
    for window in map(int, a.windows.split(",")):
        # Someone who left on day 2 couldn't act on day 7, so only compare people who were still there.
        there = [c for c, (s, e) in people.items() if e is None or (e - s).days >= window]
        halves = [[c for c in there if people[c][0] < middle], [c for c in there if people[c][0] >= middle]]
        for event in sorted({e for e, _ in did}):
            for count in map(int, a.counts.split(",")):
                ys, yl, ns, nl, gap = table(there, event, window, count)
                if gap is None:
                    continue
                parts = [table(h, event, window, count)[4] for h in halves]
                small = min(ys + yl, ns + nl) < 20 or len(there) < 100
                out.append({"action": event, "times": count, "within_days": window, "did_it": {"stayed": ys, "left": yl, "stay_rate": round(ys / (ys + yl), 3)}, "did_not": {"stayed": ns, "left": nl, "stay_rate": round(ns / (ns + nl), 3)}, "difference_points": round(gap * 100, 1), "coverage": round(ys / (ys + ns), 3) if ys + ns else None, "holds_in_older_and_newer": None if None in parts else all(x > 0 for x in parts) if gap > 0 else False, "too_small": small})
    good = [r for r in out if not r["too_small"] and (r["coverage"] or 0) >= .5 and r["holds_in_older_and_newer"]]
    order = lambda r: (-r["difference_points"] * r["coverage"], r["times"], r["within_days"])
    print(json.dumps({"customers_judged": len(people), "too_new_to_judge": too_new, "stayed": sum(stayed.values()), "best_markers": sorted(good, key=order)[:5], "note": "A marker, not a cause. Test it before you call it one." if good else "Nothing passed: enough customers, at least half of those who stayed, and the same direction in older and newer signups.", "all": sorted(out, key=lambda r: -r["difference_points"])}, indent=2))


if __name__ == "__main__":
    main()
