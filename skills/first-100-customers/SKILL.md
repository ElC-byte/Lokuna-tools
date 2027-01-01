---
name: first-100-customers
description: Builds a staged plan to get from customer 1 to 100, finds people who are publicly describing the problem now, scores each lead with a link and reason, drafts a personal message for each, and tracks which channels to keep or drop. Use when someone asks how to get first customers, first users, early adopters or beta users, how to find leads for a new product, where their customers are online, or what to do after launching to silence.
---

# First 100 customers

What works for customer 5 is different from what works for customer 50. Find out which stage they're in, do that stage's work, and don't skip ahead. Most early products don't fail for lack of a channel. They fail because the founder ran ads before ten people had said why they pay.

## Ask for

1. What it does and what it costs, in one sentence each
2. Who it's for. If the answer is "everyone", pick the group that has the problem most often.
3. How many **paying** customers they have, and where each came from
4. What they've tried, with numbers
5. Hours per week, and accounts they already have in communities
6. The country they and their buyers are in, for contact rules

If nobody has the problem yet, or they can't say who pays, stop and use `grill-my-startup` first.

## The three stages

| | 1 to 10: by hand | 10 to 30: repeat | 30 to 100: one channel |
| --- | --- | --- | --- |
| Goal | Learn why people pay | Do it again on purpose | Make it work without you in every step |
| Do | Write to people one by one. Set it up for them. | Go back to where the best ones came from | Put most of the time into the one channel that's working |
| Don't | Ads, automation, a big launch | Add new kinds of customers | Start a second channel before the first is steady |
| Move on when | 10 people paid, and at least 5 give the same reason | One source has brought 10 or more, and they're still using it | You can roughly predict next month |

Someone who got in free, or a friend, doesn't count towards the ten.

## 1. Describe the moment, not the person

"Marketing managers at mid-size companies" can't be found. "Someone who just posted that their agency lost their report again" can. Write three to five **moments** when the problem becomes real: something broke, something changed (new job, new rule, a tool's price going up), or they're trying to fix it (asking for a tool, comparing two).

For each moment, write the words people use. Take them from real posts, reviews or customers. They won't use your product's words.

## 2. Search

Start one subagent per place, with the same moments and words for all of them:

- **Communities and forums** where they talk about work: questions, complaints and "what do you use for" threads
- **Reviews of what they use now**, especially 2 and 3 stars from people with your customer's job
- **Search results** for "alternative to X" and "how to do Y without Z"
- **Public signs of the moment:** job posts, launches, new roles
- **People you already know**, and the customers of people you know. Ask the user, since no agent can find this, and it's usually the best source for the first ten.

Each agent returns one row per person: `person, url, channel, need, timing, fit, evidence, posted_on`. The evidence is that person's own words. No link or no words means no lead.

Only read public pages. Follow each site's rules about automated access, and don't collect private contact details, or anything about health, religion or similar topics.

Without subagents, do one place at a time. Without web access, write the searches for the user to run, and score what they paste back. Never invent a person or a post.

## 3. Score

| | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| **Need** | No sign | Mentions the topic | Describes the problem | Has tried to fix it, or pays for a workaround |
| **Timing** | No sign | Sometime | This quarter | Asking right now |
| **Fit** | Can't be helped | Possible, with work | Good | Just like your best customer |

```
python scripts/leads.py rank leads.csv --top 20
```

Need counts double. The script lowers timing for old posts, removes duplicates, and drops anyone with no need or no fit. Read the top 20 yourself and open each link before writing to anyone.

## 4. Write to them

One message per person, based on what they said. See [references/outreach.md](references/outreach.md) for how to reply in public and in private, examples, and follow-ups. The short version:

1. Show in one line that you read what **they** wrote
2. Give something useful even if they never buy
3. Say that you made the product. Hiding it gets you banned, and it's dishonest.
4. Ask for one small thing

**The user sends every message.** Don't post, send or automate on their behalf. In a public thread, answer the question fully first, and check the community's rules on mentioning your own product. If they aren't allowed to mention it, help anyway and leave it out.

Plan 10 good messages a day, not 200. If a message could go to anyone, it's spam.

## 5. After each yes

- Set it up with them on a call, and watch where they stop
- Ask: "What was happening that made you try this?" Save the exact words. They go into the next search and onto the homepage.
- After two weeks of real use, ask who else they know with the same problem

## 6. Every Friday

Keep one `log.csv` with `person, channel, stage`, where stage is `sent`, `replied`, `call` or `customer`:

```
python scripts/leads.py channels log.csv
```

It says which channels to keep, change or drop, and waits for 20 people per channel before it judges one. Then decide **one** thing to change next week. If you change the message, the place and the price together, you won't know which one worked.

| What you see | Usually means |
| --- | --- |
| No replies | Wrong people, or the message is about you |
| Replies, no calls | Interesting but not urgent. Look for a stronger moment. |
| Calls, no customers | The offer or price. Ask what they'd compare it with. |
| Customers who stop using it | Stop selling and fix that first |

## Deliver

1. The stage they're in, and why
2. The moments, with real words and links
3. The top 20 people, each with a link, a score, the reason and a draft
4. This week's plan by day, within the hours they have
5. The tracker file, and the number that means "move to the next stage"

Don't promise a number of customers or a date.

## Related skills

`grill-my-startup` if the buyer isn't clear, `customer-interviews` for the calls, `onboarding-emails` for the first week, `testimonial-request` once they've had a result.
