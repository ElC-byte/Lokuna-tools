---
name: click-to-cancel-audit
description: Checks a subscription sign-up, renewal and cancellation experience against current auto-renewal and cancellation rules in the US, UK, EU and Canada, and lists the gaps to fix. Use when someone asks about click-to-cancel, auto-renewal law, ROSCA, the California automatic renewal law, the UK DMCC subscription rules, the EU withdrawal button, or whether their cancel flow is legal or a dark pattern.
---

# Click-to-cancel audit

Compare how a subscription really works with what the rules ask for, and give the user a list of gaps to fix and questions for their lawyer. This is a structured check, not legal advice. Say so once, at the top of the report.

## Before you start

1. **Who are the customers?** Consumers or businesses, and in which countries and states. Most of these rules protect consumers. Sole traders and small businesses can be covered in some places.
2. **How do people sign up?** Online, by phone, through an app store.
3. **What renews?** Monthly, yearly, a free trial that turns into a paid plan, a promotional price that ends.
4. **What can you look at?** Ask for the checkout, the confirmation email, the renewal reminder, the account page and every cancel screen. Judge what you see. If you haven't seen a screen, mark it "Not checked".

## Check the law is current

These rules change often. [references/rules.md](references/rules.md) lists what applied when this skill was written, in December 2026, with sources. If you can browse, open the sources for each place that matters and look for newer changes before you rely on them. If you can't, tell the user the date of the information.

## The checks

These cover what the rules have in common. Meeting them all is a sensible design target everywhere.

**Before payment**

- [ ] Price, how often it's charged, and that it renews are next to the pay button, not only in the terms
- [ ] For a trial: the date it ends and the amount charged after
- [ ] For a promotional price: how long it lasts and the full price
- [ ] How to cancel is stated
- [ ] The customer actively agrees to the renewal. No box ticked in advance.

**After payment**

- [ ] A confirmation the customer can keep, with the price, the renewal and how to cancel
- [ ] Notice before a trial converts or a yearly plan renews, where required
- [ ] Notice before a price change, with a way to leave

**Cancelling**

- [ ] If they signed up online, they can cancel online
- [ ] Easy to find when signed in, and described in plain words
- [ ] No call, chat or email needed
- [ ] An offer to stay can be refused in one step, and doesn't repeat
- [ ] Questions are optional
- [ ] A clear end: "Your plan is cancelled", with the date access ends
- [ ] A confirmation email
- [ ] No charge after cancelling

**Records**

- [ ] Proof of what the customer saw and agreed to, with a date
- [ ] Cancel requests logged, including those sent to support

## Dark patterns to flag

Hidden or grey cancel links, buttons that shame ("No, I hate saving"), "Cancel" that means close the window, countdowns that reset, several "are you sure" screens, claims about lost data that aren't true, and a cancel page that errors on phones.

## Rate each gap

| Level | Meaning |
| --- | --- |
| **Fix now** | A rule in a place they sell appears to require it, and it's missing |
| **Fix soon** | Common to several rules, or likely to cause complaints and disputes |
| **Improve** | Good practice |
| **Ask a lawyer** | Depends on facts or an interpretation you can't settle |

Don't write "you're compliant" or "this is illegal". Write what's missing, the rule it relates to, and how sure you are.

## Work so that someone else can check it

**Collect the evidence first, judge later.** Go through sign-up, renewal and cancelling once, and log each screen before you compare it with any rule:

```
# | Step | Seen on (date, device) | Exact words | Clicks so far | Screenshot
```

Copy the words, including the small print. "Mentions renewal" isn't evidence, but "Renews automatically at $49/month" is.

**Take one place at a time.** If you can start subagents, give each one a single country or state, the log and the rules for that place. One reader covering five sets of rules blends them, and reports the strictest as if it applied everywhere.

**Then have the gaps challenged.** Give a new agent your findings and the log, and ask it to argue the other side of each: is it really missing, or on a screen we didn't open? Does this rule cover this kind of customer? Is the source current? Move anything that doesn't survive to "Ask a lawyer" or "Not checked".

**Test it, don't only read it.** On a test account, time how long cancelling takes against signing up, count the steps in both, and try it on a phone. If cancelling takes more steps, show the two lists side by side. It's the clearest finding you can hand over.

After the fixes, check the same steps again and update the log. An audit that nobody rechecks is only a list.

## Report

```
This is a design and process check, not legal advice.

## Scope
Places, customer type, screens seen, screens not seen, date of the rules used.

## Fix first
The three most important gaps, with the new text or design.

## All findings
| Step | What we saw | Gap | Rule | Level | Fix |

## Questions for your lawyer
```

Write the replacement text for every gap that's about wording. For new cancel screens, use `cancel-flow-design`.

## Related skills

`cancel-flow-design`, `cancellation-emails`, `renewal-reminder-emails`, `price-increase-emails`.
