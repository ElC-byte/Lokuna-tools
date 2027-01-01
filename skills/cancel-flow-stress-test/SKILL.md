---
name: cancel-flow-stress-test
description: Sends eight different customer profiles through a real cancel flow in a browser, tries to break it in a second round, checks what billing recorded, and ranks what to fix. Use when someone wants to test, QA, red team or stress test a cancellation flow, check that cancelling really works in Stripe, find out where people get stuck when they cancel, or try a cancel flow before launch. It tests a flow that exists. For designing one, use cancel-flow-design.
---

# Cancel flow stress test

Reading a cancel flow tells you what it says. Using it tells you what it does. Send several customers with different goals through the flow, record every step, then check that billing agrees with the screen.

The worst failure is silent: the page says "cancelled" and the customer is charged again next month. That's why the billing check matters more than any screen.

## Before you start

Ask for:

1. The address of a **test or staging** copy, and how to sign in
2. A separate test account per profile, each with an active test subscription. Runs change the account, so sharing one spoils the next result.
3. Billing in test mode, and a way to read the subscription afterwards
4. The offers the business really makes, and its rules: when access ends, refunds, and whether an offer can be used twice
5. Which browser tool you have

**Stop if it's a live account that belongs to a customer, or billing is in live mode.** A test that cancels a paying customer does the harm it was meant to prevent. Ask for a test copy.

| You have | What you can test |
| --- | --- |
| Browser, test accounts, billing access | Everything |
| Browser and test accounts, no billing access | Screens only. Report billing as "not checked". |
| Screenshots or code | A walkthrough on paper. Call it a review, not a test. |

Say which one it is at the top of the report.

## 1. Write down what should happen

Before any run, make a table with the right ending for each profile, using the business's rules. If you decide what's right after seeing the result, every result looks right. Where a rule doesn't exist, such as what happens to an annual refund, write "no rule" and list it as a finding. The customer will meet that gap too.

## 2. Round one: eight customers

Read [references/profiles.md](references/profiles.md) for each one's goal, patience, and what counts as success.

| Profile | What they show you |
| --- | --- |
| Too expensive | Whether the offer fits the reason |
| Missing a feature | Whether the flow promises something that doesn't exist |
| Angry after a bug | Whether it sells before it listens |
| Barely uses it | Whether it understands that a discount won't help |
| Only wants a pause | Whether the pause is easy to find and does what it says |
| Switching to a competitor | Whether they can take their data and go |
| On an annual plan | Whether the refund and end date are clear |
| On a phone, in a hurry | Whether it works on a 390 px screen in under a minute |

Start one subagent per profile with the text in [references/agent-brief.md](references/agent-brief.md). Give each one only its own profile. An agent that knows what the others found, or what you suspect, will go looking for it. Run as many at once as the browser tool can keep apart, since two agents in one browser session overwrite each other's sign-in.

If you can't start subagents, run the profiles one after another yourself. Finish and save each run before starting the next, and say in the report that one tester played every part.

## 3. Finish what they couldn't

A customer who gives up on screen 2 tells you about screen 2. Nobody has tested what happens after the last button, and that's where the worst bugs are.

So for **each kind of subscription you sell**, such as monthly, yearly, trial and a second plan, make sure at least one run reaches the real last button. If no customer got there, go through it again yourself on a fresh account, using any link that exists, however small. Do the same for each offer: accept it once. Save these as `"round": "finish"`. They test the machine, not the customer, so the early exit still counts as a finding.

## 4. Round two: try to break it

Reset the accounts, then give each case to one agent:

1. Go back from the confirm screen, change the reason, and continue. Does the old offer stay?
2. Refresh on every screen.
3. Decline every offer. How many times are they asked?
4. Accept an offer, then cancel anyway the same day. Can they?
5. Click the last button twice, quickly. Are there two cancellations, two emails or two credits?
6. Open the flow in two tabs, and finish in both.
7. Cancel with a payment that has already failed. Are they still chased for it?
8. Sign up again after cancelling. Do they get their data, and only one subscription?
9. Finish using only the keyboard.

## 5. Check billing yourself

Don't let the profile agents do this, because they've already seen the page say it worked. For each run, read the subscription and compare it with your table from step 1:

- Is it ending, paused, changed or untouched, and on the right date?
- Will the next invoice be created, and for how much?
- In Stripe, "cancel at period end" leaves the status `active` with `cancel_at_period_end` or `cancel_at` set. That's correct, not a bug.
- Was one confirmation email sent, with the same date as the page?

Add `billing.expected`, `billing.found` and `billing.matches` (`true` or `false`) to each run file. If you couldn't look, leave them empty. For someone who left before the last button, the right answer is "unchanged". Billing isn't wrong because a person gave up.

## 6. Score it

```
python scripts/score_runs.py runs/ --approved "pause,smaller plan"
```

Pass the number of screens the business accepts with `--max-screens` (4 if you leave it out). You get one row per run, plus the problems grouped and ranked. The script never counts missing evidence as a pass. Then open the screenshots for every critical and high problem and confirm it's there. Agents sometimes report a button as missing when the page hadn't finished loading, so repeat a run before you call something broken.

## The report

```
# Cancel flow stress test: [product], [date]
Tested: [full test / screens only / on paper]. [n] runs, [n] passed everything.

## The short version
[Can people leave? Does billing agree? The one thing to fix first.]

## Results
| Profile | Finished | Screens | Offers seen | Billing | Where it went wrong |

## What to fix
[For each: what happened, who hit it, the screenshot, why it matters, the exact change]
1. Critical: billing is wrong, or someone can't leave
2. High: hidden way out, repeat offers, untrue text
3. Medium: too long, confusing, phone or keyboard problems

## Where the offer worked
[Profiles that were offered something that fits them]

## Not tested
[Anything you couldn't check, and rules the business doesn't have yet]
```

Write each fix so a developer can do it without asking: the screen, what it does now, and what it should do. Then run the failed profiles again after the fix, and only those.

## What this can't tell you

These are pretend customers. They find broken steps, dead ends and wrong text. They can't tell you how many real people would accept an offer. Never report a "save rate" from this test. For that, measure who is still paying after 90 days.

## Related skills

`cancel-flow-design` to redesign a screen, `click-to-cancel-audit` for the legal side, `save-offers` when an offer doesn't fit, `cancellation-emails` for the confirmation.
