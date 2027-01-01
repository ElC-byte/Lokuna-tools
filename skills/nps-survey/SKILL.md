---
name: nps-survey
description: Sets up an NPS survey for a SaaS company, with the exact question, follow-ups, timing and who to ask, then calculates the score with its margin of error and turns comments into action. Use when someone asks about Net Promoter Score, NPS questions, an NPS calculator, detractor follow-up emails, CSAT or CES surveys, or how to read NPS results.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# NPS survey

Use Net Promoter Score for what it's good at: finding unhappy customers to help and happy ones to learn from. The number itself is noisy, so treat it with care.

## Is NPS the right question?

| You want to know | Use |
| --- | --- |
| How people feel about the product overall, over time | NPS |
| Whether a support chat went well | CSAT: "How satisfied were you with this answer?" |
| Whether a task was easy | CES: "How easy was it to import your contacts?" |
| Why people leave | `exit-survey-questions` |
| What to build | `customer-interviews` |

With fewer than about 50 customers, skip the score and talk to them.

## The survey

> **How likely are you to recommend {{product}} to a friend or colleague?**
> 0 (not at all likely) to 10 (extremely likely)

Then one question, based on the score:

| Score | Group | Ask |
| --- | --- | --- |
| 0–6 | Detractors | "What's the main thing we should fix?" |
| 7–8 | Passives | "What would make it a 9 or 10?" |
| 9–10 | Promoters | "What do you value most?" |

Finish with: "Can we contact you about your answer?" Keep the standard wording and the 0 to 10 scale, or the result isn't NPS. Don't color the numbers red and green, and don't write "Please give us a 10".

## Who and when

- **After they know the product,** for example 60 to 90 days in. Not in the first week.
- **Not in the middle of a task,** nor right after an outage or a support problem
- **Everyone at most twice a year.** Survey a random part each week instead of everyone on one day. It gives a trend and a workload you can manage.
- **In business products,** note the role. The person who pays and the person who uses it often disagree.
- **Pick at random,** and don't leave out customers you expect to be unhappy

## Calculate

NPS = % promoters − % detractors. It runs from −100 to 100, and it isn't a percentage.

```
python scripts/nps.py answers.csv --score score --by plan
```

The script gives the score, the counts, the response rate if you add `--sent 400`, and a 95% margin of error.

**The margin matters.** With 100 answers, it's often around ±15 points. So a move from 32 to 38 is probably nothing. Only call it a change when the difference is clearly bigger than the combined margin. The script compares two groups for you with `--by`.

Report the response rate next to the score. If 8% answered, you know what 8% think.

## Read the comments

They're worth more than the number. Group them with `cancellation-reason-analysis`, separately for each group. Look for something that promoters praise and detractors complain about. It often marks two kinds of customers with different needs.

## Follow up

**Detractors, within two working days, from a person**

> Hi {{first_name}},
>
> Thanks for the honest score. You wrote that {{their_point}}.
>
> {{specific_answer_or_question}}
>
> I'm working on this myself, so reply to me directly.
>
> {{sender}}

Only write to people who agreed to be contacted. Don't ask them to change their score.

**Passives:** answer their comment if there's a clear one.

**Promoters:** thank them. Later, ask for a review or a story with `testimonial-request`. Asking **only** happy customers for public reviews breaks the rules of some review sites, so check first.

**Tell everyone what changed.** "You told us import was painful. Here's what we did." It's the best way to get answers next time.

## Plan how many you need

Decide how small a change you want to notice **before** sending. A rough guide to the margin on one score:

| Answers | Margin, roughly |
| --- | --- |
| 50 | ± 21 to 24 points |
| 100 | ± 15 to 17 |
| 400 | ± 7 to 9 |

If 20% answer and you want about 100 answers, you need to ask about 500 people. If you don't have 500, don't report a score by plan or by month. Read the comments, and use the score only to choose whom to call. Margins are wider when there are many promoters **and** many detractors.

## Check before you believe a change

1. Were the same kinds of customers asked, in the same way, at the same moment? An email and a pop-up give different scores.
2. Did the response rate change? If unhappy people stopped answering, the score goes up.
3. Is the change larger than the margin the script gives for the difference?
4. Does it show up in the comments? A real drop has a reason that people write down.

[assets/sample-answers.csv](assets/sample-answers.csv) has two quarters that look different and aren't. Run it with `--by quarter` to see why.

## See if the score means anything here

After six months, take everyone who answered and count who left, by group: detractors, passives, promoters. If detractors don't leave more often, NPS isn't an early warning in this business. Tell the user, and suggest `customer-health-score`.

**Sort the comments with two readers,** as in `cancellation-reason-analysis`, and keep a list of what you changed because of them. If that list is empty after two rounds, stop asking.

## Don't

- Set bonuses on the score. People will start asking for tens.
- Compare your score with another company's or an "industry average". Method, timing and country change it a lot.
- Use it to predict who will leave without checking. Compare the scores with who really stayed.

## Report

```
## Result
Score, margin, answers, response rate, dates. Whether it changed.

## By group
| Group | Answers | Promoters | Passives | Detractors | NPS | Margin |

## What people said
Main themes for detractors and promoters, with quotes.

## Follow-up
Who, by whom, by when. No names in shared reports.
```

## Related skills

`cancellation-reason-analysis`, `testimonial-request`, `customer-health-score`, `customer-interviews`.
