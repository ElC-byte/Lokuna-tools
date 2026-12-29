# Lokuna tools

Free retention tools for SaaS founders, made by [Lokuna](https://www.lokuna.com).

| What | What it's for |
| --- | --- |
| [Churn analyst](skills/churn-analyst) | An AI skill that turns a customer export into churn, GRR and NRR, with the formula behind every number |
| [Churn tracker](templates/churn-tracker.xlsx) | A spreadsheet for monthly churn, failed payments and retention experiments |

You don't need a Lokuna account for any of it.

## Install the churn analyst skill

**Claude (web and desktop).** Download this repository, zip the `skills/churn-analyst` folder, then go to Customize > Skills, click +, choose Create skill and then Upload a skill. Code execution has to be turned on in your settings. ([Claude's guide](https://support.claude.com/en/articles/12512180-using-skills-in-claude))

**Claude Code.** Copy the folder into your personal skills:

```bash
git clone https://github.com/ElC-byte/Lokuna-tools.git
mkdir -p ~/.claude/skills
cp -r Lokuna-tools/skills/churn-analyst ~/.claude/skills/
```

**Other assistants.** The skill follows the open [Agent Skills format](https://agentskills.io/specification). We've only tested it in Claude Code. Anywhere else, you can paste `SKILL.md` and `references/definitions.md` into a chat as instructions.

## Try it

Ask your assistant:

> What was churn in October 2026, by plan? Use examples/sample-saas-data.csv

You should get 8.0% customer churn and 93.7% net revenue retention.

## Your data

The skill and its script send nothing to Lokuna. The script needs only Python's standard library and reads the one file you give it. Your AI assistant does process whatever you share with it, so remove names, emails and payment details first.

## Checked on

December 29, 2026, against the Agent Skills specification and Anthropic's documentation.
