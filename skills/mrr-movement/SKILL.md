---
name: mrr-movement
description: Calculates MRR movements from a monthly customer revenue CSV, splitting change into new, expansion, contraction, churned and returning revenue, with gross and net revenue retention for each month. Use when someone asks for an MRR waterfall or MRR bridge, NRR, GRR, expansion or contraction revenue, "why did MRR drop", or numbers for a board or investor update.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# MRR movement

Explain why recurring revenue changed from one month to the next, in numbers that add up.

## Definitions

For each customer, compare MRR at the end of last month with the end of this month.

| Movement | Last month | This month |
| --- | --- | --- |
| New | 0, and never paid before | Above 0 |
| Returning | 0, but paid before | Above 0 |
| Expansion | Above 0 | Higher |
| Contraction | Above 0 | Lower, still above 0 |
| Churned | Above 0 | 0 |

**Closing MRR = opening + new + returning + expansion − contraction − churned.** If that doesn't hold, stop and find out why.

**Gross revenue retention (GRR)** = (opening − contraction − churned) ÷ opening. It can't go over 100%.

**Net revenue retention (NRR)** = (opening + expansion − contraction − churned) ÷ opening. New and returning customers are left out.

These are the usual definitions, but companies differ. Write yours down and keep it. Always say whether a rate is monthly or yearly. A yearly NRR compares the same customers twelve months apart. It isn't a monthly rate multiplied by twelve.

## What counts as MRR

Include the monthly value of active, paid, recurring plans. Yearly plans count as a twelfth of the yearly price. Leave out one-time fees, usage that varies, taxes, free trials and unpaid pilots. Subtract recurring discounts.

Ask how the user treats these, since they often explain why two reports disagree: past due customers, paused plans, usage-based charges, discounts that end, and several currencies. For currencies, use one fixed exchange rate for all months, or exchange rates will look like expansion.

## Calculate

You need one row per customer per month: `customer_id, month, mrr`, with the month as `2026-11`.

```
python scripts/mrr_movement.py mrr.csv
```

Map other names with `--id`, `--month` and `--mrr`. A customer with no row for a month counts as zero that month. The script checks that each month adds up and lists the largest changes. If a whole month is missing, it stops, because every customer would look churned.

If you only have a subscription export, build the monthly table first and show the user a few rows to confirm. Don't estimate MRR from plan names.

## Explain it

1. **Start with the largest movement,** not the total. "MRR grew $4,200" hides $9,000 of new revenue and $4,800 of losses.
2. **Name the customers behind it,** by ID. In a small business, one account often explains the month.
3. **Separate chosen cancellations from failed payments** if the data allows. The fixes are different.
4. **Look at contraction.** Customers often move to a smaller plan before they leave.
5. **Compare with several earlier months.** One month is noise when there are few customers.

## Report

```
## Summary
Opening, closing, the change, and the biggest reason.

## MRR movement
| Month | Opening | New | Returning | Expansion | Contraction | Churned | Closing |

## Retention
| Month | GRR | NRR | Customers at start | Customers lost |

## Largest changes
| Customer | Movement | Amount |

## Definitions and data notes
```

For a chart, use a bridge for one month, or stacked bars above and below zero for several.

## For investors or a board

State the definition next to NRR and GRR. Show GRR beside NRR, since a high NRR with a low GRR means a few customers are covering for many who leave. Don't drop bad months or change definitions between reports. Don't describe a number as "best in class" without a source.

## Related skills

`churn-analyst`, `cohort-retention-analysis`, `failed-payment-analysis`.
