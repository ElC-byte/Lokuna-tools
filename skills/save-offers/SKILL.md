---
name: save-offers
description: Chooses and writes save offers for customers who are cancelling, such as a pause, smaller plan, discount, extension or extra help, with the math, the rules and a test plan. Use when someone asks about retention offers, a cancellation discount, a pause subscription option, a downgrade offer, "how do we stop customers from cancelling", or whether a discount is worth it.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Save offers

Pick an offer that fixes the reason a customer is leaving, check that it's worth it, and write it honestly.

## Ask for

The reason the customer is leaving, price and gross margin, monthly or annual, tenure, what the billing system can do, and what has been offered before. Find out who approves offers. Until they do, everything here is a proposal.

## Match the reason

| Reason | First choice | Why |
| --- | --- | --- |
| Budget is tight | Smaller plan | Lower price, less product. It teaches nobody to threaten to leave. |
| Not using it now | Pause | They keep their setup, and you keep the relationship |
| Never got it working | Help from a person | A cheaper product that doesn't work still doesn't work |
| A bug or outage | A fix and a fair credit | Repair first, credit second |
| Missing feature | The truth, and a message if it ships | A discount doesn't add the feature |
| Better price elsewhere | A yearly price, or let them go | Matching prices for everyone who asks lowers your price |
| Business closed or changed | Nothing | Respect it. Make leaving easy. |

If no reason is known, offer nothing or a pause. Don't lead with a discount.

## Check the math

**Discount.** Compare what you give up with what you gain. For a price *P*, discount *d* over *m* months and a gross margin *g*:

- Cost for each person who would have stayed anyway: *P × d × m*
- Gain for each person who truly stays because of it: *(P × (1 − d) − cost to serve) × m*, then *P × g* for every month after

The part people forget is the first line. Some who accept were never going to leave. Work through it with the user's own numbers, and show the break-even: of 100 people who accept, how many must be real saves?

> **Example.** $100 a month, 80% margin, 30% off for 3 months. Someone who would have stayed anyway costs you $90. A real save who leaves right after the discount brings in ($70 − $20) × 3 = $150. So you break even when 38 of every 100 who accept are real saves (90 ÷ 240).

**Pause.** Costs little, but a pause without an end date is a slow cancellation. Set a length and a restart date.

**Smaller plan.** Check that it covers what the customer uses. If they'd hit a limit in week one, it isn't a solution.

## Set the rules

Write these down before launch:

- Who can get it, and how often. Once a year for each customer is a common limit.
- How long it lasts, and the price afterwards
- Whether a person can offer it by hand
- What support says to someone who asks because a friend got it
- When you'll stop the offer

## Write it

Say what it is, what it costs, how long it lasts and what happens next. Always include a clear way to decline.

**Pause**

> **Take a break instead?**
> We'll stop charging you until June 1. Your projects stay exactly as they are. We'll email you a week before your plan starts again, and you can cancel any time.
>
> [Pause until June 1]  [Continue cancelling]

**Smaller plan**

> **Basic might be enough.**
> You used 3 projects last month. Basic covers 5 and costs $19 instead of $49. You'd lose shared reports.
>
> [Switch to Basic]  [Continue cancelling]

**Discount**

> **Stay for $35 a month until September.**
> That's 30% off for 3 months. After that it goes back to $50, and we'll remind you first.
>
> [Use the discount]  [Continue cancelling]

**Help**

> **Can we fix it with you?**
> Lena on our team can set up your import on a 20-minute call this week.
>
> [Pick a time]  [Continue cancelling]

Don't write "last chance", "exclusive" or "only today" unless it's true. If the customer declines, don't show a second, better offer. People learn to say no twice, and they tell others.

## Set it up in billing

- **Stripe pause:** `pause_collection` stops charges but keeps the subscription `active`, so your app must limit access itself. Choose `void` for months you won't charge, and set `resumes_at` for the end date. Without it, the pause lasts until someone ends it. [Stripe's guide](https://docs.stripe.com/billing/subscriptions/pause-payment).
- **Stripe discount:** use a coupon with `duration: repeating` and a number of months. `forever` means forever.
- **Before a price goes back up or a pause ends:** send a reminder. In some places it's required.

## Measure

Judge an offer by who is still paying full price 90 days after it ends, not by how many accepted. Keep a random group that sees no offer. Without one, you can't tell a real save from someone who would have stayed.

## Let the script do the sums

```
python scripts/offer_math.py discount --price 100 --off 0.30 --months 3 --margin 0.80
python scripts/offer_math.py smaller --price 49 --new-price 19 --margin 0.80 --new-margin 0.70 --months 12
```

`real_saves_needed_per_100` is the number to discuss: of 100 people who accept, how many must be people who'd otherwise have left? Run it for two or three offers, and once with a worse margin. If the answer is above 50, the offer needs strong proof before it goes to everyone.

## Try to abuse it

Every offer gets shared. Before launch, go through these as a customer who wants the most for the least:

1. Cancel every month to get the discount again
2. Accept the pause, and keep using the product
3. Take the discount, then switch to yearly at the lower price
4. Take the smaller plan with too much data for it
5. Accept, then cancel the next day. Is there a refund?
6. Open a second account
7. Post a screenshot of the offer in a forum

For each one, write what happens today and the rule that stops it. If a rule would also punish honest customers, accept the small loss.

## Judge the test

Show the offer to a random half. Count who is paying full price 90 days after it ends, in **both** halves:

```
python scripts/offer_math.py result --offered 200 --offered-paying 92 --hidden 200 --hidden-paying 70
```

Only call it a win if the verdict says so. "62% accepted" isn't a result.

## Deliver

The recommended offer for each reason, the math with the user's numbers, the rules, the text, the billing settings, and the test. State which numbers are assumptions.

## Related skills

`cancel-flow-design`, `exit-survey-questions`, `cancellation-reason-analysis`, `annual-plan-emails`.
