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

## Check it before it goes to the board

Try [assets/sample-mrr.csv](assets/sample-mrr.csv) to see the format. With the real file:

1. **Match it to something else.** Compare closing MRR with billing or last month's report. Explain every difference with customer IDs, not with "timing".
2. **Follow the five largest changes** back to an invoice or a plan change. In small companies, most odd months turn out to be data: a late invoice, a changed ID after a migration, or a yearly plan booked in one month.
3. **Look for pairs.** One customer "churned" and another is "new" for the same amount in the same month? It's probably one customer with a new ID.
4. **Look at who comes back.** Many returning customers after one month usually means failed payments, not loyalty.

## Go one level deeper

- **Without the largest customer:** does NRR still hold? Show both if it moves by more than a few points.
- **Where expansion comes from:** more seats, higher plans or a price rise? A price rise happens once, so don't read it as a trend.
- **What happens to customers after they shrink?** List everyone who had a contraction 3 to 6 months ago, and count how many have left since.
- **How long until it's paid back:** at this month's rate, how many new customers are needed just to replace what was lost?

Finally, give a fresh agent the table and ask for the three hardest questions an investor would ask. Answer each with a number from the file, or write "we don't know yet, and this is how we'll find out".

## For investors or a board

State the definition next to NRR and GRR. Show GRR beside NRR, since a high NRR with a low GRR means a few customers are covering for many who leave. Don't drop bad months or change definitions between reports. Don't describe a number as "best in class" without a source.

## Related skills

`churn-analyst`, `cohort-retention-analysis`, `failed-payment-analysis`.
