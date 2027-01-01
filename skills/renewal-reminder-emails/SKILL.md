---
name: renewal-reminder-emails
description: Writes subscription and contract renewal reminder emails, from an automatic yearly renewal notice to a business renewal conversation, with dates, price changes, value recap and an easy way to change or cancel. Use when someone asks for a renewal reminder, annual renewal email, auto-renewal notice, contract renewal email, or how to prevent surprise renewals and refund requests.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Renewal reminder emails

Make sure nobody is surprised by a renewal. A clear reminder loses a few customers who had forgotten about you. A surprise charge loses them too, along with a refund, a dispute fee and their goodwill.

## Ask for

Renewal date, amount, term, whether it renews automatically, the price now and after, the notice period in the contract, how to change or cancel, what the customer used this year, and who should receive it. For yearly plans, that's often someone in finance as well as the user.

## Which kind?

| Kind | Tone | Goal |
| --- | --- | --- |
| Automatic yearly renewal, self-serve | A short notice | No surprises |
| Yearly contract with an account owner | A conversation | Agree on next year early |
| Monthly plan | Usually nothing | A receipt is enough, unless a law says otherwise |

## Timing

**Automatic yearly renewal**

- About 30 days before: the notice
- 7 days before: a short reminder, especially for larger amounts
- Right after: the receipt

**Contract**

- 90 to 120 days before: a review of how it's going
- 60 days before: the proposal
- 30 days before, or ahead of the notice deadline: agree and sign

Several laws set a window for renewal notices, and it can depend on the length of the term. Confirm the dates for the customer's location, and the notice clause in the contract. The `click-to-cancel-audit` skill has starting points.

## Automatic renewal

> **Subject:** Your {{product}} plan renews on {{date}} for {{amount}}
>
> Hi {{first_name}},
>
> Your yearly {{plan}} plan renews on {{date}}. We'll charge {{amount}} to the card ending in {{last4}}.
>
> Want to keep it? There's nothing to do.
>
> Want to change plans, switch cards or cancel? You can do it here until {{last_day}}:
>
> {{manage_link}}
>
> {{sender}}

Date and amount belong in the subject. Put the way to cancel in the same email, at the same size as everything else.

**If the price changes,** say it in the second sentence: "The price goes from $480 to $540 a year." Don't put it at the end. For the full explanation, use `price-increase-emails`, and send that first.

**If they barely used it,** consider: "You used 2 of your 10 seats this year. The Team plan would cost $240 less." It costs money now and prevents a refund request later. It's the user's decision, so suggest it instead of adding it.

## Contract renewal

**First message, 90 to 120 days before**

> **Subject:** Planning next year with {{product}}
>
> Hi {{first_name}},
>
> Your agreement runs until {{date}}. Before we talk about renewing, I'd like to hear how it's working for you.
>
> From our side, this year {{fact_1}} and {{fact_2}}. What's worked well, and what would you change?
>
> Do you have 20 minutes in the week of {{week}}?
>
> {{sender}}

Use facts from the customer's own account. If you don't have any, leave the sentence out.

**Proposal, 60 days before**

> **Subject:** {{company}} and {{product}}: renewal for {{year}}
>
> Hi {{first_name}},
>
> Here's the proposal for next year:
>
> - Term: {{term}}
> - Seats or usage: {{quantity}}, based on {{basis}}
> - Price: {{price}} (this year: {{current_price}})
> - What changes: {{changes}}
>
> The agreement asks for a decision by {{notice_date}}. Who else needs to see this?
>
> {{sender}}

**When they go quiet,** ask one concrete question: "Is this still waiting on legal, or has something changed?"

## Handle the replies

| Reply | Response |
| --- | --- |
| "We need a lower price" | Ask what changed. Trade for something: a longer term, fewer seats, payment up front. |
| "We hardly use it" | Offer the size that fits. Find out why before the call. |
| "We're looking at others" | Ask what they need that they don't have. Help them compare honestly. |
| "We forgot, and it renewed" | See `refund-replies` |

## Measure

Renewal rate by term and plan, refund requests and disputes in the 30 days after renewal, and how many contracts were settled before the notice date.

## Walk five renewals through it

A renewal notice is a promise about a date and an amount. Test the cases where one of them changes.

| Customer | What should happen |
| --- | --- |
| Wants to stay | 30 days, 7 days, receipt |
| Cancels from the first notice | Nothing more, and no charge |
| Cancelled months ago | Nothing at all |
| Moved to monthly | No yearly reminder |
| The card fails on the day | No receipt. The failed payment emails start. |

If you can run code, put your emails, triggers and confirmed facts in a file like [assets/sample-sequence.json](assets/sample-sequence.json), adapt [assets/test-customers.json](assets/test-customers.json), and run:

```
python scripts/test_emails.py sequence.json customers.json
```

It shows who gets what on which day. It also flags placeholders nobody fills in, amounts and dates that aren't in your confirmed facts, pushy phrases and competing links. Fix the cause, not the test. Without code, walk through the table by hand.

**Then have someone read it cold.** Give a fresh agent only the email, not your notes, and ask it to answer as the customer: *How much, on which day, from which card? How do I stop it? By when?* A wrong or missing answer means the email isn't clear yet. Rewrite that sentence, and ask a new reader.

**For contracts, count back from the notice deadline,** not from the renewal date. If the contract says 60 days, a reminder at 30 days is too late for the customer to act on, and they'll notice.

**Check five real renewals** in billing against the email: price, tax, seats added during the year, a discount that ends, and the currency.

## Deliver

The schedule with real dates, each email, who gets it, the facts to confirm, and a warning if a notice date has already passed.

## Related skills

`price-increase-emails`, `annual-plan-emails`, `card-expiry-emails`, `customer-health-score`.
