#!/usr/bin/env python3
"""Ranks the people you found, and tells you which channels to keep.

python leads.py rank leads.csv [--today 2026-12-30] [--top 20]
    columns: person, url, channel, need, timing, fit (0 to 3 each), evidence, posted_on
python leads.py channels log.csv
    columns: person, channel, stage (sent, replied, call, customer)
"""
import argparse
import csv
import json
import sys
from datetime import date

STAGES = ["sent", "replied", "call", "customer"]


def read(path, need):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]
    if not rows:
        sys.exit("The file has no rows")
    missing = [c for c in need if c not in rows[0]]
    if missing:
        sys.exit(f"Missing columns: {', '.join(missing)}")
    return rows


def rank(a):
    keep, out, seen = [], [], set()
    for r in read(a.file, ["person", "url", "channel", "need", "timing", "fit", "evidence", "posted_on"]):
        why = None
        try:
            need, timing, fit = (int(r[k]) for k in ("need", "timing", "fit"))
            if not all(0 <= n <= 3 for n in (need, timing, fit)):
                raise ValueError
        except ValueError:
            out.append({"person": r["person"], "why": "need, timing and fit have to be 0, 1, 2 or 3"})
            continue
        who = r["person"].lower()
        if not r["url"].startswith("http") or not r["evidence"]:
            why = "no link or no words of theirs"
        elif who in seen:
            why = "already on the list"
        elif not need or not fit:
            why = "no sign of the problem" if not need else "not someone you can help"
        if why:
            out.append({"person": r["person"], "why": why})
            continue
        seen.add(who)
        try:
            age = (a.today - date.fromisoformat(r["posted_on"])).days
        except ValueError:
            age = None
        # An old post isn't urgent any more, whatever it said.
        cap = 1 if age is None else 3 if age <= 14 else 2 if age <= 45 else 1 if age <= 180 else 0
        timing = min(timing, cap)
        keep.append({"person": r["person"], "score": need * 2 + timing + fit, "need": need, "timing": timing, "fit": fit, "days_old": age, "channel": r["channel"], "evidence": r["evidence"], "url": r["url"]})
    keep.sort(key=lambda x: (-x["score"], x["days_old"] if x["days_old"] is not None else 9999))
    print(json.dumps({"found": len(keep) + len(out), "kept": len(keep), "highest_possible_score": 12, "contact_first": keep[: a.top], "left_out": out}, indent=2, ensure_ascii=False))


def channels(a):
    best = {}
    for r in read(a.file, ["person", "channel", "stage"]):
        stage = r["stage"].lower()
        if stage not in STAGES:
            sys.exit(f"Unknown stage: {r['stage']}. Use {', '.join(STAGES)}.")
        k = (r["channel"], r["person"].lower())
        best[k] = max(best.get(k, 0), STAGES.index(stage))
    rows = []
    for ch in {c for c, _ in best}:
        reached = [v for (c, _), v in best.items() if c == ch]
        n = [sum(v >= i for v in reached) for i in range(4)]
        if n[3] >= 2:
            say = "keep, and do more of it"
        elif n[0] < 20:
            say = "too early to judge, reach 20 people first"
        elif n[1] == 0:
            say = "drop it, or change who you write to"
        elif n[2] == 0:
            say = "people answer but don't talk to you, so change the message" if n[0] < 40 else "drop it"
        elif n[3] == 0:
            say = "calls don't turn into customers, so fix the offer or the fit"
        else:
            say = "one customer isn't a pattern yet, keep going"
        rows.append({"channel": ch, **dict(zip(STAGES, n)), "reply_rate": round(n[1] / n[0], 3), "advice": say})
    rows.sort(key=lambda r: (-r["customer"], -r["call"], -r["replied"], r["channel"]))
    total = sum(r["customer"] for r in rows)
    print(json.dumps({"customers": total, "stage": "1 to 10: by hand" if total < 10 else "10 to 30: repeat what worked" if total < 30 else "30 to 100: one main channel", "channels": rows}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="do", required=True)
    r = s.add_parser("rank")
    r.add_argument("file")
    r.add_argument("--today", type=date.fromisoformat, default=date.today())
    r.add_argument("--top", type=int, default=20)
    c = s.add_parser("channels")
    c.add_argument("file")
    args = p.parse_args()
    rank(args) if args.do == "rank" else channels(args)
