#!/usr/bin/env python3
"""Checks answers with code, tests the grader, and compares two versions.

python evals.py check cases.jsonl outputs.jsonl > results.jsonl
python evals.py agree human.csv grader.csv
python evals.py compare cases.jsonl results.jsonl --old v1 --new v2

cases.jsonl    {"id", "group", "input", "critical": true, "must": [{"type", "value"}]}
               types: contains, not_contains, regex, not_regex, json, json_keys, max_chars, equals
outputs.jsonl  {"id", "version", "run", "output", "cost", "ms"}
results.jsonl  {"id", "version", "run", "pass", "why", "cost", "ms"}. "pass": null still needs the grader.
human.csv and grader.csv: id, pass (yes or no)
"""
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from math import comb
from statistics import median


def lines(path):
    with open(path, encoding="utf-8-sig") as f:
        return [json.loads(x) for x in f if x.strip()]


def why_not(rule, text):
    kind, value = rule["type"], rule.get("value")
    if kind in ("contains", "not_contains"):
        found = value.lower() in text.lower()
        return None if found == (kind == "contains") else f"{'missing' if kind == 'contains' else 'should not say'}: {value}"
    if kind in ("regex", "not_regex"):
        found = bool(re.search(value, text, re.I | re.S))
        return None if found == (kind == "regex") else f"{kind}: {value}"
    if kind in ("json", "json_keys"):
        try:
            data = json.loads(text)
        except ValueError:
            return "not valid JSON"
        gone = [k for k in value or [] if not isinstance(data, dict) or k not in data] if kind == "json_keys" else []
        return f"missing keys: {', '.join(gone)}" if gone else None
    if kind == "max_chars":
        return None if len(text) <= value else f"{len(text)} characters, and the limit is {value}"
    if kind == "equals":
        return None if text.strip() == str(value).strip() else f"not equal to {value}"
    sys.exit(f"Unknown check: {kind}")


def check(a):
    cases = {c["id"]: c for c in lines(a.cases)}
    for o in lines(a.outputs):
        if o["id"] not in cases:
            sys.exit(f"No case with the id {o['id']}")
        case = cases[o["id"]]
        bad = [w for w in (why_not(r, o["output"]) for r in case.get("must", [])) if w]
        # Passing the code checks isn't enough when the case also needs judgment.
        passed = False if bad else None if case.get("judge") or not case.get("must") else True
        print(json.dumps({**{k: o.get(k) for k in ("id", "version", "run", "cost", "ms")}, "pass": passed, "why": "; ".join(bad)}, ensure_ascii=False))


def agree(a):
    def marks(path):
        with open(path, encoding="utf-8-sig", newline="") as f:
            rows = {r["id"].strip(): r["pass"].strip().lower() for r in csv.DictReader(f)}
        if set(rows.values()) - {"yes", "no"}:
            sys.exit(f"{path}: pass has to be yes or no")
        return rows
    h, g = marks(a.human), marks(a.grader)
    both = sorted(set(h) & set(g))
    if not both:
        sys.exit("The two files have no ids in common")
    n, same = len(both), sum(h[i] == g[i] for i in both)
    soft, hard = [i for i in both if h[i] == "no" and g[i] == "yes"], [i for i in both if h[i] == "yes" and g[i] == "no"]
    kinds = {h[i] for i in both}
    if len(kinds) < 2:
        verdict = "Can't tell yet. Your answers are all the same mark, so add some that should get the other one."
    elif n < 10:
        verdict = "Can't tell yet. Mark at least 10."
    elif same / n >= .9 and not soft:
        verdict = "Good enough to use"
    elif same / n >= .8:
        verdict = "Close. Read the disagreements and fix the instructions before you trust it."
    else:
        verdict = "Don't use it yet"
    print(json.dumps({"marked_by_both": n, "same": same, "agreement": round(same / n, 3), "grader_too_soft_on": soft, "grader_too_hard_on": hard, "verdict": verdict}, indent=2))


def compare(a):
    cases = {c["id"]: c for c in lines(a.cases)}
    marks, cost, ms = defaultdict(list), defaultdict(list), defaultdict(list)
    for r in lines(a.results):
        if r["version"] not in (a.old, a.new):
            continue
        if r["pass"] is None:
            sys.exit(f"{r['id']} ({r['version']}) hasn't been graded")
        marks[r["version"], r["id"]].append(bool(r["pass"]))
        if r.get("cost") is not None:
            cost[r["version"]].append(r["cost"])
        if r.get("ms") is not None:
            ms[r["version"]].append(r["ms"])
    ids = [i for i in cases if (a.old, i) in marks and (a.new, i) in marks]
    if not ids:
        sys.exit("No case has results for both versions")
    # With several runs, a case counts as passed only when most runs pass.
    ok = {(v, i): sum(marks[v, i]) * 2 > len(marks[v, i]) for v in (a.old, a.new) for i in ids}
    fixed, broken = [i for i in ids if ok[a.new, i] and not ok[a.old, i]], [i for i in ids if ok[a.old, i] and not ok[a.new, i]]
    critical = [i for i in ids if cases[i].get("critical") and not ok[a.new, i]]
    sometimes = [i for i in ids if cases[i].get("critical") and ok[a.new, i] and not all(marks[a.new, i])]
    n, k = len(fixed) + len(broken), min(len(fixed), len(broken))
    chance = min(1.0, 2 * sum(comb(n, j) for j in range(k + 1)) / 2 ** n) if n else 1.0
    if critical or sometimes:
        verdict, why = "Don't ship", f"{len(critical) + len(sometimes)} critical case(s) fail at least some of the time"
    elif len(broken) > len(fixed):
        verdict, why = "Don't ship", "it breaks more than it fixes"
    elif len(ids) < 20:
        verdict, why = "Not clear", f"only {len(ids)} cases have results for both versions, and 20 is the least to judge on"
    elif len(fixed) > len(broken) and chance <= .1:
        verdict, why = "Ship", "it fixes more than it breaks, by more than luck would explain"
    elif not n:
        verdict, why = "No difference in quality", "choose on cost and speed"
    else:
        verdict, why = "Not clear", "the difference could be luck. Add cases, or run each one more times."
    groups = defaultdict(list)
    for i in ids:
        groups[cases[i].get("group", "other")].append(i)

    def side(v):
        runs = [x for i in ids for x in marks[v, i]]
        return {"passed": sum(ok[v, i] for i in ids), "of": len(ids), "runs": len(runs), "cost_per_answer": round(sum(cost[v]) / len(cost[v]), 6) if cost[v] else None, "middle_ms": median(ms[v]) if ms[v] else None, "slow_ms": sorted(ms[v])[max(0, -(-len(ms[v]) * 95 // 100) - 1)] if ms[v] else None}
    print(json.dumps({"verdict": verdict, "why": why, "old": side(a.old), "new": side(a.new), "fixed": fixed, "broken": broken, "critical_failures": critical, "critical_sometimes_failing": sometimes, "chance_this_is_luck": round(chance, 3), "groups": {g: {"cases": len(x), "old": sum(ok[a.old, i] for i in x), "new": sum(ok[a.new, i] for i in x)} for g, x in sorted(groups.items())}, "inconsistent": [i for i in ids if len(set(marks[a.new, i])) > 1], "missing_a_version": [i for i in cases if i not in ids]}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="do", required=True)
    c = s.add_parser("check")
    c.add_argument("cases")
    c.add_argument("outputs")
    g = s.add_parser("agree")
    g.add_argument("human")
    g.add_argument("grader")
    m = s.add_parser("compare")
    m.add_argument("cases")
    m.add_argument("results")
    m.add_argument("--old", required=True)
    m.add_argument("--new", required=True)
    args = p.parse_args()
    {"check": check, "agree": agree, "compare": compare}[args.do](args)
