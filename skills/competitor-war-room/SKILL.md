---
name: competitor-war-room
description: Runs one research agent per competitor across pricing, features, recent changes, hiring and complaints, has a separate checker reject any claim without a dated link, then role-plays each rival trying to win your customers. Use when someone wants a competitor analysis, competitive intelligence, a battlecard or sales sheet, a comparison table, "how do we compare to", or a monthly report of what competitors changed.
---

# Competitor war room

Most competitor research fails in one of two ways. It repeats old information as if it were current, or it's a feature table that nobody uses. This one checks every claim, and ends with what to say and what to do.

## Ask for

1. Your product, its price, and who buys it
2. Two to five competitors. If they aren't sure, ask what customers used before, or left for. That list beats a search result. Include "a spreadsheet" or "doing nothing" if that's what you really lose to.
3. The decision this is for: pricing, sales calls, the roadmap or a comparison page
4. Last month's `claims.json`, if there is one

You need a tool that can open web pages. Without one, stop and say so. Writing this from memory gives you old prices that look right.

## 1. One agent per competitor

Start one subagent per competitor with the research brief in [references/agent-briefs.md](references/agent-briefs.md). Each covers the same six topics, so the results can be compared:

| Topic | Look at | Watch out for |
| --- | --- | --- |
| `pricing` | Pricing page, billing help pages, terms | Yearly prices shown as monthly. Seat minimums. Fees on overage. |
| `features` | Help pages and docs, before the marketing page | "Coming soon", and features only on the top plan |
| `changes` | Changelog, blog, app store updates | A launch post isn't proof that it's available |
| `hiring` | Their careers page | One job post is a hint. Three for the same thing is a direction. |
| `complaints` | Reviews with 2 to 4 stars, forums, status page | One angry person. Look for the same thing from different people. |
| `positioning` | Homepage headline, who it says it's for | What they said a year ago |

Each finding becomes one claim with a quote, a link and the date it was seen. Use the same `field` name for the same fact with every competitor and every month, such as `pro plan monthly price`. That's what makes next month's comparison work.

Only use public pages. No fake sign-ups, no pretending to be a buyer, no asking their staff or customers under a false reason, and nothing behind a login that isn't yours.

If you can't start subagents, research one competitor at a time and save its claims before the next, so the details don't mix.

## 2. A checker who didn't do the research

Put all claims in `claims.json`. Start a new agent with the checker brief. It opens each link and answers one question: does this page say this, today? It marks the claim `confirmed` or `rejected`, with a note. It has to be a different agent, because the one who found something wants it to be true.

If there are too many to check, check all of `pricing` and everything you plan to use on the sales sheet. Then:

```
python scripts/claims.py check claims.json > checked.json
```

This rejects claims with no link, quote or date, and claims seen over 60 days ago. It also lists `conflicts`, where two sources disagree, and `nothing_found_for`. Settle each conflict by opening both pages. Write "not found" where there's nothing. A gap is honest, and a guess in a sales call is expensive.

## 3. Let each rival attack

Give each competitor's accepted claims to a new agent with the rival brief: "You run this company. How do you take our customers in the next 90 days?" It has to name who it would go after, the message, the offer, and which of **our** weaknesses it would use.

Then answer each attack yourself: is it true, who would believe it, and what would stop it? If the honest answer is "they're better at this", write that down. It tells sales which deals to leave and product what to fix.

## 4. Find the gaps

A gap you can own needs all three:

1. Several customers complain about it, at more than one competitor
2. Nobody's page claims to solve it well
3. You already do it, or could within a quarter

List at most three. "Better support" and "easier to use" aren't gaps, because everyone says them.

## What to deliver

**One page for you**

```
# Competitors: [date]
## What this means for [the decision]
[3 sentences]
## Compared
| | Us | A | B | C |
| Price for [a typical customer of yours] | | | | |
| Best for | | | | |
| Main weakness | | | | |
## Gaps we could own
## Their likely next move
[Marked as a guess, with the signs behind it]
## Not found
```

Work the price out for a real case, such as "5 people, 2,000 contacts, billed monthly". Plan names can't be compared, and bills can.

**One sales sheet per competitor**, short enough to read during a call:

```
## Against [competitor]                          checked [date]
They're a good choice when: [be honest, it builds trust]
We win when:
They'll say:                  | We say:
Ask the buyer:                [a question that shows the difference]
Never say:                    [claims that are out of date or not proven]
Proof:                        [links]
```

Every line about a competitor needs a claim in `checked.json`. If it's going on a public page, check it again on the day, compare like with like, and have a lawyer look if you name them.

## Next month

Keep `checked.json`. Run the research again, then:

```
python scripts/claims.py diff last-month.json checked.json
```

Report only `changed` and `new`, and what to do about each. `not_found_this_time` means the page moved or something was removed. Open it before you say they dropped it.

## Related skills

`review-mining` to go deeper on complaints, `pricing-page-review` to act on a price difference, `customer-panel` to see how your customers would react to a rival's offer.
