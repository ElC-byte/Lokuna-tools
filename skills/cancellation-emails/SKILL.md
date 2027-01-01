---
name: cancellation-emails
description: Writes subscription cancellation emails, including the cancellation confirmation, a founder's feedback request, replies to customers who ask to cancel, and end-of-access notices. Use when someone needs a cancellation confirmation email, a response to a cancellation request, an offboarding email, or a "sorry to see you go" message that doesn't sound like one.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Cancellation emails

Write to people who are leaving in a way that leaves them willing to come back. The first job is always certainty: is it cancelled, when does access end, and will I be charged again?

## Ask for

Product and plan, whether the cancellation is **already complete**, the last day of access, what happens to data and for how long, any refund or final charge, how to restart, and who signs.

Never write "your subscription is cancelled" unless the user says it's done. If someone asked to cancel and it hasn't happened yet, the reply must say what will happen and when.

## Choose the message

| Situation | Message |
| --- | --- |
| Cancelled in the product | Confirmation, right away |
| Asked by email or chat | Do it, then confirm. Don't send them to a form if you can do it for them. |
| You want to know why | A question from a person, a day or two later |
| Access is about to end | One notice, a few days before |
| Failed payment ended the plan | Not this skill. See step 5 in `failed-payment-emails`. |

## Confirmation

> **Subject:** Your {{product}} plan is cancelled
>
> Hi {{first_name}},
>
> Your {{plan}} plan is cancelled. You won't be charged again.
>
> You can use {{product}} until {{access_end_date}}. After that, {{data_statement}}.
>
> You can export your data here: {{export_link}}
>
> If this wasn't you, reply to this email.
>
> {{sender}}

Send it at once and keep it factual. It's a record the customer may need. Don't add an offer. In the cancel flow they already said no.

## Reply to a request

> Hi {{first_name}},
>
> Done. Your {{plan}} plan is cancelled and you won't be charged again. You have access until {{access_end_date}}.
>
> {{specific_response}}
>
> {{sender}}

`{{specific_response}}` answers what they said. If they mentioned a bug: "You mentioned the export kept failing. I've passed that to our engineers." Only write it if it's true. If they gave no reason, leave it out.

**When they're within a yearly term,** say what the terms allow: "Your plan is paid until November 3. It won't renew, and you can use it until then." If they ask for money back, use `refund-replies`.

## The founder's question

> **Subject:** One question about {{product}}
>
> Hi {{first_name}},
>
> I'm {{sender}}, I started {{product}}. I saw you cancelled on {{day}}, and I'm not writing to change your mind.
>
> What was {{product}} missing for you?
>
> One line is plenty. I read every reply.
>
> {{sender}}

- Send it one or two days later, once
- From an address that reaches the person who signs it. "I read every reply" has to be true.
- One question. No survey link, no offer.
- If the customer already gave a reason, ask about that instead: "You said it was missing integrations. Which one did you need?"

## Before access ends

> **Subject:** Your {{product}} access ends on {{access_end_date}}
>
> Hi {{first_name}},
>
> A reminder that your {{product}} access ends on {{access_end_date}}. {{data_statement}}
>
> Export anything you need here: {{export_link}}
>
> If you'd like to keep your plan, you can turn it back on here: {{restart_link}}
>
> {{sender}}

## Tone

| Instead of | Write |
| --- | --- |
| "We're sad to see you go" | "Your plan is cancelled." |
| "Was it something we did?" | "What was it missing for you?" |
| "You'll lose everything" | "Your data is kept for 30 days." |
| "Before you go, here's 50% off!" | Nothing |
| "Your request is being processed" | The date it will be done |

## Legal notes to pass on

Some places require a prompt confirmation of cancellation in a form the customer can keep. A confirmation is a service message. A win-back offer is marketing, and it needs permission to send marketing in many countries. Keep them in separate emails.

## Check it with five people who are leaving

These emails overlap: a confirmation, a question, a refund and a notice can all land in one week.

| Customer | What should happen |
| --- | --- |
| Leaves without a word | Confirmation, one question, notice before access ends |
| Already said why | Isn't asked again |
| Changes their mind the next day | Gets no question and no "access ends" notice |
| Asked for money back | Gets an answer about the money, not a survey |
| Access ends the same day | One email that says so |

If you can run code, put your emails, triggers and confirmed facts in a file like [assets/sample-sequence.json](assets/sample-sequence.json), adapt [assets/test-customers.json](assets/test-customers.json), and run:

```
python scripts/test_emails.py sequence.json customers.json
```

It shows who gets what on which day. It also flags placeholders nobody fills in, amounts and dates that aren't in your confirmed facts, pushy phrases and competing links. Fix the cause, not the test. Without code, walk through the table by hand.

**Then have someone read it cold.** Give a fresh agent only the email, not your notes, and ask it to answer as the customer: *Is it cancelled? Will I be charged again? Until when can I get my data?* A wrong or missing answer means the email isn't clear yet. Rewrite that sentence, and ask a new reader.

**Compare the email with the truth.** Open the subscription in billing and check that the end date, the last charge and the data rule in the email match it. A confirmation that says one date while billing says another becomes the customer's evidence in a dispute.

**When a customer writes a long, upset message,** list every point they raise, and check that the reply answers each one or says who will.

## Deliver

Subject, message, when to send, and what to check first. Read it as the customer: do they know, without replying, that it's cancelled, when access ends, and that charges have stopped?

## Related skills

`cancel-flow-design`, `win-back-emails`, `refund-replies`, `customer-interviews`.
