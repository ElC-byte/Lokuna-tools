---
name: card-expiry-emails
description: Writes and schedules card expiring emails and in-app notices that get customers to update a card before the next renewal fails, including backup payment methods and annual renewals. Use when someone asks for a card expiration reminder, "update your payment method" email, pre-dunning messages, or a way to prevent failed payments before they happen.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Card expiry emails

Get a card updated before the renewal, so there's no failed payment to recover. This is often called pre-dunning.

## First, who actually needs a message?

Many saved cards are updated automatically. Card networks tell processors such as Stripe about new numbers and dates for a lot of cards. So an email to everyone whose card expires this month asks many people to do something they don't need to do.

Contact a customer only when all of these are true:

- the card on file expires **before the next charge**, not just soon
- the processor hasn't already updated it
- there's no other valid payment method that would be charged
- the subscription will renew. Skip people who have already cancelled.

If the user can't check these, say what to query. In Stripe, compare the default payment method's `exp_month` and `exp_year` with the subscription's current period end. A card is valid through the last day of its expiry month.

## Ask for

Product, renewal date and amount, whether plans are monthly or annual, the update link, and whether Stripe's own expiring card email is on. Stripe can send one about a month before the default card expires. Don't send both.

## Schedule

| When | Channel | Who |
| --- | --- | --- |
| About 30 days before the charge | Email | Annual plans and large accounts |
| 7 to 10 days before the charge | Email | Everyone who meets the conditions above |
| Last 7 days | Notice in the product | People who can change billing, not every user |
| 1 to 2 days before | Email or text | Large renewals only, if the customer agreed to texts |

Two emails are enough. After that, the failed payment sequence takes over. Count back from the charge, not from the card's expiry date. For a monthly plan whose card expires on the 31st and renews on the 3rd, the deadline that matters is the 3rd.

## Messages

**Main email**

> **Subject:** Your card for {{product}} expires before your next payment
>
> Hi {{first_name}},
>
> The {{brand}} card ending in {{last4}} expires in {{expiry_month}}, and your next {{product}} payment of {{amount}} is on {{renewal_date}}.
>
> You can add the new card here:
>
> {{update_link}}
>
> If your bank has already sent the new details to us, you can ignore this.
>
> {{sender}}

**Annual renewal, to the person who handles billing**

> **Subject:** Check the card for your {{renewal_date}} {{product}} renewal
>
> Hi {{first_name}},
>
> Your yearly {{product}} plan renews on {{renewal_date}} for {{amount}}. The card we have, ending in {{last4}}, will have expired by then.
>
> You can change it here, or reply if you'd rather pay by invoice:
>
> {{update_link}}
>
> {{sender}}

Offer an invoice only if the business accepts them.

**In the product**

> Your card ending in {{last4}} expires before your next payment on {{renewal_date}}. **Update card**

Let people close it, show it again after a few days, and remove it as soon as the card changes.

**Backup payment method, after a card is updated**

> Your new card is saved. Want to add a second one? We'd only use it if this one fails.

Only write this if the product really works that way, and the customer agrees to it.

## Rules for the text

- Show the brand and last four digits, never more. It proves the email is real and tells the customer which card to replace.
- Say when the next charge is and how much. It's the reason to act.
- Don't warn about losing access. Nothing has gone wrong yet.
- Phishing emails look exactly like this. Send from your usual domain, link to your own domain, and never ask for card details by reply.

## Measure it

Compare two groups: customers whose card would have expired before the charge and who got the message, and similar customers from before you started. Look at the share whose renewal went through the first time. Don't count automatic card updates as a result of the email.

## Try it on five customers before you switch it on

The usual complaint about these emails is "I already changed my card". Prove that can't happen.

| Customer | What should happen |
| --- | --- |
| Ignores the first email | Gets both |
| The bank updated the card by itself | Gets neither |
| Updates it after the first email | Doesn't get the second |
| Already cancelled | Gets neither |
| Has a second card on file | Gets neither, if you really charge the backup |

If you can run code, put your emails, triggers and confirmed facts in a file like [assets/sample-sequence.json](assets/sample-sequence.json), adapt [assets/test-customers.json](assets/test-customers.json), and run:

```
python scripts/test_emails.py sequence.json customers.json
```

It shows who gets what on which day. It also flags placeholders nobody fills in, amounts and dates that aren't in your confirmed facts, pushy phrases and competing links. Fix the cause, not the test. Without code, walk through the table by hand.

**Then have someone read it cold.** Give a fresh agent only the email, not your notes, and ask it to answer as the customer: *Is this real or a scam? Which card do they mean? What happens if I do nothing?* A wrong or missing answer means the email isn't clear yet. Rewrite that sentence, and ask a new reader.

**If the reader says it could be a scam, fix that first.** Name the product, show the last four digits, link to your own domain, and tell people they can also go to billing by themselves.

**Check the dates on real data.** Take ten customers whose card expires in the next 60 days, and work out by hand who should get an email. Compare that with the list your rule produces. Months are the usual mistake: a card that expires 04/27 works until April 30.

## Deliver

The rule for who gets a message, the schedule, the finished messages with placeholders listed, the stop rule (card changed, or subscription cancelled), and how to measure it.

## Related skills

`failed-payment-emails` for what happens after a failure, `renewal-reminder-emails` for annual plans, `stripe-dunning-setup` for settings.
