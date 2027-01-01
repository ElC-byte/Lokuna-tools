---
name: win-back-emails
description: Writes win-back emails and a win-back campaign for customers who cancelled, matched to why they left and what has changed since, with timing, consent and stop rules. Use when someone asks for a win-back email, a "we miss you" email, reactivation of churned customers, a returning customer offer, or a campaign to former subscribers.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Win-back emails

Give a former customer a true reason to look again. If nothing has changed since they left, the best win-back email is the one you don't send.

## Start with the reason to come back

Ask what has changed for each reason people left:

| They left because | A real reason to write | If you don't have one |
| --- | --- | --- |
| Missing feature | It shipped, and here it is | Wait until it does |
| Too expensive | A smaller plan now exists | Don't guess at a discount. Ask the user. |
| Problems or bugs | It's fixed, and you can say what was fixed | Don't write |
| Not using it | Something that makes the first result faster | One low-pressure note at most |
| Needed it for a season | The season is coming back | Ask when they'll need it, at cancellation |
| Went to a competitor | One specific thing you now do better | Don't write |
| Payment failed | They may not know it ended | Use step 5 in `failed-payment-emails` |
| Closed the business | Nothing | Never write |

If the reasons aren't known, split former customers by plan and tenure, and start with those who used the product most.

## Check who can be contacted

- Remove anyone who unsubscribed, complained, disputed a charge or asked for their data to be deleted.
- This is marketing. In many countries you need consent, or a recent customer relationship within a set time. In Canada, a former customer can generally be contacted for up to two years after the relationship ends, unless they opt out. Tell the user to check the rule where their customers live.
- Every message needs an unsubscribe link and the company's postal address.
- An old list can hurt delivery. Start with the most recent former customers in small batches, and watch bounces and spam complaints.

## Timing

| Message | When | Job |
| --- | --- | --- |
| 1 | When the change that matters to them ships, or 30 to 60 days after leaving | The one thing that's different |
| 2 | 1 to 2 weeks later, only if they opened or clicked | Show it: a short example or their own numbers |
| 3 | Months later, only with a new reason | Another real change |

A message tied to a change beats a message tied to a calendar. No reply after two means stop.

## Write it

**The thing they asked for exists**

> **Subject:** {{product}} now does {{feature}}
>
> Hi {{first_name}},
>
> When you left {{product}} in {{month}}, you told us you needed {{feature}}. It's live now.
>
> {{one_sentence_on_how_it_works}}
>
> Your account is still here, with your {{saved_item}}. You can look around before paying for anything:
>
> {{link}}
>
> {{sender}}
>
> {{unsubscribe}}

Only say the account and data are still there if it's true.

**We fixed the problem**

> **Subject:** We fixed the {{problem}}
>
> Hi {{first_name}},
>
> You left {{product}} after the {{problem}} in {{month}}. You were right to be frustrated.
>
> We've since {{specific_fix}}. If you'd like to see for yourself, I've turned your account back on until {{date}}, with no charge and no card needed:
>
> {{link}}
>
> {{sender}}

**A smaller plan**

> **Subject:** A smaller {{product}} plan, {{price}} a month
>
> Hi {{first_name}},
>
> You said {{product}} cost too much for how much you used it. We now have a {{plan}} plan at {{price}} a month. It includes {{what_they_used}}, but not {{what_it_leaves_out}}.
>
> {{link}}
>
> {{sender}}

## Text rules

- Say something only a person who remembers them could say. "We miss you" fits anyone.
- Subject line: the change, not the emotion.
- Say what it costs and whether a card is needed.
- Don't act surprised that they left, and don't imply they made a mistake.
- An offer needs a price, an end date and the price afterwards. If you give former customers better prices than loyal ones, expect loyal ones to notice.

## Measure

Count people who came back **and** paid a second invoice. Keep a random group you don't write to, because some people return on their own. Track unsubscribes and spam complaints for each send.

## Walk six former customers through it

Writing to the wrong former customer costs more than not writing, so test who is left out.

| Customer | What should happen |
| --- | --- |
| Wanted the feature, and clicks | Gets both emails |
| Wanted the feature, doesn't open | Gets one |
| Left over price | Gets nothing about this feature |
| Came back on their own | Gets nothing |
| Unsubscribed long ago | Gets nothing, ever |
| Disputed the last charge | Gets nothing |

If you can run code, put your emails, triggers and confirmed facts in a file like [assets/sample-sequence.json](assets/sample-sequence.json), adapt [assets/test-customers.json](assets/test-customers.json), and run:

```
python scripts/test_emails.py sequence.json customers.json
```

It shows who gets what on which day. It also flags placeholders nobody fills in, amounts and dates that aren't in your confirmed facts, pushy phrases and competing links. Fix the cause, not the test. Without code, walk through the table by hand.

**Then have someone read it cold.** Give a fresh agent only the email, not your notes, and ask it to answer as the customer: *Why are they writing to me now? What's different? What will it cost me?* A wrong or missing answer means the email isn't clear yet. Rewrite that sentence, and ask a new reader.

**Then ask the reader to be someone who left angry.** If the email would make that person reply with an insult, it isn't ready for the list.

**Start with 50 people.** Read every reply and count complaints before you send the rest. Expect the reasons in your records to be wrong for some of them, and have an answer ready for "that's not why I left".

## Deliver

The groups worth writing to and those to leave out, one or two messages for each, timing, stop rules, and what the user must confirm before sending.

## Related skills

`cancellation-reason-analysis` to find the groups, `cancellation-emails`, `inactive-user-emails`, `customer-interviews`.
