---
name: stripe-dunning-setup
description: Sets up or audits failed payment recovery in Stripe Billing, covering Smart Retries, custom retry schedules, customer emails, the customer portal, webhooks and what happens when every retry fails. Use when someone asks about Stripe dunning, Smart Retries settings, past_due or unpaid subscriptions, invoice.payment_failed webhooks, grace periods, or how to reduce involuntary churn on Stripe.
---

# Stripe dunning setup

Work through the parts of Stripe that decide whether a failed renewal is recovered: retries, emails, the page where the customer pays, and the final outcome. Leave the user with a checked configuration and a list of changes.

## Ground rules

- Never ask for a Stripe secret key, and never print one you find. If you have Stripe tools or an MCP connection, use read-only calls to look.
- Don't change live billing settings yourself. Give the setting, the value and the reason, and let the user apply it, or ask for clear approval first.
- Stripe changes its settings and docs. The facts here were checked in December 2026. Open the linked page if something looks different.

## 1. Record the current setup

Ask for, or read, these six things. Put the answers in a table with "Unknown" where nobody knows. The unknowns are usually the problem.

| Area | What to find out |
| --- | --- |
| Retries | Smart Retries or a custom schedule? How many tries, over how long? |
| After the last retry | Is the subscription cancelled, marked unpaid, or left past due? |
| Emails | Which Stripe customer emails are on? Is another tool sending too? |
| Payment page | Where does the link go? Can someone pay without signing in? |
| Access in the app | What does the product do on `past_due`, `unpaid` and `canceled`? |
| Ownership | Who sees a failed payment for a large account? |

## 2. Set the retries

Stripe's [Smart Retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries) chooses the time of each try. New accounts start with it on, at up to 8 tries within 2 weeks. The period can be 1 week, 2 weeks, 3 weeks, 1 month or 2 months.

- **Monthly plans:** two to three weeks is a sensible start. A longer period can overlap the next renewal, so the customer owes twice.
- **Annual plans:** a longer period is reasonable, because there's more at stake and finance teams move slowly.
- **Custom schedule:** choose it only for a reason you can state, such as a contract term.
- Different customer groups can have different retry rules through Stripe's automations.

Know when Stripe **won't** retry: there's no payment method, the bank sent a hard decline code, the card was issued in India, or the payment method doesn't support it. For those customers, the email is the only way to recover the payment.

**A mistake that wastes retries:** Stripe retries the payment method in this order: the subscription's default, the subscription's default source, the customer's default, then the customer's legacy source. If the customer updates a card and your code saves it only on the customer, a subscription with its own default keeps failing on the old card. Update the field the failed payment used.

## 3. Choose what happens at the end

| Choice | Fits when | Watch for |
| --- | --- | --- |
| Cancel the subscription | Self-serve plans | The customer must start again. Plan a win-back email. |
| Mark it unpaid | You want the account kept but closed off | Invoices keep being created. Decide who cleans them up. |
| Leave it past due | Contracts handled by a person | Access can continue forever unless your app checks |

Match the app to the choice. A common gap: Stripe says `past_due` for weeks while the product only checks for `active`, so paying customers are locked out on the first failure. The reverse also happens, and accounts run free for months.

## 4. Set the emails

Stripe can send emails for failed payments, expiring cards, upcoming renewals, trials ending and payments that need confirmation, from the [customer email settings](https://docs.stripe.com/billing/revenue-recovery/customer-emails).

- Use Stripe's emails if nobody will maintain your own. They're better than nothing and take minutes.
- Use your own when tone, language or timing matters. Then turn off the matching Stripe email so customers don't get two.
- Keep the payment confirmation email (3D Secure) on. Without it, those customers can't finish paying.

Write the text with the `failed-payment-emails` skill.

## 5. Handle the events

If the product or another tool reacts to payments, check that these are handled:

| Event | Do this |
| --- | --- |
| `invoice.payment_failed` | Record the failure, the decline code and `next_payment_attempt`. Start the messages. |
| `invoice.payment_action_required` | Send the customer the page where they confirm |
| `invoice.paid` | Stop the messages. Restore access. |
| `customer.subscription.updated` | Follow the status, for example from `active` to `past_due` |
| `customer.subscription.deleted` | End access on the date you promised |

Verify webhook signatures, make handlers safe to run twice, and don't rely on the order of events. If `next_payment_attempt` is empty, no retry is planned, so don't tell the customer there will be one.

## 6. Test it

Use a Stripe sandbox and a test clock, never a real customer.

1. A renewal that fails, then succeeds on a retry.
2. A renewal that fails until the end. Check the final status and access.
3. A customer who updates their card in the middle. Does the open invoice get paid?
4. A payment that needs confirmation.
5. A customer who cancels while past due. The messages must stop.

## Know the right answer before you test

[references/tests.md](references/tests.md) has ten sandbox tests with what should happen in Stripe, in the app and in the customer's inbox. Fill in the business's own choices first. If you decide after the test what "right" is, everything passes.

## Trace three real failures

Settings show what should happen. Take three real invoices from the last 90 days, read only: one that was recovered, one that was lost, and one still open. For each, write a timeline:

```
Failed → code → each retry → each email (Stripe's and yours) → card changed? → final status → access on that day
```

This finds what a settings review can't: two emails on the same day, a new card saved in the wrong place, a retry after the customer cancelled, or access that stayed on for months. If the timeline and the settings disagree, believe the timeline.

**Then challenge your list of changes.** Ask of each: which of the three failures would this have changed? If none, move it down. End with the one change to make this week, and the number to look at in 30 days.

## Deliver

```
## Current setup
Table from step 1, with unknowns marked.

## Changes, most important first
| Change | Where in Stripe | Now | Suggested | Why |

## App and webhook fixes
What to change in code, with the event or status involved.

## Test plan
The five tests, with the expected result for this business.

## Decisions for you
Choices only the business can make, such as the length of the grace period.
```

Don't promise a recovery rate. Nobody can know it from settings. Suggest measuring before and after with `failed-payment-analysis`.

## Related skills

`failed-payment-emails`, `stripe-decline-codes`, `card-expiry-emails`, `failed-payment-analysis`.
