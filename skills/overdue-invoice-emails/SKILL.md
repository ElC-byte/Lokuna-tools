---
name: overdue-invoice-emails
description: Writes invoice reminder and overdue payment emails for business customers, from a friendly note before the due date to a final notice, plus replies to common delays such as missing purchase orders. Use when someone asks for a payment reminder email, overdue invoice email, unpaid invoice follow-up, accounts receivable or collections email, late payment letter, or help getting a client to pay.
---

# Overdue invoice emails

Get invoices paid while keeping the customer. Most late invoices are stuck, not refused: wrong contact, missing purchase order, an approval, a payment run every two weeks. Good reminders find out which.

This skill is for invoices a customer pays by hand. For cards that failed on a subscription, use `failed-payment-emails`.

## Ask for

1. Invoice number, amount, currency, issue date and due date
2. What it was for
3. Who has been contacted, when, and what they said
4. How the customer usually pays, and whether they need a purchase order
5. What the contract says about late fees, interest or pausing work
6. How much the relationship matters, and what the user is really willing to do

Work out how many days late it is from the due date and today's date. Don't rely on the user's estimate. Never mention a late fee, interest, legal action or a credit agency unless the user confirms that the contract allows it and that they'll do it.

## Choose the stage

| Stage | When | To | Purpose |
| --- | --- | --- | --- |
| Before it's due | 3 to 7 days before | Billing contact | Catch problems early |
| Just late | 1 to 5 days after | Billing contact | Assume it slipped |
| Late | 10 to 15 days | Billing contact, copy the person who bought it | Ask for a payment date |
| Very late | 30 days | Both, and offer a call | Find the blocker, set a date |
| Final notice | When the user is ready to act | Decision maker | State what happens and when |

Larger invoices deserve a phone call at the third stage. Suggest it.

## Write it

- **Subject:** company, invoice number, amount, due date. A finance person searches for these: "Invoice 1042 from Northbeam, $4,800, due March 3".
- Attach the invoice again and add the payment link or bank details. If bank details have changed, tell the customer to confirm by phone on a number they already have. Fake "new bank details" emails are a common fraud.
- One question that's easy to answer: "What date is it scheduled for?" works better than "Can you look into this?"
- Get firmer by being more specific, not by being colder.

**Before it's due**

> Hi {{first_name}},
>
> Invoice {{number}} for {{amount}} is due on {{due_date}}. I've attached it again.
>
> Do you need anything from us to process it, like a purchase order number or a supplier form?
>
> {{sender}}

**Just late**

> Hi {{first_name}},
>
> Invoice {{number}} for {{amount}} was due on {{due_date}}, and I can't see the payment yet. It may already be on its way.
>
> If not, you can pay here: {{link}}
>
> {{sender}}

**Late**

> Hi {{first_name}},
>
> Invoice {{number}} for {{amount}} is now {{days}} days late. Could you tell me which date it's scheduled to be paid?
>
> If something is holding it up, tell me what and I'll help fix it today.
>
> {{sender}}

**Very late**

> Hi {{first_name}},
>
> I've written on {{dates}} about invoice {{number}} for {{amount}}, due on {{due_date}}. I'd like to sort this out with you.
>
> Can we agree on a payment date by {{reply_date}}? If paying in one go is the problem, I'm open to {{option}}.
>
> {{sender}}

**Final notice**

> Hi {{first_name}},
>
> Invoice {{number}} for {{amount}} has been unpaid since {{due_date}}. If we don't receive payment or an agreed date by {{deadline}}, we will {{confirmed_action}}, as set out in {{contract_section}}.
>
> I'd much rather agree on a plan. You can reach me at {{phone}}.
>
> {{sender}}

## When they reply

| They say | Do this |
| --- | --- |
| "It's in the next payment run" | Ask for the date. Set a reminder for the day after. |
| "We need a PO number" | Ask who issues it. Send the corrected invoice the same day. |
| "I never got it" | Resend, confirm the right address, agree on a new date in writing |
| "There's a problem with the work" | Stop reminders. Separate the part in dispute from the part that isn't, and ask for payment of the rest. |
| "We can't pay right now" | Offer a dated plan in writing, if the user agrees. Get the first payment quickly. |
| Nothing at all | Call. Then try another contact. |

## Limits

Collecting a debt has legal rules, and they're stricter when the customer is a person rather than a business. Don't write threats, and don't contact the customer's own clients or colleagues to shame them. For a letter before legal action, tell the user to speak to a lawyer in the customer's country.

## Deliver

The email for the current stage, the next one with its date, and one line on what to do if there's no reply. Offer the full set only if asked.

## Related skills

`failed-payment-emails` for card renewals, `renewal-reminder-emails` before a yearly invoice, `refund-replies` when the charge itself is in question.
