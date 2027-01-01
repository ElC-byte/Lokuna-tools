#!/usr/bin/env python3
"""Works out what each customer costs you in AI, and tests other prices on the same customers.

python margins.py customers.csv usage.csv rates.json [--target 0.7] [--plans plans.json]

customers.csv  customer_id, plan, paid (for one month, 0 if free), seats (optional)
usage.csv      customer_id, model, input_tokens, output_tokens, cached_input_tokens (optional),
               actions (optional, default 1), status (optional: failed or retry)
               One row per request, or one row per customer and model with totals. The same month as customers.csv.
rates.json     {"models": {"your-model": {"input": 0, "output": 0, "cached_input": 0}},   price per million tokens
                "per_action": 0, "per_customer": 0, "payment_percent": 0, "payment_fixed": 0}
plans.json     prices to test: [{"name", "per_customer", "per_seat", "included_actions", "per_extra_action"}]

input_tokens are the ones that weren't cached. If your provider counts cached tokens inside input, subtract them first.
"""
import argparse
import csv
import json
import math
import sys
from collections import defaultdict


def read(path, need):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]
    if not rows:
        sys.exit(f"{path} has no rows")
    missing = [c for c in need if c not in rows[0]]
    if missing:
        sys.exit(f"{path} is missing: {', '.join(missing)}")
    return rows


def number(text, where):
    try:
        n = float(text or 0)
    except ValueError:
        n = -1
    if n < 0 or not math.isfinite(n):
        sys.exit(f"{where}: {text!r} isn't a number I can use")
    return n


def at(values, share):
    """The nearest real value, so 0.9 of ten customers is the ninth."""
    values = sorted(values)
    return values[max(0, math.ceil(share * len(values)) - 1)]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("customers")
    p.add_argument("usage")
    p.add_argument("rates")
    p.add_argument("--target", type=float, default=0.7, help="the margin you want, such as 0.7")
    p.add_argument("--plans")
    a = p.parse_args()
    if not 0 <= a.target < 1:
        sys.exit("--target has to be from 0 to just under 1, such as 0.7")
    with open(a.rates, encoding="utf-8-sig") as f:
        rates = json.load(f)
    each = {k: number(rates.get(k), k) for k in ("per_action", "per_customer", "payment_percent", "payment_fixed")}
    people = {}
    for r in read(a.customers, ["customer_id", "plan", "paid"]):
        if r["customer_id"] in people:
            sys.exit(f"{r['customer_id']} is in {a.customers} twice")
        people[r["customer_id"]] = {"plan": r["plan"] or "unknown", "paid": number(r["paid"], "paid"), "seats": max(1, number(r.get("seats") or 1, "seats")), "ai": 0.0, "actions": 0.0}
    wasted, strangers = 0.0, set()
    for r in read(a.usage, ["customer_id", "model", "input_tokens", "output_tokens"]):
        if r["model"] not in rates["models"]:
            sys.exit(f"No price for the model {r['model']!r} in {a.rates}")
        price = rates["models"][r["model"]]
        cached = number(r.get("cached_input_tokens"), "cached_input_tokens")
        if cached and "cached_input" not in price:
            sys.exit(f"{r['model']} has cached tokens but no cached_input price")
        cost = (number(r["input_tokens"], "input_tokens") * price["input"] + number(r["output_tokens"], "output_tokens") * price["output"] + cached * price.get("cached_input", 0)) / 1e6
        bad = r.get("status", "").lower() in ("failed", "retry")
        n = number(r.get("actions") or 1, "actions")
        if r["customer_id"] not in people:
            strangers.add(r["customer_id"])
            continue
        c = people[r["customer_id"]]
        c["ai"] += cost + n * each["per_action"]
        # A retry costs money, but it isn't something the customer asked for twice.
        c["actions"] += 0 if bad else n
        wasted += cost + n * each["per_action"] if bad else 0

    def fee(paid):
        return paid * each["payment_percent"] / 100 + each["payment_fixed"] if paid else 0

    def profit(paid, c, usage=1, price=1):
        return paid - fee(paid) - each["per_customer"] - c["ai"] * usage * price

    def summary(paid_by, usage=1, price=1):
        got = sum(paid_by.values())
        left = sum(profit(paid_by[i], c, usage, price) for i, c in people.items())
        return {"revenue": round(got, 2), "profit": round(left, 2), "margin": round(left / got, 3) if got else None, "paying_customers_you_lose_money_on": sum(paid_by[i] > 0 and profit(paid_by[i], c, usage, price) < 0 for i, c in people.items())}

    now = {i: c["paid"] for i, c in people.items()}
    plans = defaultdict(list)
    for i, c in people.items():
        plans[c["plan"]].append(i)
    table = []
    for name, ids in sorted(plans.items()):
        ai, acts, got = (sum(people[i][k] for i in ids) for k in ("ai", "actions", "paid"))
        left = sum(profit(people[i]["paid"], people[i]) for i in ids)
        row = {"plan": name, "customers": len(ids), "revenue": round(got, 2), "ai_cost": round(ai, 2), "profit": round(left, 2), "margin": round(left / got, 3) if got else None, "ai_cost_middle_customer": round(at([people[i]["ai"] for i in ids], .5), 2), "ai_cost_heavy_customer": round(at([people[i]["ai"] for i in ids], .9), 2), "cost_per_action": round(ai / acts, 4) if acts else None}
        typical = at([people[i]["paid"] for i in ids], .5)
        room = typical * (1 - a.target) - fee(typical) - each["per_customer"]
        row["actions_a_month_at_target"] = max(0, math.floor(room / (ai / acts) + 1e-9)) if acts and typical and ai else None
        table.append(row)
    losing = sorted((i for i, c in people.items() if c["paid"] and profit(c["paid"], c) < 0), key=lambda i: profit(people[i]["paid"], people[i]))
    free = sum(c["ai"] + each["per_customer"] for c in people.values() if not c["paid"])
    total_ai, got = sum(c["ai"] for c in people.values()), sum(now.values())
    top = sorted((c["ai"] for c in people.values()), reverse=True)[: max(1, math.ceil(len(people) / 10))]
    tests = [("Today", now)]
    if a.plans:
        with open(a.plans, encoding="utf-8-sig") as f:
            for t in json.load(f):
                known = {"name", "per_customer", "per_seat", "included_actions", "per_extra_action"}
                if set(t) - known:
                    sys.exit(f"plans.json: I don't know {', '.join(sorted(set(t) - known))}")
                tests.append((t["name"], t))

    def pays(t, usage):
        if not isinstance(t.get("name"), str):
            return t
        return {i: t.get("per_customer", 0) + t.get("per_seat", 0) * c["seats"] + max(0, c["actions"] * usage - t.get("included_actions", 0)) * t.get("per_extra_action", 0) if c["paid"] else 0 for i, c in people.items()}

    def bills(t):
        new = pays(t, 1)
        paying = [i for i in people if now[i]]
        return {"pay_more": sum(new[i] > now[i] + .005 for i in paying), "pay_less": sum(new[i] < now[i] - .005 for i in paying), "largest_rise": round(max((new[i] - now[i] for i in paying), default=0), 2)}

    result = {
        "customers": len(people), "target_margin": a.target, "overall": summary(now), "plans": table,
        "losing_money_on": [{"customer_id": i, "plan": people[i]["plan"], "paid": people[i]["paid"], "ai_cost": round(people[i]["ai"], 2), "loss": round(-profit(people[i]["paid"], people[i]), 2)} for i in losing[:20]],
        "heaviest_tenth_share_of_ai_cost": round(sum(top) / total_ai, 3) if total_ai else None,
        "failed_and_retried_cost": round(wasted, 2), "free_users_cost": round(free, 2), "free_users_share_of_revenue": round(free / got, 3) if got else None,
        "price_tests": [{"name": n, "today": summary(pays(t, 1)), "usage_x3": summary(pays(t, 3), usage=3), "model_price_x2": summary(pays(t, 1), price=2), "model_price_half": summary(pays(t, 1), price=.5), **({"bills": bills(t)} if n != "Today" else {})} for n, t in tests],
        "assumes": "Every customer stays and uses the same amount at each price. Real people won't, so treat price tests as a comparison and not a forecast.",
        "usage_for_unknown_customers": sorted(strangers)[:20],
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
