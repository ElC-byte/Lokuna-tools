# Lokuna tools: AI agent skills for SaaS founders

39 free skills that teach Claude Code, Claude and other AI agents to recover failed payments, handle cancellations, analyze churn, write to customers and test decisions with teams of agents. Made by [Lokuna](https://www.lokuna.com). MIT license.

**Looking for something specific?** [Failed payment emails](skills/failed-payment-emails/SKILL.md) · [Dunning on Stripe](skills/stripe-dunning-setup/SKILL.md) · [Decline codes](skills/stripe-decline-codes/SKILL.md) · [Cancel flow](skills/cancel-flow-design/SKILL.md) · [Churn analysis](skills/churn-analyst/SKILL.md) · [Win-back emails](skills/win-back-emails/SKILL.md) · [Price increase emails](skills/price-increase-emails/SKILL.md) · [Chargeback response](skills/chargeback-response/SKILL.md) · [NPS survey](skills/nps-survey/SKILL.md) · [Cancel flow stress test](skills/cancel-flow-stress-test/SKILL.md) · [Customer panel](skills/customer-panel/SKILL.md) · [Competitor analysis](skills/competitor-war-room/SKILL.md) · [AI pricing](skills/ai-pricing-margins/SKILL.md) · [AI evals](skills/ai-feature-evals/SKILL.md)

## What a skill is

A skill is a folder of instructions your AI agent reads when a task calls for it. You ask in plain words, such as "write our first failed payment email", and the agent follows the skill: what to ask you, what to check, and what a good answer looks like. Some also include a script, so the numbers are calculated and not guessed.

## Install

One line adds one skill. These use `failed-payment-emails`: put in the name of the skill you want.

**Claude Code** (in your terminal)

```
claude plugin install failed-payment-emails --marketplace ElC-byte/Lokuna-tools
```

**Cursor, Codex and other agents**, with the [skills CLI](https://github.com/vercel-labs/skills)

```
npx skills add ElC-byte/Lokuna-tools --skill failed-payment-emails
```

**A whole pack, or everything**

```
claude plugin install failed-payments --marketplace ElC-byte/Lokuna-tools
claude plugin install retention --marketplace ElC-byte/Lokuna-tools
```

`retention` has all 39 skills. Choose single skills, packs or everything, but don't mix them, or you'll have the same skill twice.

The one-line install needs Claude Code 2.1.292 or later. Run `claude update` if yours is older. Inside a Claude Code session, type `/plugin install` instead of `claude plugin install`.

### Claude app, without a download

1. Open **Customize > Plugins**, select **+** next to your personal plugins, then **Add marketplace**.
2. Enter `ElC-byte/Lokuna-tools`.
3. Install the skill or pack you want from the list.

You can also download a skill's zip from the tables below and upload it under **Customize > Skills**. See [Claude's guide](https://support.claude.com/en/articles/12512180-using-skills-in-claude).

### By hand

The skills follow the open [Agent Skills format](https://agentskills.io/specification). Copy a folder from `skills/` to where your agent keeps its skills, or paste a `SKILL.md` into any chat.

## The skills

<!-- skills:start -->
### Failed payments

Recover renewals that didn't go through, and stop the next ones from failing. [See what's in it](packs/failed-payments/README.md), or install all 6:

```
claude plugin install failed-payments --marketplace ElC-byte/Lokuna-tools
```

| Skill | What it does | Download |
| --- | --- | --- |
| [**failed-payment-emails**](skills/failed-payment-emails/SKILL.md) | Write the emails that get a failed renewal paid, from the first notice to the last. | [zip](dist/failed-payment-emails.zip) |
| [**stripe-dunning-setup**](skills/stripe-dunning-setup/SKILL.md) | Check your Stripe retries, emails and final status, and get a list of what to change. | [zip](dist/stripe-dunning-setup.zip) |
| [**stripe-decline-codes**](skills/stripe-decline-codes/SKILL.md) | Turn a decline code into what it means, whether to retry, and what to tell the customer. | [zip](dist/stripe-decline-codes.zip) |
| [**card-expiry-emails**](skills/card-expiry-emails/SKILL.md) | Get a card updated before the renewal, so there's nothing to recover. | [zip](dist/card-expiry-emails.zip) |
| [**overdue-invoice-emails**](skills/overdue-invoice-emails/SKILL.md) | Follow up on an unpaid invoice, from a friendly reminder to a final notice. | [zip](dist/overdue-invoice-emails.zip) |
| [**failed-payment-analysis**](skills/failed-payment-analysis/SKILL.md) | See what you recovered, what's still open, and which customers to contact first. | [zip](dist/failed-payment-analysis.zip) |

### Cancellations

Let people leave easily, learn why, and keep the ones you can really help. [See what's in it](packs/cancellations/README.md), or install all 6:

```
claude plugin install cancellations --marketplace ElC-byte/Lokuna-tools
```

| Skill | What it does | Download |
| --- | --- | --- |
| [**cancel-flow-design**](skills/cancel-flow-design/SKILL.md) | Design or review your cancel flow, with the text for every screen. | [zip](dist/cancel-flow-design.zip) |
| [**exit-survey-questions**](skills/exit-survey-questions/SKILL.md) | Ask one question people will answer when they cancel, and get answers you can use. | [zip](dist/exit-survey-questions.zip) |
| [**save-offers**](skills/save-offers/SKILL.md) | Choose the right offer for someone who's leaving, and check that it's worth it. | [zip](dist/save-offers.zip) |
| [**cancellation-emails**](skills/cancellation-emails/SKILL.md) | Confirm a cancellation, answer a request, and ask why without begging. | [zip](dist/cancellation-emails.zip) |
| [**win-back-emails**](skills/win-back-emails/SKILL.md) | Write to former customers when you have a true reason to. | [zip](dist/win-back-emails.zip) |
| [**click-to-cancel-audit**](skills/click-to-cancel-audit/SKILL.md) | Check your sign-up and cancel steps against current subscription rules. | [zip](dist/click-to-cancel-audit.zip) |

### Churn analysis

Work out who leaves, when, and what to look at next. [See what's in it](packs/churn-analysis/README.md), or install all 6:

```
claude plugin install churn-analysis --marketplace ElC-byte/Lokuna-tools
```

| Skill | What it does | Download |
| --- | --- | --- |
| [**churn-analyst**](skills/churn-analyst/SKILL.md) | Turn a customer export into churn, GRR and NRR, with the formula behind each number. | [zip](dist/churn-analyst.zip) |
| [**cancellation-reason-analysis**](skills/cancellation-reason-analysis/SKILL.md) | Group cancellation answers by the real problem, with quotes you can check. | [zip](dist/cancellation-reason-analysis.zip) |
| [**cohort-retention-analysis**](skills/cohort-retention-analysis/SKILL.md) | See whether newer customers stay longer than older ones. | [zip](dist/cohort-retention-analysis.zip) |
| [**mrr-movement**](skills/mrr-movement/SKILL.md) | Explain why MRR went up or down, in numbers that add up. | [zip](dist/mrr-movement.zip) |
| [**customer-health-score**](skills/customer-health-score/SKILL.md) | Find customers likely to leave, using signals tested on your own history. | [zip](dist/customer-health-score.zip) |
| [**activation-metric**](skills/activation-metric/SKILL.md) | Find the early action that marks customers who stay. | [zip](dist/activation-metric.zip) |

### Customer emails

Write to customers from their first day to their renewal. [See what's in it](packs/customer-emails/README.md), or install all 5:

```
claude plugin install customer-emails --marketplace ElC-byte/Lokuna-tools
```

| Skill | What it does | Download |
| --- | --- | --- |
| [**onboarding-emails**](skills/onboarding-emails/SKILL.md) | Lead a new user to their first real result, one step at a time. | [zip](dist/onboarding-emails.zip) |
| [**trial-conversion-emails**](skills/trial-conversion-emails/SKILL.md) | Help people on a trial decide, based on what they did. | [zip](dist/trial-conversion-emails.zip) |
| [**inactive-user-emails**](skills/inactive-user-emails/SKILL.md) | Reach a paying customer whose use has dropped, with something useful. | [zip](dist/inactive-user-emails.zip) |
| [**renewal-reminder-emails**](skills/renewal-reminder-emails/SKILL.md) | Tell customers about a renewal before it's a surprise. | [zip](dist/renewal-reminder-emails.zip) |
| [**retention-copywriter**](skills/retention-copywriter/SKILL.md) | Write or improve any message to a customer who might leave. | [zip](dist/retention-copywriter.zip) |

### Pricing and billing

Change prices, answer disputes and handle refunds without losing trust. [See what's in it](packs/pricing-and-billing/README.md), or install all 5:

```
claude plugin install pricing-and-billing --marketplace ElC-byte/Lokuna-tools
```

| Skill | What it does | Download |
| --- | --- | --- |
| [**price-increase-emails**](skills/price-increase-emails/SKILL.md) | Announce a new price so clearly that nobody has to ask what it means. | [zip](dist/price-increase-emails.zip) |
| [**pricing-page-review**](skills/pricing-page-review/SKILL.md) | Find what stops people from choosing a plan, and get the new text. | [zip](dist/pricing-page-review.zip) |
| [**annual-plan-emails**](skills/annual-plan-emails/SKILL.md) | Invite the right monthly customers to pay yearly, with clear math. | [zip](dist/annual-plan-emails.zip) |
| [**chargeback-response**](skills/chargeback-response/SKILL.md) | Decide whether to fight a dispute, and write the letter. | [zip](dist/chargeback-response.zip) |
| [**refund-replies**](skills/refund-replies/SKILL.md) | Say yes or no to a refund, clearly and fairly. | [zip](dist/refund-replies.zip) |

### Customer feedback

Learn what customers think, in their own words. [See what's in it](packs/customer-feedback/README.md), or install all 4:

```
claude plugin install customer-feedback --marketplace ElC-byte/Lokuna-tools
```

| Skill | What it does | Download |
| --- | --- | --- |
| [**customer-interviews**](skills/customer-interviews/SKILL.md) | Plan calls that tell you what really happened. | [zip](dist/customer-interviews.zip) |
| [**nps-survey**](skills/nps-survey/SKILL.md) | Run an NPS survey, and know when a change is real. | [zip](dist/nps-survey.zip) |
| [**review-mining**](skills/review-mining/SKILL.md) | Learn from public reviews of your product or a competitor's. | [zip](dist/review-mining.zip) |
| [**testimonial-request**](skills/testimonial-request/SKILL.md) | Ask happy customers for a quote, review or case study. | [zip](dist/testimonial-request.zip) |

### Agent teams

Send several AI agents to test, react or research, then get one answer. [See what's in it](packs/agent-teams/README.md), or install all 3:

```
claude plugin install agent-teams --marketplace ElC-byte/Lokuna-tools
```

| Skill | What it does | Download |
| --- | --- | --- |
| [**cancel-flow-stress-test**](skills/cancel-flow-stress-test/SKILL.md) | Send 8 different customers through your real cancel flow, and see where it breaks. | [zip](dist/cancel-flow-stress-test.zip) |
| [**customer-panel**](skills/customer-panel/SKILL.md) | Test a price, email or page on 20 to 50 simulated customers before real ones see it. | [zip](dist/customer-panel.zip) |
| [**competitor-war-room**](skills/competitor-war-room/SKILL.md) | Put one agent on each competitor, and have another check every claim. | [zip](dist/competitor-war-room.zip) |

### Founders and AI

Test your plan, find your first customers, and price and check an AI product. [See what's in it](packs/founders-and-ai/README.md), or install all 4:

```
claude plugin install founders-and-ai --marketplace ElC-byte/Lokuna-tools
```

| Skill | What it does | Download |
| --- | --- | --- |
| [**grill-my-startup**](skills/grill-my-startup/SKILL.md) | Answer hard questions one at a time, and find the guess that could sink the plan. | [zip](dist/grill-my-startup.zip) |
| [**first-100-customers**](skills/first-100-customers/SKILL.md) | Find people who have the problem now, and get from customer 1 to 100. | [zip](dist/first-100-customers.zip) |
| [**ai-pricing-margins**](skills/ai-pricing-margins/SKILL.md) | See which customers cost you more in AI than they pay, and test better prices. | [zip](dist/ai-pricing-margins.zip) |
| [**ai-feature-evals**](skills/ai-feature-evals/SKILL.md) | Know if a new prompt or model made your AI feature better or worse. | [zip](dist/ai-feature-evals.zip) |
<!-- skills:end -->

## Set it up once

Copy [product-context.md](templates/product-context.md) into your project and fill in your product, prices and policies. The skills look for it, so they ask you fewer questions.

There's also a [churn tracker](templates/churn-tracker.xlsx), a spreadsheet for monthly churn, failed payments and experiments.

## How they're made

- **Facts first.** A skill asks for what it needs or leaves a placeholder. It doesn't make up a reason, a policy or a quote.
- **No invented benchmarks.** You won't find "the average SaaS recovers X%" without a source.
- **Fair to customers.** No false deadlines, guilt or hidden cancel buttons.
- **Tested before it's trusted.** Skills try the work on different customers, or have a second reader challenge it, before you use it.
- **Checked math.** 29 of the skills include a small Python script with [tests](tests/test_scripts.py). They need no packages.
- **Dated rules.** Stripe details and legal notes were checked in December 2026 and link to their sources. The legal notes aren't legal advice.

Every skill has test prompts in its `evals` folder, with what a good answer should do.

## Your data

The skills send nothing to Lokuna. The scripts only read the files you give them. Your AI assistant does process what you share with it, so remove names, emails and payment details first.

## Change or add a skill

1. Edit `skills/<name>/SKILL.md`, or add a folder and list it in `packs.json`.
2. The email tester is the same file in every email skill. Change `shared/test_emails.py`, then copy it to them.
3. Run `python scripts/build.py`. It checks the skills and rebuilds the tables, pack pages, zips and plugin list.
4. Run `python -m unittest discover tests`.

Found a mistake? [Open an issue](https://github.com/ElC-byte/Lokuna-tools/issues).

## License

[MIT](LICENSE)
