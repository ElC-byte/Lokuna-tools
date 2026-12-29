---
name: card-expiry-emails
description: Writes and schedules card expiring emails and in-app notices that get customers to update a card before the next renewal fails, including backup payment methods and annual renewals. Use when someone asks for a card expiration reminder, "update your payment method" email, pre-dunning messages, or a way to prevent failed payments before they happen.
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

## Deliver

The rule for who gets a message, the schedule, the finished messages with placeholders listed, the stop rule (card changed, or subscription cancelled), and how to measure it.

## Related skills

`failed-payment-emails` for what happens after a failure, `renewal-reminder-emails` for annual plans, `stripe-dunning-setup` for settings.
