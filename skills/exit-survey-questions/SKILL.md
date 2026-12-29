---
name: exit-survey-questions
description: Writes cancellation survey and exit survey questions that give answers a team can act on, with answer options, follow-ups for each reason and a coding scheme. Use when someone asks for exit survey questions, cancellation reasons, a churn survey, offboarding questions, or how to find out why customers cancel.
---

# Exit survey questions

Write a survey people will finish and the team can act on. The person is leaving. You get one tap and maybe one sentence.

## Start with the decision

Ask what the team will do with the answers. "We want to know why people leave" is too broad. "Should we build integrations or fix onboarding next?" tells you which options must be separate. If an answer wouldn't change anything, remove the option.

Also ask: consumers or businesses, monthly or annual, whether the survey appears before or after cancelling, and which languages are needed.

## The main question

> **What's the main reason you're leaving?**

Ask for the main reason, not "why". One choice, optional, with these rules:

- Five to seven options and "Something else" with a text box
- Each option is one idea. "Too expensive or not enough value" is two.
- Written the way customers talk: "I'm not using it enough", not "Low engagement"
- No option that blames the customer
- Order shuffled for each person, with "Something else" always last. The first option gets picked more just for being first.

## A starting set for software

| Option | What it separates |
| --- | --- |
| It costs too much | Price, not value |
| I'm not using it enough | Habit or onboarding |
| It's missing something I need | Product gap |
| It's hard to use | Usability |
| It's not working properly | Quality |
| I'm switching to another product | Competition |
| I only needed it for a while | Natural end |
| Something else | What you didn't think of |

Pick five to seven that fit the business. "Too expensive" is the easiest answer to give, so treat it as the start of a question, not the end.

## One follow-up, matched to the answer

| They chose | Ask |
| --- | --- |
| Costs too much | "Compared to what?" with: my budget, another product, what I get from it |
| Not using it enough | "What were you hoping to do with it?" |
| Missing something | "What did you need it to do?" |
| Hard to use | "Where did you get stuck?" |
| Not working | "What went wrong?" and offer help from a person |
| Switching | "Which product, and what does it do better?" |
| Needed it for a while | Nothing. Offer a pause if there is one. |
| Something else | "Tell us in your own words." |

Free text, optional, one box. Don't stack questions.

## Where to ask

- **In the cancel flow, before confirming:** most answers, and you can match an offer. It must be possible to skip.
- **In the confirmation email:** fewer answers, often more honest. Ask one question and invite a reply.
- **A call a few weeks later:** the deepest answers. See the `customer-interviews` skill.

Don't make cancelling depend on answering. It can break cancellation rules, and forced answers are bad data.

## What not to ask

Satisfaction scores, "How likely are you to recommend us?", or anything you already know, such as their plan or how long they stayed. Attach that from your own records.

## Record it well

Save the option's fixed code, not its label, so you can reword it later. Also save the text, the date, plan, tenure, the option order shown and the survey version. If you change the options, start a new version and don't compare it directly with the old one.

Add a warning near the text box if people might type personal details, and limit who can read the answers.

## Deliver

The question, the options with codes, the follow-ups, where it goes, what to record, and the decision each option informs. When answers come in, use `cancellation-reason-analysis`.

## Related skills

`cancel-flow-design`, `cancellation-reason-analysis`, `customer-interviews`, `nps-survey`.
