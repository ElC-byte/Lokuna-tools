---
name: cancel-flow-design
description: Designs or reviews a subscription cancel flow screen by screen, including the exit question, one matched offer, confirmation and the exact text for each screen, without dark patterns. Use when someone wants to build, redesign or critique a cancellation flow, cancellation page, offboarding flow or unsubscribe page, reduce voluntary churn, or shares screenshots of their cancel screens.
---

# Cancel flow design

Design a cancel flow that gives people who have a fixable problem a real way to fix it, and lets everyone else leave quickly. A flow that makes leaving hard produces chargebacks, bad reviews and legal risk. It rarely produces loyal customers.

## Ask for

1. How cancelling works today: self-serve, by email, or not possible online?
2. Plans, prices, monthly or annual, and the billing provider
3. When access ends after cancelling, and what happens to data
4. Which offers the business has **approved**: pause, smaller plan, discount, refund, extra help
5. The main reasons people leave, if known
6. Which countries the customers are in, and whether they're consumers or businesses

Never put an offer in the design that isn't approved. Mark it as an idea for the user to decide on.

## The structure

```
Account settings → 1. Reason → 2. One option → 3. Confirm → 4. Done → Email
```

A person who wants to leave should finish in under a minute. The "continue cancelling" control is on every screen, with the same size and contrast as the other choice.

### Entry

Put "Cancel subscription" in billing settings, in plain words. Not under "Contact us", and not behind a chat. If people signed up online, they should be able to cancel online.

### Screen 1: the reason

One question, optional, one tap. Show five to seven reasons plus "Something else". Use the `exit-survey-questions` skill for the wording.

> **What's the main reason you're leaving?**
> This helps us improve. You can skip it.
>
> ○ It costs too much
> ○ I'm not using it enough
> ○ It's missing something I need
> ○ It's not working properly
> ○ I'm switching to another product
> ○ I only needed it for a while
> ○ Something else
>
> [Continue]  [Skip]

### Screen 2: one option that fits

Show one option, matched to the reason. If nothing fits, skip this screen. An unrelated discount tells people you weren't listening.

| Reason | Option that can fit | Not this |
| --- | --- | --- |
| Costs too much | A smaller plan, or yearly billing if they've stayed long | A large discount as the first move |
| Not using it enough | Pause, or a setup call | A discount. A cheaper unused product is still unused. |
| Missing something | Show it if it exists. If not, offer to tell them when it ships. | "It's on our roadmap", unless there's a date |
| Not working | A fix from a named person, today | Any offer before the problem is acknowledged |
| Switching | Ask what the other product does better. Help them export. | Criticizing the competitor |
| Needed it for a while | Pause | A win-back discount |
| Business closed | Nothing. Go to confirm. | Anything |

> **Would a pause help instead?**
> We'll stop charging you for up to 3 months. Your projects stay as they are, and you can come back any time.
>
> [Pause my plan]  [Continue cancelling]

Say what it costs, how long it lasts, and what happens after.

### Screen 3: confirm

> **Cancel your Pro plan?**
> You can use Tidewell until March 14. After that, you'll still be able to sign in and export your data for 30 days. You won't be charged again.
>
> [Cancel my plan]  [Go back]

Four facts: what ends, when, what happens to data, and whether there are more charges. The main button does what the person came for.

### Screen 4: done

> **Your plan is cancelled.**
> You have access until March 14. We've emailed you a confirmation.
>
> [Export my data]

Then send the confirmation with the `cancellation-emails` skill.

## Text rules

- Buttons say what they do: "Cancel my plan", "Keep my plan". Never "No, I don't like saving money".
- No guilt, no sad faces, no countdown, no "Are you sure?" twice.
- Say "you'll lose access to 14 projects" only if it's true and useful, once, on the confirm screen.
- Don't preselect a choice, and don't hide "continue cancelling" as grey text.

## Reviewing an existing flow

Go through it as a customer. For each screen, note what's there, what's wrong, and the new text. Check:

| Check | Problem if… |
| --- | --- |
| Finding it | More than two clicks from billing settings |
| Steps | More than four screens |
| Equal choices | Leaving looks disabled, smaller or hidden |
| Honesty | It claims something that isn't true, or hides when access ends |
| Match | Everyone sees the same offer |
| Repeat offers | A second offer appears after the first was refused |
| Dead ends | An email, call or chat is required |
| Phone | Buttons are cut off or hard to tap |
| Keyboard and screen readers | The dialog can't be used without a mouse |

If you only have screenshots, say that you haven't tested the live flow.

## Measure

- **Accepted offers** ÷ people who saw one, by reason
- **Still paying after 60 and 90 days** among those who accepted. This is the number that counts. Someone who accepts a discount and leaves next month wasn't saved.
- **Finished cancelling** ÷ started. If this drops while support requests about cancelling rise, the flow is trapping people.

To test an offer properly, show it to a random half and compare how many are still paying after 90 days.

## Write down what the system does, not only what the screen says

A flow fails when the text promises one thing and billing does another. Fill in the table in [references/spec.md](references/spec.md) for every path: what the customer reads, what changes in billing, what the app allows, which email goes out, and which event is recorded. The same file has twelve checks a developer can use to accept the work.

## Try the design before anyone builds it

Give each of these people to a fresh agent with only the screens, or play them one at a time:

| Person | The design passes if |
| --- | --- |
| Wants out in 30 seconds | They reach "cancelled" without reading an offer closely |
| Would stay on a cheaper plan | They see what they'd lose and when the price changes |
| Lost work to a bug yesterday | Nothing tries to sell to them before it says sorry |
| Didn't mean to press cancel | They can go back, and nothing has changed |
| Paid for a year | They know what happens to the rest of their money |
| Isn't the account owner | They're told who can do it |

Ask each one: "Where did you hesitate? What did you think would happen when you pressed that?" Change the screens where the answer is wrong, then ask someone new.

Once it's built, run `cancel-flow-stress-test` on a test copy. A design review can't tell you whether billing really stopped.

## Deliver

For a new flow: each screen with its text, the reason-to-offer table with only approved offers, the rules for billing and access, the events to record, and open decisions. For a review: problems in order of importance, with replacement text.

Cancellation rules differ by country and state. Run `click-to-cancel-audit` before launch.

## Related skills

`exit-survey-questions`, `save-offers`, `cancellation-emails`, `click-to-cancel-audit`, `cancellation-reason-analysis`.
