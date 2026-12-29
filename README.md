# Lokuna tools

Free retention tools for SaaS founders, made by [Lokuna](https://www.lokuna.com). Use them, change them, and share them.

| | What it does | Get it |
| --- | --- | --- |
| **[Retention copywriter](skills/retention-copywriter)** | Writes failed payment, cancellation, win-back and trial emails from your facts, and asks when one is missing | [Skill for Claude](dist/retention-copywriter.zip) |
| **[Churn analyst](skills/churn-analyst)** | Turns a customer export into churn, GRR and NRR, with the formula behind every number | [Skill for Claude](dist/churn-analyst.zip) |
| **[Churn tracker](templates/churn-tracker.xlsx)** | A spreadsheet for monthly churn, failed payments and retention experiments | [Excel file](templates/churn-tracker.xlsx) |

You don't need a Lokuna account.

## Install the skills

### Claude Code

```
/plugin marketplace add ElC-byte/Lokuna-tools
/plugin install retention@lokuna-tools
```

This installs both skills. They start by themselves when your request fits, or you can call them with `/retention:retention-copywriter` and `/retention:churn-analyst`.

### Claude on the web or desktop

1. Download [retention-copywriter.zip](https://github.com/ElC-byte/Lokuna-tools/raw/main/dist/retention-copywriter.zip) or [churn-analyst.zip](https://github.com/ElC-byte/Lokuna-tools/raw/main/dist/churn-analyst.zip).
2. In Claude, open **Customize > Skills**.
3. Select **+**, then **Create skill**, then **Upload a skill**, and choose the file.

Code execution has to be on in your settings. See [Claude's guide](https://support.claude.com/en/articles/12512180-using-skills-in-claude).

### Other assistants

The skills follow the open [Agent Skills format](https://agentskills.io/specification). We've only tested them in Claude Code. Elsewhere, you can paste a skill's `SKILL.md` and the reference file you need into a chat.

## Try them

**Retention copywriter**

> Write our first failed payment email. Product: Tidewell, scheduling software for clinics. The renewal of $49 failed this morning and we don't know why. The customer can fix it at https://billing.example.com/pay. Their account keeps working for 14 days. Sign it from Ana.

The answer shouldn't guess why the payment failed.

**Churn analyst**

> What was churn in October 2026, by plan? Use the sample-saas-data.csv file that comes with the skill.

You should get 8.0% customer churn and 93.7% net revenue retention.

## What's in here

```
skills/
  retention-copywriter/   SKILL.md, plus a reference file for each situation
  churn-analyst/          SKILL.md, definitions, a Python script and sample data
templates/
  churn-tracker.xlsx
dist/                     the same skills, zipped for upload to Claude
.claude-plugin/           lets Claude Code install the skills from this repository
```

If you change a skill, zip its folder again and replace the file in `dist`. The copywriter has [test prompts](skills/retention-copywriter/references/test-prompts.md) you can run after an edit.

## Your data

The skills send nothing to Lokuna. The churn script uses only Python's standard library and reads the one file you give it. Your AI assistant does process whatever you share with it, so remove names, emails and payment details first.

## More tools

[lokuna.com/tools](https://www.lokuna.com/tools) has tools that run in your browser, including a retention analyst and a failed payment analyzer.

## License

[MIT](LICENSE). Checked on December 29, 2026.
