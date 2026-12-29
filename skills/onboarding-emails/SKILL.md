---
name: onboarding-emails
description: Plans and writes a SaaS onboarding or welcome email sequence that reacts to what each new user has done and leads them to their first real result. Use when someone asks for onboarding emails, a welcome email, a welcome series, new user emails, a drip campaign for signups, or help getting new users to set up and use a product.
---

# Onboarding emails

Get a new user to their first real result. Each email moves one person one step, and stops when they've taken it.

## Ask for

1. What the product does, for whom, and the **first result** that makes a new user say "good, this works"
2. The steps from signing up to that result, and where people stop
3. What's tracked, and whether the email tool can react to it
4. Trial, free plan or paid from the start, and its length
5. Which existing emails go out: account confirmation, receipts, trial notices
6. Who signs, and who reads replies

If the first result isn't clear, work that out before writing. Use the `activation-metric` skill.

## Plan by step, not by day

A "day 3" email about importing contacts annoys someone who did it on day 1. Write one line for each step:

| Step the user hasn't done | Wait | Email | Stop when |
| --- | --- | --- | --- |
| Anything yet | Right after signup | Welcome: the one thing to do first | They do it |
| Connected data | 1 day | Help with the hardest part of connecting | Connected |
| Reached first result | 2 to 3 days | Shortest way to the result | Result reached |
| Came back in week 2 | 7 days after signup | A second use, close to the first | They return |
| Still nothing | 7 to 10 days | A question from a person | They reply, or the sequence ends |

Rules for the whole sequence:

- One email a day at most, and four to six in total
- When someone finishes a step, skip its email and move on
- When someone replies, stop the automation until a person has answered
- Don't run it at the same time as trial emails. Decide which wins on the same day.

If the tool can only send by day, start each email with a line that works either way: "If you've already connected your calendar, skip to step 2."

## Write each email

**Welcome**

> **Subject:** Start here: connect your calendar
>
> Hi {{first_name}},
>
> Thanks for signing up for Tidewell. The first thing to do is connect your calendar. It takes about two minutes, and you'll see your open slots right away.
>
> {{link}}
>
> Stuck on something? Reply. I read these.
>
> Ana

**Stuck on a step**

> **Subject:** Connecting an Outlook calendar
>
> Hi {{first_name}},
>
> Your calendar isn't connected yet. Most often, that's because Outlook needs an admin to approve it.
>
> Here's a message you can forward to them: {{link}}
>
> No admin? You can try Tidewell with a sample calendar instead: {{link}}
>
> Ana

Two links are fine when they're two ways past the same problem. Say "most often" only if the user's data supports it.

**First result reached**

> **Subject:** Your first booking is in
>
> Hi {{first_name}},
>
> Someone just booked through your page. Next, turn on reminders so people show up:
>
> {{link}}
>
> Ana

**The question**

> **Subject:** What were you hoping to do?
>
> Hi {{first_name}},
>
> You signed up for Tidewell last week but haven't set it up yet. What were you hoping it would do for you?
>
> Tell me in a line, and I'll say honestly if it's a good fit.
>
> Ana

## Text rules

- Subject: the action or the result. Not "Welcome to the family!"
- The first sentence has a point. Skip the company story.
- One action. Say how long it takes, if you know.
- 40 to 120 words, a real sender, replies that reach someone
- A picture only if it shows the exact place to click. The text must still work without it.
- Don't claim they did something unless it's tracked.

## Consent

Emails that help someone use what they signed up for are often treated as service messages, while tips, news and offers are marketing. The line depends on the country. Add an unsubscribe link to the sequence anyway, and keep account emails working for people who use it.

## Measure

For each email: how many of those who received it finished the step within three days. Hold back a random 10% at first, to see what they'd have done without it. Opens aren't reliable, because some mail apps load images automatically.

## Deliver

The plan table, each email with its trigger, wait, subject, message and stop rule, the events that must be tracked, and what to measure.

## Related skills

`activation-metric`, `trial-conversion-emails`, `inactive-user-emails`, `retention-copywriter`.
