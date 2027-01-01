#!/usr/bin/env python3
"""Compares 12 months of monthly payments with one yearly payment. Standard library only.

python annual_plan.py --monthly 50 --yearly 500 --churn 0.03 [--fee-percent 2.9 --fee-fixed 0.30] [--refunds 0.02] [--customers 200]
python annual_plan.py --monthly 50 --yearly 500 --months 10.5

--churn is the share of THIS group that leaves each month. --months is how many of the next 12 they pay for, if you know it.
"""
import argparse
import json
import sys


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--monthly", type=float, required=True)
    p.add_argument("--yearly", type=float, required=True)
    p.add_argument("--churn", type=float)
    p.add_argument("--months", type=float)
    p.add_argument("--fee-percent", type=float, default=0)
    p.add_argument("--fee-fixed", type=float, default=0)
    p.add_argument("--refunds", type=float, default=0, help="share of yearly customers refunded in full")
    p.add_argument("--customers", type=int, default=1)
    a = p.parse_args()
    if (a.churn is None) == (a.months is None):
        sys.exit("Give either --churn or --months")
    if a.churn is not None and not 0 <= a.churn < 1 or a.months is not None and not 0 < a.months <= 12 or not 0 <= a.refunds < 1:
        sys.exit("--churn and --refunds go from 0 to under 1, and --months from above 0 to 12")
    paid = lambda c: sum((1 - c) ** k for k in range(12))
    months = a.months or paid(a.churn)
    net = lambda price: price * (1 - a.fee_percent / 100) - a.fee_fixed
    if net(a.monthly) <= 0:
        sys.exit("The fees are higher than the price")
    # A refund returns the price, and the payment fee is usually kept.
    yearly = net(a.yearly) - a.refunds * a.yearly
    even = yearly / net(a.monthly)
    low, high = 0.0, 1.0
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if paid(mid) > even else (low, mid)
    gap = yearly - net(a.monthly) * months
    print(json.dumps({
        "discount": round(1 - a.yearly / (12 * a.monthly), 4), "customer_saves": round(12 * a.monthly - a.yearly, 2), "months_free": round(12 - a.yearly / a.monthly, 2),
        "months_paid_if_monthly": round(months, 2), "cash_per_customer_monthly": round(net(a.monthly) * months, 2), "cash_per_customer_yearly": round(yearly, 2),
        "difference_per_customer": round(gap, 2), "difference_total": round(gap * a.customers, 2),
        "break_even_months": round(even, 2), "break_even_monthly_churn": 0 if even >= 12 else round(low, 4),
        "mrr_change_per_customer": round(a.yearly / 12 - a.monthly, 2), "cash_in_month_one": round(yearly * a.customers, 2),
        "reads_as": "Yearly brings in more over 12 months" if gap > .005 else "Yearly brings in less over 12 months, in return for cash now" if gap < -.005 else "The same over 12 months",
        "assumes": "Everyone who switches is like the rest of the group. People who choose yearly are often the ones who would have stayed, so the real result is usually worse.",
    }, indent=2))


if __name__ == "__main__":
    main()
