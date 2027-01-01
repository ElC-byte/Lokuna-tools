---
name: overdue-invoice-emails
description: Writes invoice reminder and overdue payment emails for business customers, from a friendly note before the due date to a final notice, plus replies to common delays such as missing purchase orders. Use when someone asks for a payment reminder email, overdue invoice email, unpaid invoice follow-up, accounts receivable or collections email, late payment letter, or help getting a client to pay.
compatibility: The script needs Python 3.9 or later. No packages to install.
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

## Run the whole chase against six customers

The embarrassing email is the one that ignores what the customer told you last week.

| Customer | What should happen |
| --- | --- |
| Pays early | Gets nothing |
| Pays two days late | Gets only the note before the due date |
| Gives a date, and keeps it | Chasing stops, and doesn't restart |
| Gives a date, and misses it | Gets a note about **that** date, not the standard reminder |
| Says the work was wrong | Every reminder stops until it's solved |
| Silence | Gets each stage, then a phone call |

If you can run code, put your emails, triggers and confirmed facts in a file like [assets/sample-sequence.json](assets/sample-sequence.json), adapt [assets/test-customers.json](assets/test-customers.json), and run:

```
python scripts/test_emails.py sequence.json customers.json
```

It shows who gets what on which day. It also flags placeholders nobody fills in, amounts and dates that aren't in your confirmed facts, pushy phrases and competing links. Fix the cause, not the test. Without code, walk through the table by hand.

**Then have someone read it cold.** Give a fresh agent only the email, not your notes, and ask it to answer as the customer: *What do I owe, for what, and by when? Can I pay from this email alone? How does the sender feel about me?* A wrong or missing answer means the email isn't clear yet. Rewrite that sentence, and ask a new reader.

**Read the final notice as the customer's lawyer would.** Is every date and amount right? Does the contract say what the email says it says? Will the user really do it on that day? If one answer is no, it isn't ready.

**With many open invoices,** sort them first: amount x days late, then the ones where nobody has answered. Combine several invoices to one customer in one email with a small table.

## Deliver

The email for the current stage, the next one with its date, and one line on what to do if there's no reply. Offer the full set only if asked.

## Related skills

`failed-payment-emails` for card renewals, `renewal-reminder-emails` before a yearly invoice, `refund-replies` when the charge itself is in question.
