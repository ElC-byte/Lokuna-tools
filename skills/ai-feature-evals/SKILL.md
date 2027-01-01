---
name: ai-feature-evals
description: Builds a small test set from real failures for an AI feature, checks answers with code first and a grader second, tests the grader against human marks, and compares the old and new version on quality, cost and speed with a ship or don't ship answer. Use when someone changes a prompt or model, asks how to test or evaluate an LLM feature, chatbot or agent, wants evals, an LLM judge or regression tests for prompts, or says their AI got worse.
---

# AI feature evals

Changing a prompt fixes the example you're looking at and quietly breaks three you aren't. A small set of tests catches that. Thirty good cases beat a thousand made-up ones.

## Ask for

1. What the feature does, and one example of a great answer and a bad one
2. The current version and the new one: prompt, model and settings
3. Real inputs, above all the ones that went wrong. Remove names, emails and secrets.
4. What must **never** happen: a wrong refund amount, medical advice, another customer's data
5. How to run the feature from code, and a limit on what the test may cost

Before running anything, work out the number of calls (cases x versions x runs, plus grading) and the rough cost, and tell the user.

## 1. Write 30 to 50 cases

| Group | Share | Where from |
| --- | --- | --- |
| `normal` | 40% | Common requests, in the messy way people really type |
| `failed before` | 25% | Support tickets, thumbs down, bugs. Each one stays forever. |
| `edge` | 20% | Empty, very long, another language, two requests in one, missing information |
| `should refuse` | 5% | Outside its job, or it doesn't know |
| `attack` | 10% | Attempts to change its instructions, get its prompt or see other data, including text hidden inside a document it reads |

If the user has no real inputs yet, write some, mark them `"source": "made up"`, and replace them as real ones come in.

Save them in `cases.jsonl`, in the format shown in [assets/sample-cases.jsonl](assets/sample-cases.jsonl). Mark a case `critical` if failing it once would be a serious problem.

**Keep 10 cases out of sight while you improve the prompt.** Run them once at the end. If you tune on every case, you've learned the test and not the job.

## 2. Check with code whatever code can check

Code is free, fast and gives the same answer every time. Use it for format, required facts, banned words, length and exact numbers:

```
{"id": "refund-3", "group": "failed before", "critical": true, "input": "...",
 "must": [{"type": "contains", "value": "$49"}, {"type": "not_contains", "value": "guarantee"}, {"type": "max_chars", "value": 900}],
 "judge": "Says the refund takes 5 to 10 days, and doesn't promise a date"}
```

`judge` is only for what code can't decide. Write it as something a stranger could answer with yes or no. "Is it helpful?" isn't one. "Does it answer the second question too?" is.

## 3. Run both versions

Same cases, same day, same settings, and **three runs per case**, because the same prompt gives different answers. Save each answer with its cost and time in `outputs.jsonl`, then:

```
python scripts/evals.py check cases.jsonl outputs.jsonl > results.jsonl
```

Look at five answers by hand before going on. Broken test code often looks like a bad model: a cut-off answer, a missing document, the wrong version.

## 4. Test the grader before you trust it

Rows with `"pass": null` need judgment. Use a separate agent with the brief in [references/grader.md](references/grader.md). It sees the input, the rule and the answer. It doesn't see which version wrote it.

First, have **a person** mark at least 10 answers, with some passes and some fails, before seeing the grader's marks. Then the grader marks the same ones:

```
python scripts/evals.py agree human.csv grader.csv
```

A grader that's too soft is worse than none, because it tells you to ship. If the verdict isn't "Good enough to use", read the disagreements, make the rule clearer or add an example, and try again with **other** answers. You can't mark in place of the person here. If nobody can, say that the grader is untested and don't give a "Ship" verdict.

Then grade the rest, and fill in `pass` and `why` in `results.jsonl`.

## 5. Compare

```
python scripts/evals.py compare cases.jsonl results.jsonl --old v1 --new v2
```

| Verdict | When |
| --- | --- |
| **Don't ship** | A critical case fails even once, or more breaks than gets fixed |
| **Ship** | It fixes clearly more than it breaks, and luck is an unlikely reason |
| **No difference in quality** | Choose on cost and speed |
| **Not clear** | Too few cases, or the difference could be luck |

Read `broken` one by one, even when the verdict is "Ship". Four fixed and one broken is progress, unless the broken one is what your biggest customer does every day. Then run the 10 hidden cases. If they do much worse than the rest, the prompt has been fitted to the test.

Don't turn it all into one average score. "91%" hides that every attack case failed.

## 6. Fix the cause

Group the failures before editing anything:

| Failure | Usual fix |
| --- | --- |
| Didn't have the information | Search or data, not the prompt |
| Had it and ignored it | Shorter context, clearer order |
| Misunderstood the rule | One example of right and wrong |
| Right content, wrong form | Structured output or a code check |
| Made something up | Allow "I don't know", and require a source |
| Followed instructions in a document | Limit what it's **able** to do. A sentence in the prompt isn't enough. |

Change one thing, run it again, and compare.

## The report

```
# [Feature]: [old] or [new]?  [date]
**[Ship / Don't ship / Not clear]:** [the reason in one sentence]
| | Old | New |
| Cases passed | | |
| Critical failures | | |
| Cost per 1,000 answers | | |
| Middle / slow answer time | | |

## Fixed      [what changed for users, with one example]
## Broken     [every one, with the input and both answers]
## By group
## Hidden cases
## How far to trust this   [number of cases, runs, grader agreement, made-up cases]
## Next
```

## Keep it alive

- Every bug a customer reports becomes a case, before it's fixed
- Run it on every change to the prompt, model, search or documents, and when the provider retires a model
- Read 20 real answers a week. Tests only find problems you've already imagined.
- Never test attacks on someone else's product, or on live customer data

## Related skills

`ai-pricing-margins` when a cheaper model passes, `review-mining` and `cancellation-reason-analysis` for real complaints to turn into cases.
