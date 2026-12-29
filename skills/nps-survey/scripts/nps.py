#!/usr/bin/env python3
"""NPS with a 95% margin of error from a CSV of 0-10 scores. Standard library only; prints JSON.

Example:
  python nps.py answers.csv --score score --by plan --sent 400
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from math import sqrt


def nps(scores):
    n = len(scores)
    up, down = sum(s >= 9 for s in scores), sum(s <= 6 for s in scores)
    p, d = up / n, down / n
    variance = p + d - (p - d) ** 2
    return {"answers": n, "promoters": up, "passives": n - up - down, "detractors": down, "nps": round(100 * (p - d), 1),
            "margin": round(196 * sqrt(variance / n), 1), "too_few_to_rely_on": n < 50}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--score", default="score")
    p.add_argument("--by", help="column to compare, such as plan or quarter")
    p.add_argument("--sent", type=int, help="how many surveys were sent")
    a = p.parse_args()
    groups, everyone, blank, bad = defaultdict(list), [], 0, 0
    with open(a.file, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in (a.score, a.by) if c and c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"Missing columns: {', '.join(missing)}. Found: {', '.join(reader.fieldnames or [])}")
        for r in reader:
            text = (r[a.score] or "").strip()
            if not text:
                blank += 1
            elif text.isdecimal() and 0 <= int(text) <= 10:
                everyone.append(int(text))
                if a.by:
                    groups[(r[a.by] or "").strip() or "blank"].append(int(text))
            else:
                bad += 1
    if not everyone:
        sys.exit("No scores from 0 to 10 found.")
    out = {**nps(everyone), "blank": blank, "not_a_score": bad}
    if a.sent:
        out["response_rate"] = round(len(everyone) / a.sent, 4)
    if a.by:
        out["groups"] = {g: nps(s) for g, s in sorted(groups.items())}
        names = sorted(groups, key=lambda g: -len(groups[g]))[:2]
        if len(names) == 2:
            x, y = (out["groups"][g] for g in names)
            gap, margin = round(x["nps"] - y["nps"], 1), round(sqrt(x["margin"] ** 2 + y["margin"] ** 2), 1)
            out["largest_two_compared"] = {"groups": names, "difference": gap, "margin": margin, "clear_difference": abs(gap) > margin}
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
