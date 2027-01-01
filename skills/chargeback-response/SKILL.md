---
name: chargeback-response
description: Writes a chargeback response or dispute rebuttal letter for a software or subscription business, matched to the dispute reason, with an evidence checklist and an honest view on whether to fight or accept. Use when someone gets a Stripe dispute or chargeback, asks for a chargeback rebuttal letter, dispute evidence, a representment letter, or how to respond to "fraudulent", "subscription canceled" or "product not received" disputes.
---

# Chargeback response

Help the user decide whether to answer a dispute, then write a response a bank reviewer can check in a couple of minutes.

## First

1. **Find the deadline.** On Stripe it's shown on the dispute, usually 7 to 21 days after it opens, depending on the card network. Missing it means losing.
2. **You usually get one chance.** On Stripe, evidence can't be changed after it's submitted. Gather everything first.
3. **Is it an inquiry or a dispute?** With an inquiry, the money often hasn't been taken yet. A refund can end it there.
4. **Don't refund a formal dispute** on top of it. The bank may already have returned the money, so you could pay twice.

Ask for the reason shown, amount, dates of the charge and dispute, what was sold, what the customer has done since, all messages with them, and the terms they agreed to. Card numbers aren't needed. Don't ask for them.

## Fight or accept?

| Accept when | Fight when |
| --- | --- |
| The customer is right: charged after cancelling, charged twice, or a refund you promised | You have records that answer the exact reason |
| You have no proof of the thing in question | The customer kept using the product after the charge |
| The card really was stolen | It was a person you know, who recognized the charge |

Say it honestly. If the evidence is weak, tell the user. Accepting can also be the right choice when the amount is small and the time isn't worth it. The dispute fee and the effect on your dispute rate usually stay either way.

## Answer the reason

Evidence that doesn't match the reason doesn't help, however strong it is.

| Reason in Stripe | The bank is asking | Strongest evidence |
| --- | --- | --- |
| Fraudulent | Did the real cardholder do this? | 3D Secure result, address and CVC match, same device or IP as earlier undisputed payments, messages from the customer |
| Subscription canceled | Did they cancel before the charge? | Cancellation date or none on record, terms shown at signup, renewal notice, use after the charge |
| Product not received | Did they get access? | Sign-in and activity logs after payment, welcome email, files they created |
| Product unacceptable | Was it as described? | What the page said, support messages, attempts to fix it, refund policy |
| Duplicate | Were these two separate purchases? | Both invoices with what each was for |
| Credit not processed | Was a refund owed? | Refund policy shown at purchase, proof of refund or why none was due |
| Unrecognized | Does the cardholder know this charge? | Name on the statement, receipt, account in their name, use |

**Earlier payments help with fraud claims.** For some Visa fraud disputes, two earlier undisputed payments with matching details, such as the same IP address or device, can move responsibility back to the bank. Rules change, so check Stripe's dispute page for what applies.

## Write the response

One page. Facts in order. No anger and no opinion about the customer.

```
Re: Dispute {{dispute_id}}, {{amount}} charged on {{charge_date}}

This charge is valid. {{one sentence that answers the reason}}.

What happened
- {{date}}: {{customer}} signed up for {{plan}} and agreed to {{terms}} (Exhibit A)
- {{date}}: {{charge or renewal}}, receipt sent to {{masked_email}} (Exhibit B)
- {{date}}: signed in and {{specific use}} (Exhibit C)
- {{date}}: {{last contact, or "no request to cancel or refund before the dispute"}} (Exhibit D)

Why the claim doesn't match
{{Two or three sentences that connect the exhibits to the reason.}}

We ask that the dispute be decided in our favor.

{{name}}, {{company}}, {{contact}}
```

**Exhibits.** Label each one and point to the exact line that matters. Use a cropped screenshot with the date visible, not twenty pages of logs. Put the terms **as they were shown** when the customer bought. Hide other customers' data.

## Rules

- Every statement must have a record behind it. Leave out what can't be shown. False evidence can bring serious trouble.
- Never create, edit or backdate a record.
- Don't contact the customer to pressure them. A polite question is fine: if it was a mistake, they can ask their bank to withdraw the dispute. Get that in writing, and still submit your evidence.
- Don't promise a win. Banks decide, and reviews can take two to three months.

## Prevent the next one

Based on the reason, suggest one or two: a clear name on the card statement, a renewal reminder, a cancel link people can find, a receipt with a support address, faster refunds, 3D Secure for risky payments, or Radar rules.

## Build the evidence before the letter

Fill this in first. The letter only says what the table can prove:

| What the bank needs to believe | Record | Date on it | Shows it on its own? | Have / missing |
| --- | --- | --- | --- | --- |
| They agreed to a plan that renews | | | | |
| They got what they paid for | | | | |
| They didn't cancel before the charge | | | | |
| [the claim in this dispute] is wrong | | | | |

The last line matters most. If it's empty, consider accepting.

**Put it on a timeline** with sign-up, notices, the charge, each use, each message and the dispute, all in one time zone. Gaps and surprises show up here, such as a cancel request in the support inbox two days before the charge. Search every inbox for the customer's address before you write "they never contacted us".

## Have it read by the bank

Give a fresh agent only the letter and the exhibits, with this brief: "You review 100 of these a day. You have two minutes. The cardholder says: [the claim]. You weren't there, and you trust documents, not adjectives. Who wins, and which exhibit decided it? What would the cardholder answer?"

- It names a different exhibit than you'd expect: move the strong one up
- It can't decide: the letter answers the wrong question
- It finds a hole: close it with a record, or change the advice to accept

Then check each date and amount in the letter against the exhibit once more. One wrong date makes the reviewer doubt the rest.

## Deliver

The recommendation with its reason, the deadline, a checklist of evidence marked have, missing or not needed, the letter, and one step to prevent the next. Mark missing facts as `{{placeholders}}`.

## Related skills

`refund-replies`, `renewal-reminder-emails`, `click-to-cancel-audit`, `cancellation-emails`.
