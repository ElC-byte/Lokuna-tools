---
name: cohort-retention-analysis
description: Builds a customer or revenue retention cohort table from a CSV of start and cancel dates, explains the retention curve and compares signup groups fairly. Use when someone asks for a cohort analysis, retention curve, retention table, survival by signup month, "are newer customers staying longer", or how long customers stay.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Cohort retention analysis

Group customers by when they started, follow each group over time, and answer one question: is retention getting better, and where do people leave?

A single churn rate mixes new and old customers, so it can improve just because fewer people signed up. Cohorts take that effect out.

## What you need

One row per customer with an ID, a start date and an end date, blank for people who are still customers. Optional: a segment such as plan or channel.

Decide these with the user before calculating, because they change the answer:

| Decision | Options |
| --- | --- |
| Start date | First payment (usual) or signup. Mixing trials with paying customers makes early retention look poor. |
| End date | When access or payment ended, not when they clicked cancel. If the file only has the click, say so. |
| People who came back | One customer with a gap, or a new customer. Pick one and apply it to everyone. |
| Plans | Monthly and annual customers in separate tables. An annual customer can't leave in month 3, so mixing them hides everything. |

## Calculate

```
python scripts/cohorts.py customers.csv --as-of 2026-12-31 --by plan
```

Default columns are `customer_id, started_at, cancelled_at`. Map others with `--id`, `--started` and `--cancelled`. `--by` makes a separate table for each value of a column.

The script counts months from each customer's own start date, so everyone gets the same length of time. A customer who starts on January 20 completes month 1 on February 20. It only shows a cell when **every** customer in that cohort has had time to reach it. That blank corner is correct. Filling it with partial data is the most common cohort mistake, because it makes the newest groups look worse than they are.

Without code, use the same rules by hand for a small file and show the working. For a large file, tell the user it needs a spreadsheet or a script.

## Read the table

1. **Down a column.** Compare month 3 for each cohort. This is the fair way to ask "are we getting better?"
2. **Along a row.** Where is the biggest drop? A drop in month 1 points to a gap between what people expected and what they got. A drop at month 12 is often a yearly renewal.
3. **The shape.** A curve that flattens means a group of customers sticks. One that keeps falling at the same rate means people leave whatever their age, and no loyal group is forming.
4. **An odd cohort.** Look for a launch, promotion, price change or outage that month before you explain it any other way.

**Size matters.** In a cohort of 12, one customer is 8 points. Show the count in every row, don't draw conclusions from cohorts under about 30, and combine months into quarters when they're small.

## Compare two groups fairly

Compare the same month of life with enough customers in both. Look for other differences: if the "good" channel also sold more annual plans, the plan may explain it. Say "customers from X stayed longer", not "X makes customers stay".

## Revenue cohorts

For revenue, use MRR at the start and at each month from the same customers. The result can go over 100% when customers upgrade. Show it next to customer retention, not instead of it, since a few large upgrades can hide many people leaving. The `mrr-movement` skill has the definitions.

## Report

```
## Answer
Is retention improving? One sentence, with the two numbers and cohort sizes behind it.

## Retention by signup month
| Cohort | Customers | Month 1 | Month 2 | Month 3 | … |

## What stands out
Up to three points, each with the cells it comes from.

## How it was calculated
Start and end dates, who was left out, the as-of date.

## What to check next
One or two things, each with how to check it.
```

If you make a chart, use lines for retention by month of life with at most five cohorts, labelled directly, and start the axis at 0%.

## Check it before you share it

Try the script on [assets/sample-customers.csv](assets/sample-customers.csv) first if you want to see what a good result looks like. Then, with the real file:

1. **Follow three customers by hand:** one who started on the 31st, one who left on the last day of a month, and one who came back. Are they in the cells you'd expect?
2. **Add up a column.** The customers in month 0 must equal everyone who started.
3. **Check the edge.** The last cell in each row should be a month that everyone in the cohort has finished.
4. **Move the end date** back by a month. Older cells shouldn't change. If they do, something is being counted that hadn't happened yet.

## Say whether the change is real

"Month 3 went from 71% to 78%" needs one more line. With 60 customers in each group, that's about 4 people. Before you call it better:

- Give the difference in **customers**, not only points
- Look for the same change in the neighbouring cohorts. One good month is luck more often than not.
- Check the mix: did the newer group have more yearly plans, larger teams or a different country? Compare within one plan.
- Write down what else changed at that time, and which of it could explain this

Then ask a fresh agent to explain the table without your summary. If it reads a different story from the same numbers, both go in the report.

**End with one thing to do.** Early drop: `activation-metric`. Drop at a renewal: `renewal-reminder-emails`. A steady loss at every age: `customer-interviews`, since it's about the value and not a moment.

## Don't

- Predict lifetime from a few months of data, or extend the curve
- Call a rate "good" or "industry standard" without a source the user can open
- Average cohort percentages. Add up the customers instead, because cohorts differ in size.

## Related skills

`churn-analyst` for one period, `activation-metric` for early drops, `mrr-movement` for revenue, `cancellation-reason-analysis` for the reasons.
