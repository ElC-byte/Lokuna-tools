---
name: customer-health-score
description: Builds a customer health score or churn risk list from signals a SaaS company already has, tests each signal against customers who really left, and says what to do at each level. Use when someone asks for a health score, churn prediction, at-risk customers, early warning signs of churn, or a customer success playbook.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Customer health score

Find customers likely to leave early enough to help them. A useful score is small, tested against real history, and tied to an action. If nobody will do anything differently, don't build one.

## Start simple

Ask how many customers there are, how many left in the last 6 to 12 months, what's tracked, and who will act on the result and how many people they can contact in a week.

| Situation | Build this |
| --- | --- |
| Fewer than about 50 customers | No score. A list a person reviews each month. |
| Under about 30 customers lost | Two or three clear warning rules. There isn't enough history for weights. |
| More history | A tested score with three to six signals |

## Choose signals

Pick from what exists. Good signals change before the person decides to leave.

| Type | Examples | Trap |
| --- | --- | --- |
| Core action | Did the main job of the product this week | Logins. People log in to cancel. |
| Change | Usage compared with their own previous month | Comparing a small team to a large one |
| Reach | Active people out of paid seats | New accounts still inviting others |
| Key person | The main user stopped or left | Not visible unless you track it |
| Billing | Failed payment, moved to a smaller plan | It's often late |
| Support | An unsolved problem, a repeated complaint | Counting tickets. Silent customers can be worse off. |
| Setup | Didn't reach the first result | Only useful for new customers |

Judge new customers separately, for example those under 90 days old. They haven't had time to build habits.

Don't use sensitive details such as age, health, ethnicity or religion, or anything customers would be uncomfortable to learn you tracked.

## Test each signal

Take a snapshot of each customer's signals on a past date, then mark who left in the next 90 days. One row per customer, with numeric signal columns and `left` as 1 or 0. **Use only what you knew on the snapshot date.** If the signal includes what happened after, the test looks brilliant and the score won't work.

```
python scripts/signal_check.py snapshot.csv --left left
```

For each signal, it splits customers into a low, middle and high third, and shows how many left in each. Keep a signal when the difference is clear, goes the way you'd expect, and rests on more than a handful of customers. Then repeat with another past date. If it doesn't hold, drop it.

## Build the score

Keep it explainable. Two approaches that work:

- **Rules.** *At risk* if two or more are true: no core action in 14 days, usage down by half on their own average, an open problem older than 7 days, a failed payment.
- **Points.** Give the strongest signals 2 points and the others 1. Set the levels by how many people the team can contact, not by round numbers.

Then check the whole score on the second date. Ask two questions. Of those flagged, how many really left? Of those who left, how many were flagged? Compare with the rate for all customers. If flagged customers don't leave clearly more often, the score adds nothing.

## Decide what happens

| Level | Who | Action, within a few days |
| --- | --- | --- |
| At risk, large account | Account owner | A personal message about the specific signal |
| At risk, others | Automated | One helpful message tied to what stopped. See `inactive-user-emails`. |
| Watch | No one yet | Review monthly |
| Healthy | — | Nothing, or ask for a review |

Never tell a customer they have a score. "We noticed your weekly report stopped sending. Want help fixing it?" is useful. "Your health score dropped" is unsettling.

## Try it on the sample first

[assets/sample-snapshot.csv](assets/sample-snapshot.csv) has a signal that works (`core_actions_30d`), one that many teams would pick and that says little (`logins_30d`), and one that points the other way from what most people expect (`tickets_90d`, where the quiet customers leave). Run the script on it, so you know what each looks like before you judge your own.

## Look for the ways it can fool you

| Check | How | If it fails |
| --- | --- | --- |
| It knows the future | For each signal, ask "could I have looked this up on that day?" | Remove it, however good it looks |
| It only works for one group | Run it for small and large customers, monthly and yearly | Use separate rules |
| It's one signal twice | Two signals flag almost the same customers | Keep the simpler one |
| It's too late | How many days before leaving did it turn red? | Look for an earlier sign. A warning two days ahead helps nobody. |
| Nobody can act on it | Give ten flagged names to the person who would call them | If they can't say what they'd do, change the signal |

**Go through ten customers by name:** five the score flagged who stayed, and five who left without a flag. Read their history. This teaches you more than another weight, and usually shows the signal that's missing.

## Run it quietly first

For four weeks, produce the list, and don't act on it except in serious cases. Then count: how many of those flagged left, stayed or got in touch? Compare with a random list of the same length. If your list isn't clearly better, don't launch it.

Write a short card for each signal with what it means, what to say, what to offer, who does it and when to stop. The score is only as good as the card.

## Keep it honest

- It shows who is likely to leave, not why. Talk to people to learn why.
- Once the team acts on it, some flagged customers will stay because of that. Keep a small random group without outreach if you want to know whether the outreach works.
- Test it again every quarter, and after big product or price changes.

## Deliver

The signals tested with their numbers, those kept and dropped, the rule in plain words, the levels with actions and owners, what's missing from the data, and the date of the next test.

## Related skills

`churn-analyst`, `activation-metric`, `inactive-user-emails`, `cancellation-reason-analysis`.
