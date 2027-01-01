#!/usr/bin/env python3
"""Builds a panel in the same proportions as your customers, and counts its answers.

python panel.py build customers.csv --by plan,reason --size 30 [--band months=3,12] [--seed 1]
python panel.py tally answers.json [--panel panel.json] [--actual stay=0.92,leave=0.08]
"""
import argparse
import csv
import json
import random
import re
import sys
from collections import Counter, defaultdict

PRIVATE = re.compile(r"(^|_)(name|first|last|email|mail|phone|tel|mobile|address|street|zip|postcode|ip|id|company|domain|url|card)(_|$)")


def band(value, edges):
    try:
        n = float(value)
    except ValueError:
        return "unknown"
    low = None
    for e in edges:
        if n < e:
            return f"under {e:g}" if low is None else f"{low:g} to under {e:g}"
        low = e
    return f"{low:g} or more"


def build(a):
    with open(a.file, encoding="utf-8-sig", newline="") as f:
        rows = [{(k or "").strip().lower().replace(" ", "_"): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]
    if not rows:
        sys.exit("The file has no rows")
    by = [c.strip().lower().replace(" ", "_") for c in a.by.split(",") if c.strip()]
    missing = [c for c in by if c not in rows[0]]
    if missing:
        sys.exit(f"Missing columns: {', '.join(missing)}. Found: {', '.join(rows[0])}")
    private = [c for c in rows[0] if PRIVATE.search(c)]
    if set(by) & set(private):
        sys.exit(f"Don't group by a column that identifies people: {', '.join(set(by) & set(private))}")
    for spec in a.band:
        col, edges = spec.split("=")
        for r in rows:
            r[col] = band(r.get(col, ""), sorted(float(x) for x in edges.split(",")))
    groups = defaultdict(list)
    for r in rows:
        groups[" / ".join(r[c] or "unknown" for c in by)].append(r)
    size = min(a.size, len(rows))
    share = {g: len(m) * size / len(rows) for g, m in groups.items()}
    seats = {g: int(s) for g, s in share.items()}
    for g in sorted(groups, key=lambda g: (-(share[g] - seats[g]), -len(groups[g]), g))[: size - sum(seats.values())]:
        seats[g] += 1
    pick, panel = random.Random(a.seed), []
    for g in sorted(groups, key=lambda g: (-len(groups[g]), g)):
        for r in pick.sample(groups[g], seats[g]):
            panel.append({"seat": len(panel) + 1, "group": g, "facts": {k: v for k, v in r.items() if v and k not in private}})
    print(json.dumps({"customers": len(rows), "seats": len(panel), "groups": [{"group": g, "customers": len(groups[g]), "seats": seats[g]} for g in sorted(groups, key=lambda g: (-len(groups[g]), g))], "not_represented": sorted(g for g in groups if not seats[g]), "columns_removed": private, "panel": panel}, indent=2, ensure_ascii=False))


def tally(a):
    with open(a.file, encoding="utf-8-sig") as f:
        answers = json.load(f)
    seen, versions, repeats = {}, {}, 0
    for x in answers:
        key = (x["version"], x["seat"])
        if key in seen:
            repeats += 1
            continue
        seen[key] = x
        versions.setdefault(x["version"], []).append(x)
    out = {"versions": {}, "repeated_answers_ignored": repeats}
    for v, xs in versions.items():
        groups = defaultdict(Counter)
        for x in xs:
            groups[x["group"]][x["choice"]] += 1
        out["versions"][v] = {"answers": len(xs), "choices": dict(Counter(x["choice"] for x in xs).most_common()), "by_group": {g: dict(c.most_common()) for g, c in sorted(groups.items())}, "reasons": dict(Counter(x["reason_code"] for x in xs if x.get("reason_code")).most_common())}
    if a.panel:
        with open(a.panel, encoding="utf-8-sig") as f:
            want = {p["seat"] for p in json.load(f)["panel"]}
        out["missing_seats"] = {v: sorted(want - {x["seat"] for x in xs}) for v, xs in versions.items()}
    names = [v for v in versions if v != "past"]
    if len(names) == 2:
        one, two = ({x["seat"]: x for x in versions[v]} for v in names)
        moved = [(one[s]["choice"], two[s]["choice"], one[s]["group"]) for s in sorted(set(one) & set(two)) if one[s]["choice"] != two[s]["choice"]]
        out["compare"] = {"from": names[0], "to": names[1], "seats_in_both": len(set(one) & set(two)), "changed_their_answer": len(moved), "moves": [{"from": k[0], "to": k[1], "group": k[2], "seats": n} for k, n in Counter(moved).most_common()]}
    if a.actual:
        if "past" not in versions:
            sys.exit('--actual needs answers with "version": "past"')
        real = {k.strip(): float(v) for k, v in (x.split("=") for x in a.actual.split(","))}
        if abs(sum(real.values()) - 1) > 0.02:
            sys.exit("--actual has to add up to 1")
        n, counts = len(versions["past"]), Counter(x["choice"] for x in versions["past"])
        rows = [{"choice": c, "panel": round(counts[c] / n, 3), "real": real.get(c, 0)} for c in sorted(set(real) | set(counts))]
        gap = round(max(abs(r["panel"] - r["real"]) for r in rows) * 100, 1)
        out["reality_check"] = {"choices": rows, "largest_gap_points": gap, "use_the_panel_for": "objections and rough direction" if gap <= 15 else "objections only. It got the past wrong, so ignore its shares."}
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="do", required=True)
    b = s.add_parser("build")
    b.add_argument("file")
    b.add_argument("--by", required=True)
    b.add_argument("--size", type=int, default=30)
    b.add_argument("--band", action="append", default=[])
    b.add_argument("--seed", type=int, default=1)
    t = s.add_parser("tally")
    t.add_argument("file")
    t.add_argument("--panel")
    t.add_argument("--actual")
    args = p.parse_args()
    build(args) if args.do == "build" else tally(args)
