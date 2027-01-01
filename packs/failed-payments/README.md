# Failed payments skills

Recover renewals that didn't go through, and stop the next ones from failing. 6 free skills for Claude Code, Claude and other AI agents, made by [Lokuna](https://www.lokuna.com).

## Install all 6

For Claude Code, run this in your terminal:

```
claude plugin install failed-payments --marketplace ElC-byte/Lokuna-tools
```

For Cursor, Codex and other agents:

```
npx skills add ElC-byte/Lokuna-tools --skill failed-payment-emails --skill stripe-dunning-setup --skill stripe-decline-codes --skill card-expiry-emails --skill overdue-invoice-emails --skill failed-payment-analysis
```

## [Failed payment emails](../../skills/failed-payment-emails/SKILL.md)

Write the emails that get a failed renewal paid, from the first notice to the last.

- A sequence tied to your retries and grace period
- Wording for each decline reason
- A test on 6 customers, so nobody who paid gets chased

**Install only this one:**

```
claude plugin install failed-payment-emails --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> Write our first failed payment email. Product: Tidewell. $49 failed this morning and we don't know why. The account works for 14 more days. Sign it from Ana.

[Open the skill](../../skills/failed-payment-emails/SKILL.md) · [Download the zip](../../dist/failed-payment-emails.zip)

## [Stripe dunning setup](../../skills/stripe-dunning-setup/SKILL.md)

Check your Stripe retries, emails and final status, and get a list of what to change.

- Where each setting is and what to change it to
- The webhook and access mistakes to look for
- 10 sandbox tests, with what should happen in each

**Install only this one:**

```
claude plugin install stripe-dunning-setup --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> Audit our Stripe dunning. Smart Retries is on the default setting, and we cancel after the last try.

[Open the skill](../../skills/stripe-dunning-setup/SKILL.md) · [Download the zip](../../dist/stripe-dunning-setup.zip)

## [Stripe decline codes](../../skills/stripe-decline-codes/SKILL.md)

Turn a decline code into what it means, whether to retry, and what to tell the customer.

- 63 Stripe and bank codes
- A script that sorts a whole export by what to do
- A message for the customer that doesn't embarrass anyone

**Install only this one:**

```
claude plugin install stripe-decline-codes --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> This charge failed with do_not_honor. What should I do, and what do I tell the customer?

[Open the skill](../../skills/stripe-decline-codes/SKILL.md) · [Download the zip](../../dist/stripe-decline-codes.zip)

## [Card expiry emails](../../skills/card-expiry-emails/SKILL.md)

Get a card updated before the renewal, so there's nothing to recover.

- A rule for who really needs an email
- Messages for email, the app and yearly plans
- A test on 5 customers before you switch it on

**Install only this one:**

```
claude plugin install card-expiry-emails --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> A customer's card expires on March 31 and their plan renews on April 3. When do we email, and what do we say?

[Open the skill](../../skills/card-expiry-emails/SKILL.md) · [Download the zip](../../dist/card-expiry-emails.zip)

## [Overdue invoice emails](../../skills/overdue-invoice-emails/SKILL.md)

Follow up on an unpaid invoice, from a friendly reminder to a final notice.

- Five stages, from before the due date to the final notice
- Replies to the usual delays
- A test for customers who pay, promise or push back

**Install only this one:**

```
claude plugin install overdue-invoice-emails --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> Invoice 1042 for $4,800 was due on December 1. We wrote once and got no answer. Write the next email.

[Open the skill](../../skills/overdue-invoice-emails/SKILL.md) · [Download the zip](../../dist/overdue-invoice-emails.zip)

## [Failed payment analysis](../../skills/failed-payment-analysis/SKILL.md)

See what you recovered, what's still open, and which customers to contact first.

- A script that does the math from your export
- Recovery rate and time to recover, by decline reason
- What each fix could win back at most, and who to contact

**Install only this one:**

```
claude plugin install failed-payment-analysis --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> Here's our invoice export. How much did we recover last quarter, and who should I contact today?

[Open the skill](../../skills/failed-payment-analysis/SKILL.md) · [Download the zip](../../dist/failed-payment-analysis.zip)

---

[All skills](../../README.md)
