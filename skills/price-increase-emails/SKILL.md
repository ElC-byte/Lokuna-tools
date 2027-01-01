---
name: price-increase-emails
description: Plans and writes price increase announcements for existing customers, as an email or formal letter, with the reason, timing, choices, replies to complaints and a rollout plan. Use when someone asks for a price increase email, price increase letter, a new pricing announcement, grandfathering old customers, or how to raise prices without losing customers.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Price increase emails

Tell customers about a new price so clearly that nobody has to reply to understand it. People accept higher prices more easily than surprises or excuses.

## Ask for

1. Old and new price, per month or per year, for each affected plan
2. The date it starts **for this customer**: often the next renewal after a certain day
3. The true reason
4. What customers can do: keep the old price for a time, move to another plan, pay yearly, cancel
5. How much notice the contract and local rules ask for
6. How many customers are affected, and by how much. Look for anyone with a very large increase.

If the user hasn't settled the reason or the choices, help with that first. The writing can't fix an unclear decision.

## Before writing, check the plan

- **Large increases.** List the customers whose bill goes up the most. Contact them personally, or spread it over two steps.
- **Yearly customers** normally keep their price until renewal. Say so.
- **Special promises.** Search old emails, contracts and the pricing page for "forever", "locked in" and "lifetime". Breaking one costs more than it earns.
- **Notice.** 30 days is a common minimum for monthly plans, and 60 to 90 days is kinder for larger or yearly customers. Contracts and laws can require more.
- **Support** needs the answers below before the first email goes out.

## The email

> **Subject:** Your Tidewell price changes on April 1
>
> Hi {{first_name}},
>
> From April 1, your Pro plan will cost $59 a month instead of $49.
>
> We're raising it because {{true_reason}}. It's our first change since {{year}}.
>
> Here's what you can do:
>
> - **Stay on Pro.** Nothing to do. The first payment at the new price is on {{date}}.
> - **Pay yearly by March 31** and keep today's price for a year: {{link}}
> - **Move to Starter** for $19 a month: {{link}}
> - **Cancel** any time before {{date}}: {{link}}
>
> If this causes a problem, reply and tell me. I'll read it.
>
> {{sender}}, founder

**Order matters:** what changes, when, how much, why, choices. Put both prices in the first two sentences and the word "price" in the subject. "An update to your plan" makes people feel tricked when they open it.

## The reason

| Say | Don't say |
| --- | --- |
| "We've added X and Y since you joined, and the old price no longer covers the work" | "To continue providing world-class service" |
| "Our costs for {{thing}} have gone up" | "Due to market conditions" |
| "We priced it too low when we started" | A list of twelve features they didn't ask for |

One or two sentences. Only the true reason. Don't mention features the customer can't use.

## Formal letter

For contracts or larger businesses, add the date, company names, agreement number, the clause that allows the change, old and new price per unit, start date, how to respond, and a named contact. Keep it to one page, and keep the same order.

## Reminder

One week before the first new charge: "On {{date}}, your payment will be $59 instead of $49. Change your plan here: {{link}}." It prevents disputes.

## Replies

| They write | Reply |
| --- | --- |
| "That's too much" | Thank them, name the smaller plan or the yearly price, and let them choose. Don't argue about value. |
| "I was promised my old price" | Check. If it's true, honor it and say so. |
| "I want to cancel" | Do it, and confirm. See `cancellation-emails`. |
| "Can I get a discount?" | Use the rule you agreed before launch. The same answer for everyone. |
| "Why now?" | The true reason again, shorter |

## Roll it out

1. Start with new customers. Watch signups for a few weeks.
2. Then a small group of existing customers. Read every reply.
3. Then the rest, in batches support can handle.

Decide beforehand what would make you pause, for example cancellations above a number you set.

## Measure

Cancellations and plan changes among those told, against similar customers not told yet. Revenue after cancellations, not only the new price. Look again after 90 days, because yearly customers decide later.

## Work out who gets hit, then test the plan

Averages hide the customer whose bill doubles. Make a file with each customer's current and new price per month, then:

```
python scripts/price_impact.py customers.csv --notice 30
```

It lists the largest rises, people you promised the old price, renewals too soon for the notice, and `can_lose_before_worse_off`: the share of this revenue that can leave before you earn less than today. That's a limit, not a forecast. Never present it as how many will leave.

Then check who gets which email.

| Customer | What should happen |
| --- | --- |
| Stays and pays | Announcement and reminder |
| Was promised the old price | Neither. Gets a personal note, if anything. |
| Switches to yearly | No reminder |
| Moves to a smaller plan | No reminder with the wrong price |
| Had already cancelled | Nothing |

If you can run code, put your emails, triggers and confirmed facts in a file like [assets/sample-sequence.json](assets/sample-sequence.json), adapt [assets/test-customers.json](assets/test-customers.json), and run:

```
python scripts/test_emails.py sequence.json customers.json
```

It shows who gets what on which day. It also flags placeholders nobody fills in, amounts and dates that aren't in your confirmed facts, pushy phrases and competing links. Fix the cause, not the test. Without code, walk through the table by hand.

**Then have someone read it cold.** Give a fresh agent only the email, not your notes, and ask it to answer as the customer: *What will I pay, from when? Why? What are my choices?* A wrong or missing answer means the email isn't clear yet. Rewrite that sentence, and ask a new reader.

**Give the reader a harder job too:** they're the customer with the largest rise, and they have to forward the email to their boss. What's the first question the boss asks? Answer it in the email.

To hear objections from more kinds of customers first, use `customer-panel`.

## Deliver

The email or letter, the reminder, answers for support, a table of who gets what and when, and open questions. Check every date and price twice against the user's facts, and never fill in a missing one.

## Related skills

`pricing-page-review`, `renewal-reminder-emails`, `annual-plan-emails`, `save-offers`.
