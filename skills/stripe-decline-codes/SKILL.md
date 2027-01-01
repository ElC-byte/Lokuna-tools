---
name: stripe-decline-codes
description: Explains Stripe and bank decline codes such as do_not_honor, generic_decline, insufficient_funds, card_declined, code 05 and code 51, and says whether to retry, what to do next and what to tell the customer. Use when someone pastes a decline code or a list of failed charges, asks why a card was declined, or wants to know which failed payments are worth retrying.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Stripe decline codes

Turn a decline code into three answers: what it means, whether trying again can work, and what to say to the customer.

## Workflow

1. **Find the most specific code.** A Stripe charge can carry an error code (`card_declined`), a decline code (`insufficient_funds`) and a network code (`51`). Use the decline code. `card_declined` alone only says that it failed.
2. **Look it up** in [references/codes.md](references/codes.md), which has 63 codes with advice for each. If the code isn't there, say so and check [Stripe's list](https://docs.stripe.com/declines/codes). Don't guess from the name.
3. **Read the advice code if there is one.** Stripe exposes `network_advice_code` on some declines. If the network says not to try again, that beats the general advice for the code.
4. **Answer** in the format below. For more than one charge, group them first.

## The four groups

| Group | Meaning | Next step |
| --- | --- | --- |
| **Try again later** | A temporary limit, such as funds, a daily cap or a bank that couldn't be reached | Let the scheduled retries run. Tell the customer when. |
| **Customer must act** | Expired card, wrong details, or the bank wants confirmation | Send a link. Retrying the same details won't help. |
| **Use another payment method** | The bank won't approve this card for this kind of payment | Ask for another card. Stop retrying. |
| **Fix it on your side** | A setup problem, a duplicate, an unsupported currency or a Radar rule | Fix it before contacting the customer |

## Retry rules

- Stripe recommends at most eight retries for charges that can be retried. More tries can look like fraud to banks and hurt your other payments.
- Never retry a hard decline on the same card. A new card or the bank's approval has to come first.
- Don't change the amount or split the charge to get around a decline.
- A bank often sends a vague code on purpose. `generic_decline` and `do_not_honor` mean "ask the bank", not "fraud".

## Talking to the customer

- Never tell a customer their card was reported lost or stolen, or that fraud is suspected. Say the bank didn't approve the payment. Stripe gives the same advice.
- Don't name a lack of funds. Say the payment didn't go through.
- For vague codes, the customer's bank is the only one who knows. Give them the date, the amount and the name on their statement, so the bank can find it.

## Answer format

**One code**

> **`do_not_honor` (network code 05)**
> **Means:** the bank refused and gave no reason.
> **Retry?** Once or twice through your normal schedule. After that, no.
> **Do next:** ask the customer to call their bank or use another card.
> **Tell the customer:** "Your bank didn't approve the payment and didn't say why. You can use another card here, or ask your bank to allow it: [link]"

**A list of charges**

| Group | Charges | Amount | Codes | Do next |
| --- | --- | --- | --- | --- |

Then name the largest group and the one action that helps most. Keep currencies apart. If a big share has no decline code, say so, because it limits the conclusion.

## A whole export

For more than a few charges, let the script do the sorting and adding:

```
python scripts/triage.py charges.csv
```

It needs `amount`, `currency` and `decline_code`. Add `network_decline_code` and `advice_code` if you have them. There's a sample in [assets/sample-charges.csv](assets/sample-charges.csv). It groups charges by what to do next, keeps currencies apart, lists codes that aren't in the reference, and picks out charges where Stripe passes on `do_not_try_again`.

Count invoices as well as charges. One customer whose card was tried eight times isn't eight customers. If the file has an invoice ID, remove the repeats first, and keep the latest try.

**Turn it into work, in this order:**

1. **Your side:** setup problems, since each one can block many customers
2. **Customer must act:** send the link today. Waiting for a retry wastes days.
3. **Another card:** stop the retries, then ask
4. **Try again later:** leave these to the schedule, and check that the next retry really exists

**Compare with an earlier period** of the same length if you can. The share of each group matters more than its size. If "expired card" doubled, look at your reminders. If one bank or country doubled, look for a change on your side.

## When it's more than one customer

One declined card is a customer problem. A sudden rise is usually yours. Check, in this order: a change to checkout or billing, one country or currency, one card brand or bank, a new Radar rule, card testing (many small attempts with different cards), and a change in the name on the statement.

## Limits

The code is what the bank chose to share. It isn't proof of why. Don't tell the user a customer is short of money or committing fraud because of a code.

## Related skills

`failed-payment-emails` to write the message, `stripe-dunning-setup` for retries, `failed-payment-analysis` for a full export.
