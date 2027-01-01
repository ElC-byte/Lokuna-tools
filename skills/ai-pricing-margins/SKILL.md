---
name: ai-pricing-margins
description: Works out the real AI cost and profit of each customer from usage data, finds customers and plans that lose money, and tests seat, credit, usage and hybrid prices on the same customers, including three times the usage and model price changes. Use when someone asks how to price an AI product, about AI gross margin, token costs or LLM unit economics, credits or usage-based pricing, or fears that heavy or free users cost more than they pay.
---

# AI pricing and margins

Normal software costs almost nothing per extra use. AI doesn't. Two customers on the same $49 plan can cost $2 and $180. An average hides that, so this skill works customer by customer.

All the maths is done by a script, because a wrong price based on a slip in arithmetic is expensive. You choose what to test and explain what it means.

## Ask for

1. **Customers for one full month:** ID, plan, amount paid, seats. No names or emails.
2. **AI usage for the same month:** customer ID, model, input tokens, output tokens, cached tokens, and whether the request failed or was a retry
3. **Model prices:** open the provider's own price page **today** and write down the date. Never use a price from memory, because they change often.
4. **Other costs that grow with use:** search, voice, images, hosting, payment fees
5. **What one "action" is** to the customer: a report, a resolved ticket, a minute of audio. They don't buy tokens.
6. The margin they need. If they don't know, run 0.7 and say it's an example, not a rule.

**No usage log?** Take 20 to 50 real requests, count their tokens, multiply by how often people do it, and mark everything as an estimate. Then help them log the customer ID, model and tokens on each request, starting today. It's the most useful thing they can do.

**Discounts and yearly plans:** use what was paid, not the list price. Divide yearly payments by 12.

## 1. Set up the files

The headers are described at the top of [scripts/margins.py](scripts/margins.py), and there are samples in `assets/`. Three mistakes to look for:

- **Cached tokens counted twice.** Some providers include them in input tokens and some don't. Check their docs, and subtract them if they're included.
- **Hidden requests.** Retries, background jobs, safety checks, embeddings, your own testing, and chats that send the whole history again each time.
- **Different months** in the two files.

## 2. Run it

```
python scripts/margins.py customers.csv usage.csv rates.json --target 0.7 --plans plans.json
```

Before you use the result, compare the total AI cost with the provider's invoice for that month. If they're more than 10% apart, find out why first. Every number below depends on it.

## 3. Read it in this order

1. **`plans`:** which plans make money? Compare `ai_cost_middle_customer` with `ai_cost_heavy_customer`. If heavy is ten times the middle, a flat price is a bet on who signs up.
2. **`losing_money_on`:** look at each one. Is it a great customer on the wrong plan, a misuse, or a bug?
3. **`heaviest_tenth_share_of_ai_cost`:** above half, limits matter more than price.
4. **`failed_and_retried_cost`:** the customer got nothing for this. Fix it before raising a price.
5. **`free_users_cost`:** a marketing cost. Compare it with what you'd pay to get the same customers another way.
6. **`actions_a_month_at_target`:** how much a typical customer can use before you miss your margin

## 4. Lower the cost before raising the price

Go through this list with the numbers in hand, and estimate the saving for each with the script by changing `rates.json` or the usage file:

- Send easy requests to a cheaper model, and check the quality with `ai-feature-evals`
- Cache the instructions and documents that repeat
- Send less: shorter history, only the relevant parts of a document
- Limit the length of the answer
- Use the provider's cheaper batch option for work nobody is waiting for
- Stop after one retry, and fix what makes requests fail

## 5. Test prices

Put up to four options in `plans.json`. [references/pricing-models.md](references/pricing-models.md) explains when each model fits, how to choose the unit, and how to set limits people accept.

| Model | Fits when | Breaks when |
| --- | --- | --- |
| Per seat | Use grows with people | One person automates everything |
| Credits | Actions differ a lot in cost | Nobody knows what a credit gets them |
| Pay for use | Buyers know their volume and like control | Bills surprise people |
| Base plus extra use | Most products with both light and heavy users | The included amount is so low that everyone pays extra |

For each option, look at four things: the profit today, `usage_x3`, `model_price_x2`, and `bills`, which shows how many customers would pay more and by how much. An option that's best today but loses money at three times the use isn't best.

**Every option assumes that nobody leaves or changes what they do.** They will. Say this next to the numbers.

## 6. Recommend

```
# AI pricing: [product], [month]
Model prices from [link], checked [date]. Calculated cost is within [x]% of the invoice.

## The short version
You keep $[x] of every $100 customers pay. [Plan] makes money, [plan] doesn't. [The one change to make]

## Profit by plan
| Plan | Customers | Revenue | AI cost | Profit | Margin | Middle / heavy customer |

## Customers you lose money on
[How many, why, and what to do with each kind]

## Lower the cost first
[Each change, its saving per month, and the risk]

## Prices I tested
| Option | Profit today | 3x use | Model price x2 | Pay more / less | Biggest rise |

## What I'd do
[The price, what's included, the limit, what happens at the limit, and who keeps the old price]

## What this doesn't know
```

Turn the limit into words a customer understands: "about 40 reports a month", not "2 million tokens". Set it so that most customers never reach it. Warn them at 80%. At 100%, offer a choice and don't cut off work halfway.

For current customers, start with new sign-ups only. Look at 30 to 60 days of results, then decide about the rest.

## Rules

- Don't invent usage, prices or a "typical AI margin".
- Don't recommend a price only because the margin is good. It also has to be worth it to the buyer, and this file can't tell you that. Suggest how to find out.
- Keep customer data on the user's computer. The script doesn't send anything.

## Related skills

`pricing-page-review` to present the new price, `customer-panel` to find the objections, `price-increase-emails` to tell current customers, `ai-feature-evals` before switching to a cheaper model.
