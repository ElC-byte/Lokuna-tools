#!/usr/bin/env python3
"""How many people who accept an offer have to be real saves, and whether a test shows that they are. Standard library only.

python offer_math.py discount --price 100 --off 0.30 --months 3 --margin 0.80 [--after 4]
python offer_math.py smaller --price 49 --new-price 19 --margin 0.80 --new-margin 0.70 --months 12
python offer_math.py result --offered 200 --offered-paying 92 --hidden 200 --hidden-paying 70

--after is how many months a real save stays at full price once the discount ends. Leave it out for the careful answer.
result compares people who saw the offer with a random group who didn't, counted 90 days after the offer ends.
"""
import argparse
import json
import sys
from math import ceil, sqrt


def even(cost, gain, extra):
    if gain <= 0:
        return {**extra, "never_pays_back": True, "why": "Even a real save loses money at this price."}
    return {**extra, "given_away_per_person_who_would_have_stayed": round(cost, 2), "gained_per_real_save": round(gain, 2), "real_saves_needed_per_100": ceil(round(100 * cost / (cost + gain), 6))}


def main():
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="do", required=True)
    d = s.add_parser("discount")
    d.add_argument("--price", type=float, required=True)
    d.add_argument("--off", type=float, required=True)
    d.add_argument("--months", type=float, required=True)
    d.add_argument("--margin", type=float, required=True)
    d.add_argument("--after", type=float, default=0)
    m = s.add_parser("smaller")
    m.add_argument("--price", type=float, required=True)
    m.add_argument("--new-price", type=float, required=True)
    m.add_argument("--margin", type=float, required=True)
    m.add_argument("--new-margin", type=float, required=True)
    m.add_argument("--months", type=float, required=True)
    r = s.add_parser("result")
    for n in ("offered", "offered-paying", "hidden", "hidden-paying"):
        r.add_argument(f"--{n}", type=int, required=True)
    a = p.parse_args()
    if a.do == "discount":
        if not 0 < a.off <= 1 or not 0 < a.margin <= 1:
            sys.exit("--off and --margin are shares, such as 0.30")
        serve = a.price * (1 - a.margin)
        out = even(a.price * a.off * a.months, (a.price * (1 - a.off) - serve) * a.months + a.price * a.margin * a.after, {"offer": f"{a.off:.0%} off for {a.months:g} months", "price_during": round(a.price * (1 - a.off), 2)})
    elif a.do == "smaller":
        out = even((a.price * a.margin - a.new_price * a.new_margin) * a.months, a.new_price * a.new_margin * a.months, {"offer": f"{a.price:g} to {a.new_price:g} a month, over {a.months:g} months"})
    else:
        if min(a.offered, a.hidden) < 1 or a.offered_paying > a.offered or a.hidden_paying > a.hidden:
            sys.exit("Check the counts")
        x, y = a.offered_paying / a.offered, a.hidden_paying / a.hidden
        margin = 1.96 * sqrt(x * (1 - x) / a.offered + y * (1 - y) / a.hidden)
        gap = x - y
        out = {"paying_with_offer": round(x, 3), "paying_without": round(y, 3), "extra_kept_per_100_shown": round(gap * 100, 1), "margin_points": round(margin * 100, 1), "verdict": "The offer keeps people" if gap > margin else "The offer makes it worse" if gap < -margin else "Can't tell yet. Keep the test running."}
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
