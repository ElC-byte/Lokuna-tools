---
name: testimonial-request
description: Writes testimonial request emails, customer review requests and case study invitations, with questions that lead to specific answers, a permission step and honest editing rules. Use when someone asks how to get testimonials, a review request email, a case study email or interview questions, social proof, or permission to use a customer quote.
compatibility: The script needs Python 3.9 or later. No packages to install.
---

# Testimonial request

Get a specific, true statement from a customer who's happy to give it, with clear permission. A vague quote ("Great product!") convinces nobody.

## Which one?

| Ask for | Effort for them | Good for |
| --- | --- | --- |
| Permission to use something they already wrote | A "yes" | Fast. Start here. |
| A short testimonial | 5 minutes | Home, pricing and product pages |
| A public review | 5 to 10 minutes | Review sites, search results |
| A case study | An hour, plus approval | Larger sales |

## Who and when

Ask soon after something good: a result they told you about, a problem you solved well, a renewal, a high NPS score. Don't ask during an open problem, in the first weeks, or right after a price increase.

Look first at what you already have: support messages, emails, calls, social posts.

## Emails

**They already said it**

> **Subject:** Can we quote you?
>
> Hi {{first_name}},
>
> You wrote this last week:
>
> > "{{exact_words}}"
>
> Could we put it on our website with your name, role and company? Just reply "yes", or change anything you like. "No" is fine too.
>
> {{sender}}

**A short testimonial**

> **Subject:** Two questions about {{product}}
>
> Hi {{first_name}},
>
> You mentioned that {{specific_result}}. Would you be happy for us to share that on our website?
>
> If so, two short answers are plenty:
>
> 1. What was it like before you had {{product}}?
> 2. What's different now?
>
> Write it the way you'd say it. I'll send you the final version before we use it.
>
> {{sender}}

**A public review**

> **Subject:** Would you review {{product}}?
>
> Hi {{first_name}},
>
> Would you write a short review of {{product}} on {{site}}? It helps other {{role}}s decide, and an honest one is the most useful, good and bad included.
>
> {{link}}
>
> {{sender}}

**A case study**

> **Subject:** Could we tell the story of {{result}}?
>
> Hi {{first_name}},
>
> I'd like to write about how your team {{what_they_did}}. It takes a 30-minute call. I'd write it, and nothing is published until you and your company approve every word.
>
> Is that something you could do? If your company has rules about this, I'm happy to talk to the right person.
>
> {{sender}}

One follow-up after about a week. Then stop.

## Questions that get detail

- What was happening that made you look for something?
- What did you worry about before buying?
- What can you do now that you couldn't before?
- Can you put a number on it? How did you measure it?
- What would you tell someone in your position?
- What could be better? (It makes the rest believable.)

## Edit honestly

You may correct spelling, and shorten if the meaning stays the same. You may not add claims, make numbers bigger, join two people or write it for them. **Never write a testimonial for a customer to sign unless every fact came from them,** and never create one with AI and present it as real. Send the final version, and get a yes to the exact words, name, photo, logo and places it will be used.

Save the approval with its date. Agree on how they can take it back, and check every year that the role and company are still right.

## Rewards and rules

In the US, FTC rules prohibit fake reviews and testimonials, and rewards that depend on a review being positive or negative. ([FTC guidance](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers)) In general:

- A thank-you is given whatever they write, and it's disclosed where it matters
- Employees, investors and partners say who they are
- Don't ask only happy customers for public reviews, or send unhappy ones elsewhere. Many sites forbid it.
- Some review sites ban any reward. Read theirs first.
- Results that aren't typical shouldn't be presented as if they were

Other countries have similar rules.

## Use it well

Put it next to the doubt it answers: a quote about setup beside "How long does it take?". Lead with the specific part. Show the full name, role and company, if allowed.

## Check who you're about to ask

One badly timed request can turn a happy customer into an annoyed one.

| Customer | What should happen |
| --- | --- |
| Says yes | No follow-up. A thank-you with the final text. |
| Doesn't answer | One follow-up, then never use the quote |
| Has a problem open | Isn't asked |
| Was asked last month | Isn't asked again |
| Works for you | Isn't asked, or the link is disclosed |

If you can run code, put your emails, triggers and confirmed facts in a file like [assets/sample-sequence.json](assets/sample-sequence.json), adapt [assets/test-customers.json](assets/test-customers.json), and run:

```
python scripts/test_emails.py sequence.json customers.json
```

It shows who gets what on which day. It also flags placeholders nobody fills in, amounts and dates that aren't in your confirmed facts, pushy phrases and competing links. Fix the cause, not the test. Without code, walk through the table by hand.

**Then have someone read it cold.** Give a fresh agent only the email, not your notes, and ask it to answer as the customer: *What do they want from me? How long will it take? What will they do with it?* A wrong or missing answer means the email isn't clear yet. Rewrite that sentence, and ask a new reader.

**Test the quote as a doubtful buyer.** Give a fresh agent the finished testimonial and ask: "What did this customer have before? What changed? Which part sounds like marketing?" If it can't answer the first two, go back with one more question. Don't fill the gap yourself.

**Keep a proof line for each quote:** the original words, where they said it, the approved text, the date they approved it, and where it's used. If a number is in it, add how they measured it.

## Deliver

Who to ask first and why, the email, the questions, the permission text, and where each quote would go. If the user gives you raw answers, return an edited version beside the original so they can compare.

## Related skills

`nps-survey`, `customer-interviews`, `review-mining`, `pricing-page-review`.
