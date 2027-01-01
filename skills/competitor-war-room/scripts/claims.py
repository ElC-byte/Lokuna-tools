#!/usr/bin/env python3
"""Throws out claims with no proof, and compares this month with last month.

python claims.py check claims.json [--today 2026-12-30] [--max-age 60]
python claims.py diff last-month.json this-month.json

A claim: {"competitor", "topic", "field", "value", "quote", "url", "seen_on"}
"field" is a short, stable name such as "pro plan monthly price", so months can be compared.
"""
import argparse
import json
import sys
from collections import Counter
from datetime import date

TOPICS = ("pricing", "features", "changes", "hiring", "complaints", "positioning")


def load(path):
    with open(path, encoding="utf-8-sig") as f:
        data = json.load(f)
    return data["accepted"] if isinstance(data, dict) else data


def reason(c, today, max_age):
    empty = [k for k in ("competitor", "topic", "field", "value", "quote", "url", "seen_on") if not str(c.get(k) or "").strip()]
    if empty:
        return f"missing {', '.join(empty)}"
    if c["topic"] not in TOPICS:
        return f"topic isn't one of {', '.join(TOPICS)}"
    if not c["url"].startswith(("https://", "http://")):
        return "the link isn't a web address"
    try:
        seen = date.fromisoformat(c["seen_on"])
    except ValueError:
        return "seen_on isn't a date like 2026-12-30"
    if seen > today:
        return "seen_on is in the future"
    if (today - seen).days > max_age:
        return f"seen {(today - seen).days} days ago, so check it again"
    if c.get("checker") == "rejected":
        return f"checker: {c.get('checker_note') or 'the page does not say this'}"
    return None


def key(c):
    return tuple(" ".join(str(c[k]).lower().split()) for k in ("competitor", "topic", "field"))


def main():
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="do", required=True)
    c = s.add_parser("check")
    c.add_argument("file")
    c.add_argument("--today", type=date.fromisoformat, default=date.today())
    c.add_argument("--max-age", type=int, default=60)
    d = s.add_parser("diff")
    d.add_argument("old")
    d.add_argument("new")
    a = p.parse_args()
    if a.do == "check":
        good, bad, by_key = [], [], {}
        for claim in load(a.file):
            why = reason(claim, a.today, a.max_age)
            if why:
                bad.append({"claim": claim, "why": why})
                continue
            good.append(claim)
            by_key.setdefault(key(claim), set()).add(str(claim["value"]).strip().lower())
        conflicts = [{"competitor": k[0], "topic": k[1], "field": k[2], "values": sorted(v)} for k, v in by_key.items() if len(v) > 1]
        covered = {n: sorted({x["topic"] for x in good if x["competitor"] == n}) for n in sorted({x["competitor"] for x in good} | {x["claim"].get("competitor") or "?" for x in bad})}
        out = {"accepted_count": len(good), "rejected_count": len(bad), "not_double_checked": sum(x.get("checker") != "confirmed" for x in good), "nothing_found_for": {n: [t for t in TOPICS if t not in ts] for n, ts in covered.items()}, "conflicts": conflicts, "rejected": bad, "accepted": good}
    else:
        old, new = {key(x): x for x in load(a.old)}, {key(x): x for x in load(a.new)}
        same = lambda k: str(old[k]["value"]).strip().lower() == str(new[k]["value"]).strip().lower()
        short = lambda x: {k: x[k] for k in ("competitor", "topic", "field", "value", "url")}
        both = [k for k in new if k in old]
        out = {"changed": [{**short(new[k]), "before": old[k]["value"]} for k in both if not same(k)], "new": [short(new[k]) for k in new if k not in old], "not_found_this_time": [short(old[k]) for k in old if k not in new], "unchanged": sum(same(k) for k in both), "by_competitor": dict(Counter(new[k]["competitor"] for k in new if k not in old or not same(k)))}
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError) as err:
        sys.exit(f"Can't read that file: {err!r}")
