# Failed payment email sequence

Complete messages to adapt. Replace every `{{placeholder}}`, and delete any sentence that isn't true for the business.

- [Step 1: the payment just failed](#step-1-the-payment-just-failed)
- [Step 2: still unpaid](#step-2-still-unpaid)
- [Step 3: a personal note](#step-3-a-personal-note)
- [Step 4: access is about to change](#step-4-access-is-about-to-change)
- [Step 5: access has changed](#step-5-access-has-changed)
- [Payment received](#payment-received)
- [Text messages](#text-messages)

## Step 1: the payment just failed

**Expired card**

Subject: The card for {{product}} has expired

> Hi {{first_name}},
>
> The card we have for your {{product}} subscription has expired, so today's {{amount}} payment didn't go through.
>
> Nothing has changed on your account. You can add a new card here:
>
> {{payment_link}}
>
> {{sender}}

**A retry is scheduled**

Subject: We'll try your {{product}} payment again on {{retry_date}}

> Hi {{first_name}},
>
> Today's {{amount}} payment for {{product}} didn't go through. We'll try the same card again on {{retry_date}}, so you may not need to do anything.
>
> If you'd rather use another card, you can change it here:
>
> {{payment_link}}
>
> {{sender}}

**The bank needs the customer to confirm**

Subject: Your bank needs you to confirm a {{product}} payment

> Hi {{first_name}},
>
> Your bank wants you to confirm the {{amount}} payment for {{product}} before it goes through. It takes one step:
>
> {{confirmation_link}}
>
> Your account keeps working in the meantime.
>
> {{sender}}

**It was our mistake**

Subject: A payment problem on our side

> Hi {{first_name}},
>
> We had a technical problem while taking your {{amount}} payment for {{product}}. Your card is fine and you don't need to do anything. We'll try again on {{retry_date}}.
>
> Sorry about that.
>
> {{sender}}

## Step 2: still unpaid

Subject: Your {{product}} payment is still open

> Hi {{first_name}},
>
> The {{amount}} payment for {{product}} from {{failed_date}} still hasn't gone through.
>
> Your account works as usual until {{access_end_date}}. To keep it that way, pay or change your card here:
>
> {{payment_link}}
>
> If someone else handles billing, you can forward this to them. The link works without signing in.
>
> {{sender}}

Delete the last sentence if the link needs a login.

## Step 3: a personal note

Send this from a real person's address. Best kept for accounts where someone will read the reply.

Subject: Can I help with your {{product}} payment?

> Hi {{first_name}},
>
> I noticed your {{product}} payment hasn't gone through since {{failed_date}}. Is something getting in the way, like a card limit or a purchase order?
>
> Reply and tell me, and I'll sort out what I can. If it's just the card, this link is the fastest way:
>
> {{payment_link}}
>
> {{sender}}, {{role}}

## Step 4: access is about to change

Subject: Your {{product}} account changes on {{access_end_date}}

> Hi {{first_name}},
>
> We still haven't been able to take the {{amount}} payment for {{product}}. If it isn't paid by {{access_end_date}}, {{what_happens}}.
>
> You can pay here:
>
> {{payment_link}}
>
> {{data_sentence}}
>
> {{sender}}

`{{what_happens}}` must be the real consequence, for example "your account becomes read-only". `{{data_sentence}}` says how long data is kept. Leave it out if the user hasn't confirmed it.

## Step 5: access has changed

Subject: Your {{product}} account is {{paused_or_closed}}

> Hi {{first_name}},
>
> We couldn't take your payment, so your {{product}} account was {{paused_or_closed}} today. We won't try your card again.
>
> If you'd like to come back, you can pay and pick up where you left off here:
>
> {{restart_link}}
>
> If you meant to leave, there's nothing you need to do.
>
> {{sender}}

"We won't try your card again" is only true if retries have stopped. Check before using it.

## Payment received

Close the loop, especially after step 2 or later.

Subject: Your {{product}} payment went through

> Hi {{first_name}},
>
> Your {{amount}} payment for {{product}} went through. Everything is up to date and there's nothing else to do.
>
> {{sender}}

## Text messages

Texts need their own permission in many countries. Send one per failed payment, during the day in the customer's time zone.

> {{product}}: your {{amount}} payment didn't go through. Your account still works. Pay or change your card: {{short_link}} Reply STOP to opt out.

> {{product}}: your account changes on {{access_end_date}} because a {{amount}} payment is open. Pay here: {{short_link}} Reply STOP to opt out.
