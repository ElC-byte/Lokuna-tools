---
name: trial-conversion-emails
description: Writes free trial emails that help people decide to pay, including the trial ending reminder, the trial expired email, an extension offer and upgrade emails based on what each person used. Use when someone asks for trial ending emails, trial expiration reminders, free trial to paid conversion, an upgrade email, or a trial nurture sequence.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Trial conversion emails

Help people on a trial make a good decision before it ends. Those who got value should find it easy to pay. Those who didn't get far need help, not a louder deadline.

## Find out

1. Trial length, and whether a card was needed to start
2. What happens at the end: charged automatically, moved to a free plan, or locked
3. Price of the plan they'd move to, and any limits
4. The action that shows someone got value
5. What happens to their data if they don't pay
6. Whether extensions are allowed

**The card question changes everything.** With a card, the end of the trial is a charge, and the reminder is a duty: they must know the date, the amount and how to cancel. Without a card, the end is a decision.

## Split people by what they did

| Group | What they need |
| --- | --- |
| **Got value** | Their own result, the price, a way to pay |
| **Started, got stuck** | Help with the step they're stuck on, maybe more time |
| **Never started** | One simple question, or a fresh start later |

Sending "Only 3 days left!" to someone who never logged in is the most common mistake in trial emails.

## Timing for a 14-day trial

| Day | Got value | Got stuck | Never started |
| --- | --- | --- | --- |
| 7 | — | Offer help with the step | "Is this still useful to you?" |
| 11 | What they've done, and the price | Offer more time, if allowed | — |
| 13 | Ends tomorrow, with facts | Ends tomorrow, with facts | — |
| 15 | Ended: how to continue, and what happens to data | Same | One last note |

Scale it for other lengths. For a 7-day trial, use days 3, 5 and 6. If a card will be charged, remind everyone, in all three groups, a few days before. Some laws and card networks require notice before a trial becomes a paid plan, so tell the user to check. Stripe can send a reminder 7 days before.

## Emails

**Before a charge**

> **Subject:** Your {{product}} trial ends on {{date}}
>
> Hi {{first_name}},
>
> Your trial ends on {{date}}. We'll then charge {{amount}} to your card ending in {{last4}}, and every {{month_or_year}} after that.
>
> If you want to stay, there's nothing to do. If not, cancel before {{date}} and you won't be charged:
>
> {{cancel_link}}
>
> {{sender}}

**Got value, no card**

> **Subject:** Keep your 3 live booking pages
>
> Hi {{first_name}},
>
> In two weeks you've set up 3 booking pages and taken 21 bookings. Your trial ends on {{date}}.
>
> To keep them running, choose a plan. Based on what you use, Starter at $19 a month covers it:
>
> {{link}}
>
> {{sender}}

Recommend the plan that fits, even if it's the cheaper one. Use only numbers the user can really pull for each person.

**Got stuck**

> **Subject:** Want another week?
>
> Hi {{first_name}},
>
> You connected your calendar but haven't published a page yet, so you haven't seen the useful part.
>
> I can add 7 days to your trial. Just reply "yes". If you tell me what's in the way, I'll help with that too.
>
> {{sender}}

**Ended**

> **Subject:** Your {{product}} trial has ended
>
> Hi {{first_name}},
>
> Your trial ended today and your booking pages are offline. We'll keep everything for 30 days, until {{date}}.
>
> Pick a plan to turn them back on: {{link}}
>
> Not for you? You don't need to do anything. If you have a minute, tell me what was missing.
>
> {{sender}}

## Text rules

- The real date, not "soon"
- The price, before the click
- No false deadline. If the trial can be extended on request, don't write "last chance".
- No discount by default. It teaches people to wait. Use one only if the user has approved it, with its end date and the price afterwards.
- What happens to their work is what people care about most. Answer it.

## Measure

Trial-to-paid by group, and paid customers still there after 90 days. A pushy sequence can raise the first and lower the second. Count trials by the week they started, once all of them have ended.

## Walk six trials through it

The two worst mistakes are "your trial is ending" to someone who paid, and a charge that nobody was warned about.

| Customer | What should happen |
| --- | --- |
| Got value, pays on day 12 | Sees their results and the price. Nothing after paying. |
| Got value, doesn't decide | Results, then the ended email |
| Stuck halfway | Help, then more time |
| Got an extension | Dates move with it. Isn't offered another. |
| Never signed in again | One question and one last note |
| Paid on the first day | Gets no trial emails at all |

If you can run code, put your emails, triggers and confirmed facts in a file like [assets/sample-sequence.json](assets/sample-sequence.json), adapt [assets/test-customers.json](assets/test-customers.json), and run:

```
python scripts/test_emails.py sequence.json customers.json
```

It shows who gets what on which day. It also flags placeholders nobody fills in, amounts and dates that aren't in your confirmed facts, pushy phrases and competing links. Fix the cause, not the test. Without code, walk through the table by hand.

**Then have someone read it cold.** Give a fresh agent only the email, not your notes, and ask it to answer as the customer: *When does it end? What will I pay, and does it happen by itself? What happens to my work?* A wrong or missing answer means the email isn't clear yet. Rewrite that sentence, and ask a new reader.

**If a card is on file, add a seventh customer** who ignores everything. They must still get a notice with the date, the amount and a way to cancel, early enough to use it.

**Check the numbers you quote.** Pull "3 booking pages" for five real accounts, including one with zero and one with a single item. "Keep your 0 booking pages" and "1 pages" both happen.

## Deliver

The group definitions with tracked events, the schedule, the emails, the stop rules (paid, cancelled, replied) and the facts to confirm. Check that no one can receive "your trial is ending" after paying.

## Related skills

`onboarding-emails`, `activation-metric`, `pricing-page-review`, `retention-copywriter`.
