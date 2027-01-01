#!/usr/bin/env python3
"""Sorts a list of failed charges by what to do next, using references/codes.md. Standard library only.

python triage.py charges.csv [--code decline_code]

charges.csv  amount, currency, decline_code, and if you have them: charge, network_decline_code, advice_code
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path


def book():
    text = (Path(__file__).resolve().parent.parent / "references" / "codes.md").read_text(encoding="utf-8")
    codes, advice = {}, {}
    for part in re.split(r"^## ", text, flags=re.M)[1:]:
        title = part.split("\n", 1)[0].strip()
        found = dict(re.findall(r"^- \*\*(Do next|Retry\?|Tell the customer):?\*\* (.+)$", part, re.M))
        if "Do next" not in found:
            continue
        advice[title] = found
        for code in re.findall(r"^\| `([^`]+)`", part, re.M):
            codes[code.lower()] = title
    return codes, advice


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file")
    p.add_argument("--code", default="decline_code")
    a = p.parse_args()
    with open(a.file, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or any(c not in rows[0] for c in ("amount", "currency", a.code)):
        sys.exit(f"Need the columns amount, currency, {a.code}")
    codes, advice = book()
    groups, blank, unknown, stop = {}, 0, Counter(), []
    for n, r in enumerate(rows, 1):
        code = (r[a.code] or "").strip().lower()
        bank = (r.get("network_decline_code") or "").strip().lower()
        title = codes.get(code) or codes.get(bank)
        if not title:
            if code and code != "card_declined":
                unknown[code] += 1
            else:
                blank += 1
            title = "No useful code"
        try:
            amount = Decimal(r["amount"])
        except InvalidOperation:
            sys.exit(f"Row {n}: {r['amount']!r} isn't an amount")
        g = groups.setdefault(title, {"charges": 0, "amount": Counter(), "codes": Counter()})
        g["charges"] += 1
        g["amount"][(r["currency"] or "unknown").upper()] += amount
        g["codes"][code or bank or "blank"] += 1
        # The bank's own "don't try again" beats the general advice for the code.
        if (r.get("advice_code") or "").strip().lower() == "do_not_try_again":
            stop.append(r.get("charge") or f"row {n}")
    out = [{"group": t, "charges": g["charges"], "share": round(g["charges"] / len(rows), 3), "amount": {c: str(v) for c, v in sorted(g["amount"].items())}, "codes": dict(g["codes"].most_common()), "retry": advice.get(t, {}).get("Retry?", "Find the code first"), "do_next": advice.get(t, {}).get("Do next", "Export the charges with their decline code")} for t, g in groups.items()]
    print(json.dumps({"charges": len(rows), "without_a_useful_code": blank, "codes_not_in_the_list": dict(unknown), "bank_says_do_not_retry": stop, "groups": sorted(out, key=lambda g: -g["charges"])}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
