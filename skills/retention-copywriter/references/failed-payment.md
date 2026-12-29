# Failed payment

## Facts needed

Amount, payment link, and what happens to the account while the invoice is open. For a final notice, the exact date access ends.

## What you may say about the cause

| What you know | What to write |
| --- | --- |
| Nothing, or a generic decline | "The payment didn't go through." Say banks don't always give a reason. |
| Expired card | "The card we have on file has expired." |
| Insufficient funds | Don't name it. "The payment didn't go through. You can try again or use another card." |
| Authentication required | "Your bank needs you to confirm this payment." Link to the confirmation page. |
| Lost or stolen card, suspected fraud | Never name it. "Please add a different payment method." |

Don't promise another automatic attempt unless the user confirms one is planned. After some declines Stripe won't charge again until there's a new payment method ([Stripe's list](https://docs.stripe.com/billing/revenue-recovery/smart-retries)).

## A sensible sequence

1. **Within a few hours:** say what happened and give the link.
2. **Day 3:** answer the likely question of why it failed, and mention other ways to pay.
3. **Two days before access ends:** give the real date and what happens then. Skip this if there's no such date.

**Stop when** the invoice is paid, voided or refunded, or the customer cancels or replies. Check the status right before each send.

## Example

> **Subject:** Your Tidewell payment didn't go through
>
> Hi Sam,
>
> We tried to renew your Tidewell subscription today, and the $49 payment didn't go through.
>
> You can pay or change your card here:
> https://billing.example.com/pay
>
> Your account keeps working for 14 days. If something looks wrong, reply and I'll look into it.
>
> Ana
