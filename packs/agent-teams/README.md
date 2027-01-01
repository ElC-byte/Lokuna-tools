# Agent teams skills

Send several AI agents to test, react or research, then get one answer. 3 free skills for Claude Code, Claude and other AI agents, made by [Lokuna](https://www.lokuna.com).

## Install all 3

For Claude Code, run this in your terminal:

```
claude plugin install agent-teams --marketplace ElC-byte/Lokuna-tools
```

For Cursor, Codex and other agents:

```
npx skills add ElC-byte/Lokuna-tools --skill cancel-flow-stress-test --skill customer-panel --skill competitor-war-room
```

## [Cancel flow stress test](../../skills/cancel-flow-stress-test/SKILL.md)

Send 8 different customers through your real cancel flow, and see where it breaks.

- 8 customer profiles, then a round that tries to break it
- A check that billing really stopped
- Fixes in order, with screenshots

**Install only this one:**

```
claude plugin install cancel-flow-stress-test --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> Stress test our cancel flow. The test site is staging.example.com, Stripe is in test mode, and I have 8 test accounts. We offer a pause and a smaller plan.

[Open the skill](../../skills/cancel-flow-stress-test/SKILL.md) · [Download the zip](../../dist/cancel-flow-stress-test.zip)

## [Customer panel](../../skills/customer-panel/SKILL.md)

Test a price, email or page on 20 to 50 simulated customers before real ones see it.

- A panel in the same proportions as your customers
- A check against a past change you know the result of
- The objections, and questions for real customers

**Install only this one:**

```
claude plugin install customer-panel --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> We want to raise Pro from $59 to $69. Here's our customer file with plan, months and usage. What will people object to?

[Open the skill](../../skills/customer-panel/SKILL.md) · [Download the zip](../../dist/customer-panel.zip)

## [Competitor war room](../../skills/competitor-war-room/SKILL.md)

Put one agent on each competitor, and have another check every claim.

- Claims with a link and a date, or they're thrown out
- A one-page sales sheet for each competitor
- Next month, only what changed

**Install only this one:**

```
claude plugin install competitor-war-room --marketplace ElC-byte/Lokuna-tools
```

**Try it:**

> Run a war room on our 3 main competitors. We sell a $49 scheduling tool to clinics, and we lose most deals on price.

[Open the skill](../../skills/competitor-war-room/SKILL.md) · [Download the zip](../../dist/competitor-war-room.zip)

---

[All skills](../../README.md)
