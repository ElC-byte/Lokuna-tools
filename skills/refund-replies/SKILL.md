---
name: refund-replies
description: Decides and writes replies to refund requests, and drafts a clear refund policy for a subscription business, covering forgotten renewals, unused time, bugs, accidental purchases and requests outside the policy. Use when someone gets a refund request, asks how to say yes or no to a refund, wants a refund email template, or needs a SaaS refund policy.
---

# Refund replies

Answer a refund request quickly, fairly and the same way each time. The decision should be in the first sentence.

## Find out

What they asked for, what they paid and when, monthly or yearly, whether they've used it since the charge, why they're asking, what your policy says, and what earlier customers in the same position got. Also ask where the customer lives. Many consumers in the UK and EU can withdraw from an online purchase within 14 days, with exceptions, and your policy can't take that away.

## Decide

| Situation | Usual fair answer |
| --- | --- |
| Charged by mistake, twice, or after cancelling | Full refund, today, with an apology |
| Yearly plan renewed, they forgot, no use since | Refund it. Fighting costs more in disputes and reviews. |
| Something didn't work, and you couldn't fix it | Refund the time affected, or all of it |
| Changed their mind within your period or a legal one | Refund, no questions needed |
| Used it all month, then asked | Refer to the policy. Offer to stop the next renewal. |
| Months into a yearly plan | Follow the policy: often it stays active until the end and doesn't renew |
| Repeated requests from the same person | Policy, firmly and politely |

These are suggestions. The user decides. A refund you give willingly is usually cheaper than a dispute, which adds a fee and counts against your dispute rate. If a dispute is already open, **don't refund**. Use `chargeback-response`.

## Say yes

> **Subject:** Your refund is on its way
>
> Hi {{first_name}},
>
> I've refunded the full {{amount}} from {{date}}. Your bank usually shows it within {{bank_days}} days.
>
> I've also turned off renewal, so you won't be charged again. You can use {{product}} until {{access_date}}.
>
> {{sender}}

Write "I've refunded" only after it's done. Stripe says refunds usually take 5 to 10 business days to appear. Don't ask for a reason first. If you'd like to know, ask in one line at the end.

**It was your mistake**

> Hi {{first_name}},
>
> You're right, we charged you after you cancelled. I've refunded {{amount}}, and your plan is now closed.
>
> The cause was {{true_cause}}. {{what_was_fixed}}
>
> Sorry for the trouble.
>
> {{sender}}

## Say partly

> Hi {{first_name}},
>
> I can refund {{amount}}, which covers {{period}}, when {{problem}} stopped you from using it.
>
> Should I send that to your card, or would you rather have it as credit? It's your choice.
>
> {{sender}}

Don't push credit when a refund is due.

## Say no

> Hi {{first_name}},
>
> I can't refund this payment. Our policy covers the first {{days}} days, and yours was made on {{date}}.
>
> Here's what I can do: I've turned off renewal, so this is the last charge, and your account works until {{date}}. {{optional_help}}
>
> If something wasn't working for you, tell me and I'll look into it.
>
> {{sender}}

- Say no once, clearly. "Unfortunately, at this time" sounds like a maybe.
- Give the rule and the date, not a lecture about fairness.
- Offer something real that doesn't depend on them changing their mind.
- Never suggest they shouldn't contact their bank, and never threaten to close an account over it.

## When they're angry

Answer the request, not the tone. One sentence that shows you understood the problem, the decision, the next step. If they mention a dispute, a regulator or a lawyer, tell the user and suggest a person takes over.

## Write the policy

If there isn't one, draft it from the user's answers:

```
You can get a full refund within {{days}} days of {{first_payment_or_any_payment}}.

After that:
- Monthly plans: you can cancel any time and use {{product}} until the end of the month you paid for.
- Yearly plans: {{rule}}.

If we charged you by mistake, we'll always refund it.

To ask for a refund, write to {{email}}. We answer within {{time}}.

This policy doesn't limit any right you have by law.
```

Keep it on one screen, link it near the pay button and in receipts, and write down how staff handle exceptions so everyone gets the same treatment.

## Check that your answers are consistent

One reply can be fair and still be unfair next to the last one. Before you settle a rule or a policy, run it on these twelve requests and write the answer to each in one line:

| # | Request |
| --- | --- |
| 1 | Forgot a yearly renewal, noticed after 3 days, no use |
| 2 | The same, noticed after 5 months |
| 3 | The same, noticed after 3 days, but used it yesterday |
| 4 | Charged after cancelling |
| 5 | Two accounts by mistake, both paid for a year |
| 6 | A main feature was broken for 9 days |
| 7 | "I didn't like it", day 6 of the first month |
| 8 | Consumer in the EU, day 10, had used it |
| 9 | Company closed, 7 months left on a yearly plan |
| 10 | Third refund request from the same person |
| 11 | Polite request, just outside the period |
| 12 | Angry request with a public review threat, just outside the period |

**11 and 12 must get the same answer.** If the angry one gets more, you're teaching people to be angry. If two similar cases get different answers, the rule is missing a condition, so add it and run all twelve again. Where the law decides, as it may in 4 and 8, the policy can't.

If the user has past requests, use ten real ones too, with names removed. Compare what was decided then with what the policy says now, and point out the differences.

**Before a reply goes out,** give a fresh agent only the reply and ask: "Did I get my money? How much, and when? What happens to my account? Do I need to do anything?" All four need a clear answer. Then check the amount and date against the payment itself.

## Deliver

The decision with a one-line reason, the reply, what to do in billing, and whether the same thing has happened to others. If requests repeat, name the cause: often a missing renewal reminder.

## Related skills

`cancellation-emails`, `chargeback-response`, `renewal-reminder-emails`, `click-to-cancel-audit`.
