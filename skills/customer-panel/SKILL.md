---
name: customer-panel
description: Builds a panel of 20 to 50 simulated customers in the same proportions as the real ones, has each answer alone, compares two versions of a change, and checks the panel against a past change before trusting it. Use when someone wants to test a price change, plan, email, cancel page, landing page or feature before customers see it, asks "how would our customers react", or wants synthetic users, simulated customers, a virtual focus group or an objection check.
---

# Customer panel

Find the objections to a change before real customers do. A panel is good at "what will people be upset or confused about?" It's bad at "how many will leave?" Say so to the user at the start and in the report.

Simulated customers have a known bias: they're agreeable, reasonable and read everything. Real people skim, forget and don't care much. The steps below exist to work against that.

| Question | Can a panel help? |
| --- | --- |
| "What will people be upset about?" | Yes. It's the best use. |
| "Is this email clear?" | Yes. If seats misread it, people will too. |
| "Which version gets fewer objections?" | Roughly |
| "Which customers need their own message?" | Roughly. Then ask three of them. |
| "How many will leave?" | No. Test it on a small real group. |
| "What price is right?" | No |

## Ask for

1. **The change:** the exact text, price or page people would see. Not a summary, because people react to wording.
2. **The decision:** what will you do differently depending on the answer? If nothing, don't run it.
3. **The customer file:** one row per customer with plan, months as a customer, usage and, if known, the reason they'd leave. No names or emails.
4. **Real words:** cancel reasons, support messages or reviews
5. **A past change with a known result**, such as "in March we raised Pro from $39 to $49, and 8% left within 60 days"

Without number 3, ask for rough shares ("60% on Basic") and make a file from those. Without number 4, the seats will sound like a model and not like your customers, so label the results as weak. Never invent the words and present them as real.

## 1. Build the panel

```
python scripts/panel.py build customers.csv --by plan,reason --size 30 --band months=3,12 > panel.json
```

It seats people in the same proportions as the file, takes each seat's facts from a real row, and removes columns that identify someone. Check two things in the output:

- **`not_represented`:** groups too small to get a seat. If one of them pays a lot, run a separate panel for it. A customer worth $2,000 a month shouldn't disappear because there are only three of them.
- **`columns_removed`:** make sure nothing personal is left in free-text columns.

Group by what changes the reaction. For a price change, that's plan and time as a customer. For a cancel page, the reason for leaving.

## 2. Check it against the past

Do this before the real question. Show the seats the past change as it was then, without the result, and mark the answers `"version": "past"`. Then:

```
python scripts/panel.py tally answers.json --panel panel.json --actual stay=0.92,leave=0.08
```

If the panel is more than 15 points off, use it for objections only and leave its shares out of the report. Don't adjust the seats until they match. That only teaches them the answer.

If there's no past change to compare with, write "not checked against a real result" at the top of the report.

## 3. Ask each seat alone

Give each seat its own subagent with the brief in [references/seat-brief.md](references/seat-brief.md). It contains the seat's facts, two or three real quotes from its group, and the change. It doesn't contain the other answers, your hopes, or the word "test". Seats that see each other agree with each other.

If you can't start one per seat, put up to five seats **from different groups** in one agent, and tell it to finish each answer before reading the next. With no subagents at all, answer seat by seat, and say in the report that the answers aren't independent.

**For two versions:** show each seat both, half of them A first and half B first. Ask about the second as if the first never happened. The order matters more than you'd expect.

Every answer uses the same choices, set before you start. For a price change: `stay`, `smaller plan`, `complain`, `leave`. "It depends" isn't a choice.

Include doing nothing. Most customers' real reaction to most changes is to not notice, and a panel where everybody has strong feelings is wrong.

## 4. Count, then read

Save the answers as one list and run the `tally` command. It counts by group, shows who changed their answer between versions, and lists missing seats.

Then read all the reasons yourself and look for:

- **The same objection in several groups.** Fix this in the text first.
- **A group that reacts differently.** It may need its own message, or to keep its old price.
- **Confusion.** If three seats misread the same sentence, real people will too. This is the most reliable thing a panel gives you.
- **Too much agreement.** If over 90% choose the same thing with the same reason, the seats are probably echoing your wording. Check the brief for hints.

## 5. Push back once

Take the three strongest objections and ask those same seats: "What would have to be true for you to be fine with this?" Accept only concrete answers, such as "tell me two months before, not two weeks". Rewrite the change with the best answers, and run it on **new** seats (`--seed 2`), since the old ones have already argued with you.

## The report

```
# Customer panel: [the change], [date]
[n] simulated customers, based on [n] real ones. [Reality check: within x points / failed / not done]
These are simulated answers. They show what to fix, not how many people will act.

## What to change before you send it
[Up to 3, each with the exact new wording]

## Main objections
| Objection | Groups | Seats | In their words (simulated) |

## A compared with B
[Which one gets fewer objections, who changed their answer and why]

## By group
[Only groups that differ]

## Ask 5 real customers this
[One question for each thing the panel couldn't settle, and who to ask]
```

The last section is what makes this useful. The panel tells you which questions deserve a real customer's time.

## Rules

- Mark every quote as simulated. Never put one on a website, in a pitch or in a testimonial.
- Don't turn seats into a revenue forecast. "12 of 30 seats" is fine, "40% of customers will leave" isn't.
- For a decision that's hard to undo, such as raising prices for everyone, the panel comes before a small real test and doesn't replace it.
- Never fill the panel with only the customers you'd like to have.

## Related skills

`customer-interviews` to ask the real people, `price-increase-emails` to write the announcement, `cancellation-reason-analysis` to get the reasons for the file, `ai-pricing-margins` to work out the price itself.
