---
name: inactive-user-emails
description: Writes re-engagement emails for customers whose usage has dropped or who have stopped logging in while still paying, with the trigger, one useful next step and rules for when to stay quiet. Use when someone asks for a re-engagement email, an inactive user email, "we haven't seen you in a while", usage drop alerts, or how to bring back dormant accounts before they cancel.
---

# Inactive user emails

Reach a paying customer whose use has dropped, with something useful enough to deserve the interruption. Sent well, it fixes a problem before it becomes a cancellation. Sent badly, it reminds people they're paying for something they don't use.

For people who have already cancelled, use `win-back-emails`.

## Define inactive properly

Ask how often a healthy customer uses the product: daily, weekly, at month end, once a quarter. Then define inactive against **that customer's own habit**.

| Product rhythm | Example trigger |
| --- | --- |
| Daily | Nothing for 7 days after at least two active weeks |
| Weekly | Two usual weeks missed |
| Monthly | The usual month-end action hasn't happened 5 days later |
| Runs in the background | Don't use logins. Look for a broken connection or output nobody opens. |

Use the action that matters, not logins. And check for ordinary reasons before sending: a public holiday, a seasonal business, an outage on your side, or the person having left the company. If someone else on the account is active, the account isn't inactive.

## Decide whether to write

| Situation | Do this |
| --- | --- |
| Something broke, such as a disconnected integration | Write now. It's the most useful email of all. |
| The main user stopped, but others are active | Write to the account owner about the change |
| Work was left half-finished | Write about that work |
| Never set it up | Use `onboarding-emails` |
| An open support problem | Don't automate. A person should follow up. |
| Contacted in the last few weeks | Wait |
| Nothing useful to say | Don't write |

## Emails

**Something stopped working**

> **Subject:** Your Shopify connection stopped on Tuesday
>
> Hi {{first_name}},
>
> Tidewell hasn't received orders from Shopify since Tuesday, so your reports are out of date. Usually it needs to be connected again.
>
> It takes about a minute: {{link}}
>
> Orders from the missing days will come in once it's back.
>
> {{sender}}

The last line must be true. Check with the user.

**Unfinished work**

> **Subject:** Your March report is almost ready
>
> Hi {{first_name}},
>
> You started a March report two weeks ago, and it only needs a date range. Here's where you left off:
>
> {{link}}
>
> {{sender}}

**No obvious reason, from a person**

> **Subject:** Is {{product}} still useful to you?
>
> Hi {{first_name}},
>
> I saw your team hasn't run a report since the start of the month. Did something change, or did something get in the way?
>
> If you need it less now, there's a smaller plan at {{price}}. I'd rather you pay for what you use.
>
> {{sender}}

Mentioning the smaller plan feels risky. But someone who isn't using the product is already deciding whether to pay for it. Include it only if the plan exists and the user agrees.

**A real improvement to what they used**

> **Subject:** Reports now send themselves
>
> Hi {{first_name}},
>
> You used to run the weekly report by hand. It can now go out on its own every Monday.
>
> Turn it on: {{link}}
>
> {{sender}}

## Text rules

- Lead with what's useful, not with their absence. "We miss you" is about you.
- Don't recite everything you track. "Your last report was in March" is fine. "You logged in 3 times for 4 minutes" is creepy.
- One action that takes under two minutes
- Say it plainly if you noticed something: "I saw that…"
- No guilt, no countdown

## Limits

One email per quiet period, and one follow-up at most a week later, only if something is truly broken or unfinished. After that, leave it to a person for large accounts, and stay quiet for the rest. Stop as soon as they're active again. Respect marketing opt-outs for anything that isn't a service problem.

## Measure

Compare with a random group that got nothing: did the key action happen again within 14 days, and are they still paying after 90 days? Also count cancellations in the week after the email. Some are people who had forgotten about it. That's worth knowing, and it's fairer than hoping they don't notice.

## Deliver

The definition of inactive for this product, who to leave out, one or two emails with triggers, the limits, and how to measure.

## Related skills

`customer-health-score`, `onboarding-emails`, `win-back-emails`, `save-offers`.
