---
name: activation-metric
description: Finds a SaaS product's activation metric, the early action that separates customers who stay from those who leave, and defines how to measure and improve it. Use when someone asks about activation rate, the aha moment, time to value, onboarding metrics, why trials don't convert, or which early behavior predicts retention.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Activation metric

Find the early behavior that best marks a customer who got value, define it precisely, and turn it into something the team can improve.

## What you're looking for

A sentence like: "A new account is activated when it **sends its first report to someone else** within **7 days** of signing up."

It has three parts: an action, a count and a time limit. It should be something the customer does for their own benefit. "Finished the product tour" is something they do for you.

## 1. List candidates

Ask what job the product does, and what a customer would tell a friend it did for them. Then list five to ten events from the first two weeks:

- the first time they get the result they came for
- the step just before it, such as connecting data
- involving someone else
- coming back and doing it again

Write each one as a tracked event. If it isn't tracked, that's the first thing to fix.

## 2. Compare who stayed

Take customers who signed up long enough ago to judge, for example 90 days. For each candidate, make this table:

| | Still customers after 90 days | Left | Stay rate |
| --- | --- | --- | --- |
| Did it in the first 7 days | A | B | A ÷ (A + B) |
| Didn't | C | D | C ÷ (C + D) |

Look at two things together:

- **The difference** in stay rate between the two rows
- **Coverage:** of all who stayed, how many did it? A ÷ (A + C)

An action only 4% of customers do can have a huge difference and be useless as a goal. You want a clear difference **and** an action most successful customers take.

Then try counts (once, twice, three times) and time limits (1, 3, 7, 14 days). Choose the point where doing more stops adding much. Prefer a simple number to a perfect one.

**Watch for these**

- **People who leave on day 2 can't do anything on day 7.** Only include customers who were still there at the end of the time limit, or you'll measure survival, not value.
- **Few customers.** With under about 100 signups or 20 in any box, treat the result as a guess and support it with conversations.
- **Different kinds of customers.** A solo user and a team may activate differently. Split them if the product serves both.

## 3. Test the idea

A strong link isn't proof. Motivated people do more of everything. To learn whether the action itself helps, change something that gets more new users to do it, for a random half, and see whether more of them stay.

Until then, call it "our best marker of activation", not "what causes retention".

## 4. Define it

```
Name:             Activated account
Definition:       Sent 1 report to another person within 7 days of signup
Who counts:       New accounts, excluding staff and test accounts
Activation rate:  Activated accounts ÷ all new accounts from the same week, after 7 full days
Reported:         Weekly, by signup week
Owner:
Review date:
```

Only report a week when everyone in it has had the full time. The newest week always looks worst otherwise.

## 5. Improve it

Lay out each step from signup to the action, with the number of people who reach it. Work on the biggest drop first. Usual causes:

| Drop at | Look at |
| --- | --- |
| Before starting | Did the sign-up page promise something else? |
| Connecting data | Offer sample data, or delay the step until they've seen a result |
| An empty screen | Start with a template or example |
| Needing a colleague | Let one person get value first |
| Finished setup, no result | Show the next action. See `onboarding-emails`. |

Watch five new customers do it. It explains the numbers faster than another chart.

## Let the script compare

With more than a few candidates, tables made by hand go wrong. Use a customer file and an event file, like the samples in `assets/`:

```
python scripts/activation.py customers.csv events.csv --as-of 2026-12-30 --keep 90
```

It tries each action, count and time limit. It leaves out people who signed up too recently, compares only customers who were still there at the end of the time limit, and marks small groups. `holds_in_older_and_newer` splits signups into two halves and checks that the difference points the same way in both.

**The more combinations you try, the more likely one looks good by luck.** Trust an action that works at several counts and time limits over one that shines at a single setting. If nothing passes, say so. "We don't know yet" beats a wrong goal for a year.

## Try to prove it wrong

Take your favourite and answer these before you present it:

1. **Is it only a sign of a certain kind of customer?** Repeat the comparison inside one plan or channel. If the difference disappears, you found the plan, not the action.
2. **Does staying cause it?** "Paid the second invoice" marks customers who stayed because they stayed.
3. **Can people game it?** If you push everyone to do it, will it still mean something? An invitation sent to a fake address counts, and it isn't value.
4. **Who stays without it?** Look at five of them. They may show you a second way to get value.
5. **Who did it and left?** Talk to three. What did they expect next?

## Deliver

The definition, the comparison table for each candidate, why you chose this one, how confident you are and why, the steps with their numbers, and the first experiment.

Don't borrow another company's famous metric, and don't quote typical activation rates. They depend on the product and the definition.

## Related skills

`onboarding-emails`, `trial-conversion-emails`, `cohort-retention-analysis`, `customer-interviews`.
