---
name: failed-payment-emails
description: Writes failed payment emails and full dunning email sequences for subscription businesses, matched to the decline reason, the retry schedule and the date access ends. Use when someone asks for a failed payment email, payment declined email, dunning email, card declined message, past due notice, payment recovery sequence, or a text message about a failed renewal, even if they only say "customers' cards keep failing".
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Failed payment emails

Write the messages that get a failed subscription payment fixed without embarrassing the customer. Most people whose payment fails didn't choose to leave. The email's job is to tell them what happened, what it affects, and where to fix it.

## Before you start

If the project has a `product-context.md` file, read it first and don't ask for what it already answers. Then find out:

1. **Product, amount and renewal date.** What was the charge for?
2. **Decline reason, if known.** A code such as `expired_card` or `insufficient_funds`. If it isn't known, the email must not guess.
3. **Retry schedule.** Will the payment be tried again, and when? On Stripe, the invoice's `next_payment_attempt` holds the date.
4. **What happens to access, and when.** Does the account keep working, for how long, and what happens at the end: cancelled, paused or read-only?
5. **The link.** It should open a page where the customer can pay or change the card, ideally without signing in first.
6. **Who sends it,** and whether that person reads replies.

Ask only for what's missing and changes the message, in one list. If the user wants a draft now, write it with `{{placeholders}}` and list them after it.

## Match the message to the reason

| Reason | What to say | What to ask for |
| --- | --- | --- |
| Unknown or generic decline | "Your bank didn't approve the payment." | Try again, or use another card |
| Insufficient funds | Don't name it. Say the payment didn't go through and when you'll try again. | Nothing, if a retry is scheduled. Offer the link anyway. |
| Expired card | "The card we have on file has expired." | New card details |
| Lost, stolen or suspected fraud | Never mention it. Use the generic wording. | Another payment method |
| Authentication needed (3D Secure) | "Your bank needs you to confirm this payment." | Confirm using the link |
| Your own error, such as a processor problem | Say it was on your side. | Nothing, if you'll retry |

Naming a lack of funds or a fraud flag can embarrass or alarm the customer. In the fraud case it can also tip off someone using a stolen card.

## Build the sequence

Tie each email to an event, not only to a day count. A sequence for a 14-day grace period:

| Step | Trigger | Job | Tone |
| --- | --- | --- | --- |
| 1 | First failure, same day | Say what happened, give the link | Calm, short |
| 2 | About day 3, still unpaid | Remind, add the date access changes | Helpful |
| 3 | About day 7, still unpaid | Offer help from a person | Personal |
| 4 | 1 to 2 days before access changes | State the date and what will happen | Clear, not threatening |
| 5 | Access has changed | Say it, and how to come back | Warm, brief |

Adjust the days to the user's real grace period. For a seven-day period, drop step 3. For annual plans or large accounts, replace step 3 with a personal note from an account owner, and look for a finance contact.

Read [references/sequence.md](references/sequence.md) for complete emails, text messages and variations for each step.

## Write each email

- **Subject:** name the product and the problem. "Your Tidewell payment didn't go through" beats "Action required".
- **First sentence:** what happened, which product, how much.
- **Second:** what it affects today. If nothing has changed yet, say so, because that's what people worry about.
- **One link,** on its own line. No upsells, no newsletter footer, no second button.
- **Close:** a person's name if someone reads the replies.
- 40 to 110 words. Plain text or a very light design.

**Example, step 1, reason unknown**

> **Subject:** Your Tidewell payment didn't go through
>
> Hi Sam,
>
> We couldn't take today's $49 payment for Tidewell. Your bank didn't tell us why.
>
> Your account is still working, and it will until March 14. You can pay or use another card here:
>
> {{payment_link}}
>
> If something looks wrong, reply and I'll look into it.
>
> Ana

## Stop rules

Give these with every sequence. Without them, people who already paid get chased.

- Stop at once when the invoice is paid, voided or refunded.
- Stop when the customer cancels, replies or opens a dispute. A person takes over.
- Check the invoice status right before each send, not only when the sequence starts.
- One thread per customer. If two invoices failed, combine them.

## Common mistakes

- "Your account has been suspended" when it hasn't.
- Saying "we'll try again" when the decline can't be retried. See the `stripe-decline-codes` skill.
- Sending your own emails while Stripe's built-in failed payment emails are also on. Pick one.
- A link to a login page, when the person who pays isn't the person who logs in.
- Asking for card details by reply. Never do this.

## Is it marketing?

A message about a payment the customer owes is normally a service message. Adding a promotion can turn it into marketing, which needs consent and an unsubscribe link. Keep promotions out. Rules vary by country, so tell the user to check their own.

## Send it to six customers on paper first

Dunning goes wrong in the timing more often than in the words: someone pays at noon and gets a warning at one.

| Customer | What should happen |
| --- | --- |
| Retry worked the next day | Gets the first notice, nothing after |
| Pays from the reminder | Never sees the last notice |
| Never opens anything | Gets all four, on the right days |
| Cancels while the payment is open | Stops at once |
| Replies that the bank is fixing it | A person takes over |
| Opens a dispute | No more emails, because they can hurt your case |

If you can run code, put your emails, triggers and confirmed facts in a file like [assets/sample-sequence.json](assets/sample-sequence.json), adapt [assets/test-customers.json](assets/test-customers.json), and run:

```
python scripts/test_emails.py sequence.json customers.json
```

It shows who gets what on which day. It also flags placeholders nobody fills in, amounts and dates that aren't in your confirmed facts, pushy phrases and competing links. Fix the cause, not the test. Without code, walk through the table by hand.

**Then have someone read it cold.** Give a fresh agent only the email, not your notes, and ask it to answer as the customer: *Am I still able to use the product? Until when? What do I press?* A wrong or missing answer means the email isn't clear yet. Rewrite that sentence, and ask a new reader.

**Then test the awkward ones by hand:** two invoices open at once, a customer in another currency, an annual plan ten times the usual amount, and a person who pays but can't sign in. For each, say which email they get and whether every word is still true.

## Deliver

For each step: **Send when**, **Subject** (two options), **Message**, **Stop if**. Then a short list of placeholders to fill and facts you assumed.

Before you answer, check that every date and amount came from the user, that no email guesses the reason, and that each would still make sense if it arrived a day late.

## Related skills

`stripe-dunning-setup` for retries and settings, `stripe-decline-codes` for a specific code, `card-expiry-emails` to prevent the failure, `failed-payment-analysis` to measure recovery.
