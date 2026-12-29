# Definitions

State the period, the cohort and the denominator next to every number.

**Cohort.** Paying customers active at the start of the period: started before the start date, and not cancelled before it. Anyone who joins during the period is left out of both sides of the calculation.

| Metric | Formula |
| --- | --- |
| Customer churn rate | cohort customers who cancelled during the period ÷ cohort customers |
| Gross revenue churn | MRR lost to cancellations ÷ cohort MRR at the start |
| Gross revenue retention (GRR) | (starting MRR − cancelled MRR − downgraded MRR) ÷ starting MRR |
| Net revenue retention (NRR) | (starting MRR − cancelled MRR − downgraded MRR + upgraded MRR) ÷ starting MRR |

- GRR never goes above 100%. NRR can.
- New customers' MRR is never part of NRR.
- Some companies include downgrades in gross revenue churn. Here it covers cancellations only, and downgrades show up in GRR.
- Periods run from the start date up to, and not including, the end date.
- A monthly rate multiplied by 12 is not an annual rate. If someone needs one, use `1 − (1 − monthly rate)^12` and say it assumes the rate stays the same.
- A subscription set to cancel later counts as churn on the day it ends, unless the person tracks it differently.
