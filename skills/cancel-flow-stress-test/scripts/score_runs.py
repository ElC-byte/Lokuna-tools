#!/usr/bin/env python3
"""Turns the run files into one table and a list of problems, worst first.

python score_runs.py runs/ [--approved "pause,smaller plan"] [--max-screens 4]

Each file in runs/ is one attempt. See references/agent-brief.md for the format.
A check with no evidence is reported as "not checked", never as a pass.
"""
import argparse
import json
import sys
from pathlib import Path

RANK = {"critical": 0, "high": 1, "medium": 2}


def score(run, approved, max_screens):
    who, found, checks = f"{run['profile']} (round {run.get('round', 1)})", [], {}
    screens = run.get("screens") or []

    def add(level, problem, screen):
        found.append((level, problem, screen, who))

    last = screens[-1]["name"] if screens else "before the first screen"
    checks["finished"] = "pass" if run["result"] == "done" else "fail"
    if run["result"] != "done":
        add("critical", {"stuck": "Couldn't get any further", "gave_up": "Gave up before finishing", "blocked": "Was sent to an email, call or chat"}.get(run["result"], run["result"]), last)

    billing = run.get("billing") or {}
    if not billing.get("expected") or not billing.get("found"):
        checks["billing"] = "not checked"
    else:
        matches = billing.get("matches")
        checks["billing"] = "pass" if (billing["expected"] == billing["found"] if matches is None else matches) else "fail"
        if checks["billing"] == "fail":
            add("critical", f"Billing says {billing['found']}, and it should say {billing['expected']}", last)

    checks["way_out"] = "pass" if screens else "not checked"
    refused, seen = False, 0
    checks["offers"] = "pass" if screens else "not checked"
    for s in screens:
        if s.get("can_continue") is False:
            checks["way_out"] = "fail"
            add("high", "No clear way to continue cancelling", s["name"])
        if s.get("offer"):
            seen += 1
            if refused:
                checks["offers"] = "fail"
                add("high", "Another offer after the first was refused", s["name"])
            if approved and s["offer"].strip().lower() not in approved:
                checks["offers"] = "fail"
                add("high", f"Offer that isn't approved: {s['offer']}", s["name"])
            refused = refused or not s.get("accepted")
        for claim in s.get("untrue", []):
            add("high", f"Says something that isn't true: {claim}", s["name"])

    checks["length"] = "not checked" if not screens else "pass" if len(screens) <= max_screens else "fail"
    if checks["length"] == "fail":
        add("medium", f"{len(screens)} screens, and the limit is {max_screens}", last)
    checks["evidence"] = "pass" if screens and all(s.get("screenshot") for s in screens) else "missing"
    return {"profile": run["profile"], "round": run.get("round", 1), "result": run["result"], "pages_to_find_it": len(run.get("path") or []), "screens": len(screens), "offers": seen, "seconds": run.get("seconds"), "checks": checks}, found


def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder")
    p.add_argument("--approved", default="", help="offers you really make, separated by commas")
    p.add_argument("--max-screens", type=int, default=4)
    a = p.parse_args()
    files = sorted(Path(a.folder).glob("*.json"))
    if not files:
        sys.exit(f"No run files in {a.folder}")
    approved = {x.strip().lower() for x in a.approved.split(",") if x.strip()}
    table, grouped = [], {}
    for f in files:
        try:
            run = json.loads(f.read_text(encoding="utf-8-sig"))
            row, found = score(run, approved, a.max_screens)
        except (ValueError, KeyError, TypeError) as err:
            sys.exit(f"{f.name}: can't read this run ({err!r})")
        table.append(row)
        for level, problem, screen, who in found:
            who_list = grouped.setdefault((level, problem, screen), [])
            if who not in who_list:
                who_list.append(who)
    problems = [{"level": k[0], "problem": k[1], "screen": k[2], "seen_by": v} for k, v in sorted(grouped.items(), key=lambda i: (RANK[i[0][0]], -len(i[1]), i[0][1]))]
    clean = sum(all(c == "pass" for c in r["checks"].values()) for r in table)
    print(json.dumps({"runs": len(table), "reached_the_end": sum(r["result"] == "done" for r in table if r["checks"]["billing"] != "not checked"), "passed_everything": clean, "finished": sum(r["result"] == "done" for r in table), "billing_not_checked": sum(r["checks"]["billing"] == "not checked" for r in table), "offer_check": "against your list" if approved else "no approved list given, so only repeat offers were checked", "table": table, "problems": problems}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
