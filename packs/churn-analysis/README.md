# Churn analysis skills

Work out who leaves, when, and what to look at next. 6 free skills for Claude Code, Claude and other AI agents, made by [Lokuna](https://www.lokuna.com).

## Install all 6

For Claude Code, run this in your terminal:

```
claude plugin install churn-analysis --marketplace ElC-byte/Lokuna-tools
```

For Cursor, Codex and other agents:

```
npx skills add ElC-byte/Lokuna-tools --skill churn-analyst --skill cancellation-reason-analysis --skill cohort-retention-analysis --skill mrr-movement --skill customer-health-score --skill activation-metric
```

## [Churn analyst](../../skills/churn-analyst/SKILL.md)

Turn a customer export into churn, GRR and NRR, with the formula behind each number.

- A script that does the math
- Churn by plan, tenure or segment
- 5 checks before you trust the number

**Install only this one:**

```
claude plugin install churn-analyst --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> Use sample-saas-data.csv. What was churn in October 2026, by plan?

[Open the skill](../../skills/churn-analyst/SKILL.md) · [Download the zip](../../dist/churn-analyst.zip)

## [Cancellation reason analysis](../../skills/cancellation-reason-analysis/SKILL.md)

Group cancellation answers by the real problem, with quotes you can check.

- Themes with exact quotes and counts
- A second reader, and a script that compares both
- Rare but serious issues, listed separately

**Install only this one:**

```
claude plugin install cancellation-reason-analysis --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> Here are 80 answers from our cancel survey. What are people really telling us?

[Open the skill](../../skills/cancellation-reason-analysis/SKILL.md) · [Download the zip](../../dist/cancellation-reason-analysis.zip)

## [Cohort retention analysis](../../skills/cohort-retention-analysis/SKILL.md)

See whether newer customers stay longer than older ones.

- A cohort table from your customer list
- Checks that a change is real and not luck
- Where people drop off

**Install only this one:**

```
claude plugin install cohort-retention-analysis --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> Are customers who joined this summer staying longer than last year's?

[Open the skill](../../skills/cohort-retention-analysis/SKILL.md) · [Download the zip](../../dist/cohort-retention-analysis.zip)

## [MRR movement](../../skills/mrr-movement/SKILL.md)

Explain why MRR went up or down, in numbers that add up.

- New, expansion, contraction and churned revenue
- GRR and NRR for each month
- The hard questions an investor would ask

**Install only this one:**

```
claude plugin install mrr-movement --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> MRR barely moved last month. What happened?

[Open the skill](../../skills/mrr-movement/SKILL.md) · [Download the zip](../../dist/mrr-movement.zip)

## [Customer health score](../../skills/customer-health-score/SKILL.md)

Find customers likely to leave, using signals tested on your own history.

- A script that tests each signal
- A simple score you can explain
- A quiet 4-week trial before you rely on it

**Install only this one:**

```
claude plugin install customer-health-score --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> We have 200 customers and lost 40 last year. Which warning signs should we watch?

[Open the skill](../../skills/customer-health-score/SKILL.md) · [Download the zip](../../dist/customer-health-score.zip)

## [Activation metric](../../skills/activation-metric/SKILL.md)

Find the early action that marks customers who stay.

- A script that compares every early action
- A definition your team can use
- The first experiment to run

**Install only this one:**

```
claude plugin install activation-metric --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> 80 of 100 customers who connected their data stayed. Only 40 of the 200 who didn't are still here. Is that our activation metric?

[Open the skill](../../skills/activation-metric/SKILL.md) · [Download the zip](../../dist/activation-metric.zip)

---

[All skills](../../README.md)
