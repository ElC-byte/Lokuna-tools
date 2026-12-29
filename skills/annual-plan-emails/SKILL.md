---
name: annual-plan-emails
description: Writes emails and in-app messages that invite monthly customers to switch to yearly billing, works out the discount and cash effect, and picks who to ask and when. Use when someone asks about an annual plan upgrade email, monthly to annual conversion, a yearly discount, prepay offers, or improving cash flow with annual billing.
---

# Annual plan emails

Invite the right monthly customers to pay yearly, with clear math and no pressure.

## Is it a good idea?

A yearly plan brings cash early and removes eleven chances for a payment to fail. It also costs you the discount, delays learning that a customer is unhappy, and can lead to refund requests. Work through it with the user's numbers:

- **Yearly price** = monthly × 12 × (1 − discount). "Two months free" is 16.7% off.
- **Worth it when** the discount is smaller than what you'd lose from customers leaving during the year. If a monthly customer pays for *n* months on average in a year, monthly billing brings in monthly × *n*. The yearly price should be at least that, or you're paying people to stay who already do.

> **Example.** $50 a month, and customers in this group pay for 10.5 months of the next 12 on average. Monthly brings in $525. Yearly with two months free brings in $500, all at once. You give up $25 for each customer to have the cash now. Whether that's worth it is the user's call.

Use the average for the group you'd ask, not for all customers. Long-time customers leave less, so the discount costs more with them. Refunds lower the result too.

Remember that cash received isn't revenue earned. A yearly payment is recognized over twelve months. MRR goes **down** by the discount.

## Who and when

**Ask:** customers who have been around for several months, use the product regularly, and have no open problem.

**Don't ask:** new customers in their first weeks, anyone with falling use, an open complaint, a recent failed payment or a pending cancellation.

**Good moments**

| Moment | Why |
| --- | --- |
| After 3 to 6 paid months | They know what they're buying |
| Right after a good result or an upgrade | The value is clear |
| Before a price increase | They can keep the current price. Only if it's true. |
| Near their budget or tax year-end | Useful for business customers. Ask when it is. |

## Emails

**Main**

> **Subject:** Pay yearly and save $100 on {{product}}
>
> Hi {{first_name}},
>
> You've used {{product}} since {{month}}, so here's a way to pay less for it.
>
> If you switch to yearly billing, you pay $500 once instead of $50 a month. That saves you $100 over the year.
>
> Switch here: {{link}}
>
> It renews every year on the same date, and we'll remind you 30 days before. {{refund_sentence}} If you'd rather stay monthly, nothing changes.
>
> {{sender}}

`{{refund_sentence}}` states the real policy, for example "If you cancel in the first 30 days, we refund it in full." If there are no refunds, say that.

**Before a price increase**

> **Subject:** Keep your current price for another year
>
> Hi {{first_name}},
>
> On April 1, Pro goes from $49 to $59 a month. If you switch to yearly before then, you keep today's price for 12 months: $490 in total.
>
> {{link}}
>
> After that, the yearly price at the time applies.
>
> {{sender}}

**In the product, on the billing page**

> **Save $100 a year.** Pay $500 yearly instead of $50 a month. [Switch to yearly]

The billing page is the best place for this. People there are already thinking about what they pay. Don't block other screens with it.

**When someone needs approval**

> Need to send this to finance? Here's a PDF quote with the yearly price and terms: {{link}}

## Text rules

- Savings in money, not just a percentage
- The full amount charged today, before the click
- When it renews and at what price
- What happens if they cancel early
- One email and one follow-up. Then leave it on the billing page.

## Billing details to confirm

How the unused part of the current month is credited, whether the next charge date changes, what happens when seats are added mid-year, and whether the discount returns at renewal. In Stripe, preview the invoice before switching, because changing the billing period charges right away in most setups.

## Measure

Compare with a random group that wasn't asked. Look at how many switched, refunds within 60 days, and total cash collected from both groups after 12 months. Many who switch would have stayed anyway.

## Deliver

The math with the user's numbers and any assumptions marked, who to ask and who to leave out, the emails, the billing page text, and what to confirm in billing.

## Related skills

`pricing-page-review`, `price-increase-emails`, `renewal-reminder-emails`, `mrr-movement`.
