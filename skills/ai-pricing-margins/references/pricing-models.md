# Choosing how to charge

## Choose the unit first

The unit is what the number on the bill counts. A good one passes all five:

1. The customer already counts it: tickets, documents, minutes, contacts
2. More of it means they got more value
3. Your cost goes up roughly with it
4. They can guess next month's number
5. They can't easily cheat it, and wouldn't avoid using the product to save it

Tokens fail 1 and 4. "Messages" often fail 2. "Resolved tickets" pass most, but you need a clear rule for what counts as resolved, and you carry the cost of failures.

## The models

**Per seat.** Easy to buy, easy to predict. Risky when one seat can start a thousand jobs. Add a fair-use limit per seat, in plain words.

**Credits.** Useful when a small action costs one cent and a big one costs a dollar. Show the price list in the product ("a report is 5 credits"), show the balance, and decide in advance whether unused credits carry over. Don't change what a credit buys without notice. People see that as a hidden price rise, and they're right.

**Pay for use.** Your margin is safe, and your revenue moves up and down with theirs. Offer a spending cap that the customer sets. Without one, a runaway script becomes a refund and an angry post.

**Base plus extra use.** A fixed price covers normal use, and heavy users pay more. Set the included amount near the use of your 80th percentile customer, so four in five never think about it.

**Per result.** You're paid only when it works. This needs a definition both sides can check, and a success rate you've measured yourself.

**Bring your own key.** The customer pays the model provider, and you charge for the software. Good for developers. Most others won't do it.

## Free plans and trials

- Cap the cost, not only the days. One free user can cost more than ten paid ones.
- Give enough to reach the first real result once, and a bit more.
- Watch for the same person making many accounts.

## Writing `plans.json`

```json
[
  {"name": "Flat $79", "per_customer": 79},
  {"name": "Per seat $29", "per_seat": 29},
  {"name": "$39 with 50 reports, then $0.80", "per_customer": 39, "included_actions": 50, "per_extra_action": 0.8}
]
```

Credits work the same way if every action costs the same number of credits. If they don't, set `actions` in the usage file to the credits used.

Each test applies one plan to every paying customer. To compare a set of plans, run each group of customers separately, and add up the profit.

## Changing the price later

Models get cheaper and people use more, often at the same time. Put a date in the calendar to run this again every quarter, and after any change of model. Avoid "unlimited". If you've already promised it, honour it for the people who bought it, and stop selling it.
