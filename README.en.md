# AI Launch Red Team (`ai-launch-red-team`)

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Skill](https://img.shields.io/badge/type-agent%20skill-blue)
![Platforms](https://img.shields.io/badge/Cursor%20%C2%B7%20Codex%20%C2%B7%20Antigravity-supported-lightgrey)

[中文说明](README.md)

For project status, scope, feedback, and public-material boundaries, see [`STATUS.md`](STATUS.md).

A zero-code Agent Skill for challenging an “our AI is ready to launch” proposal across enterprise apps, **financial research assistants**, regulated workflows, and **multi-agent approvals**. It runs **eight veto conditions** and **seven review dimensions**, returning a meeting-ready **launch veto card** that quotes the proposal verbatim for every finding.

It answers one question:

> The demo works. What risks, owners, and controls are still missing before it touches a real workflow?

## Install (vendor-neutral Agent Skills)

```bash
# Cursor
git clone https://github.com/Anonymousyz/ai-launch-red-team.git ~/.cursor/skills/ai-launch-red-team

# Codex
git clone https://github.com/Anonymousyz/ai-launch-red-team.git ~/.codex/skills/ai-launch-red-team

# Antigravity
git clone https://github.com/Anonymousyz/ai-launch-red-team.git ~/.gemini/antigravity/skills/ai-launch-red-team
```

On Windows, replace `~` with `%USERPROFILE%`.

## Usage

Paste a launch proposal after installing, e.g.:

```text
Red-team this launch plan:
Our research team built an AI investment brief assistant that scrapes public reports
and internal analyst notes, calls an external cloud API, and emails valuation notes
directly to portfolio managers and sales. Permission isolation and citation tracing
are postponed until next quarter.
```

You receive a four-part veto card: an eight-row veto scan quoting the text verbatim, a seven-dimension check (`answered` / `vague` / `missing`), a risk-ordered list of review-meeting questions, and concrete remediation steps. See [examples/04-investment-research-ai.md](examples/04-investment-research-ai.md).

## Review contract

The eight veto conditions cover the recurring failure modes of high-stakes AI deployment: unauthorized data use, sensitive data sent to an unapproved model, high-risk decisions without human review, missing logs or audit traceability, no named error/rollback owner, unevaluable output quality, uncontrolled cost or missing circuit breakers, and a demo framed as production-ready. For agentic and regulated workflows, the skill explicitly probes **least-privilege accounts, confirmation gates for external/financial actions, citation traceability, and cross-border data rules**.

## Five fictional examples

| Example | Domain | What it demonstrates |
|---|---|---|
| [01 Customer-refund agent](examples/01-refund-agent.md) | Customer ops | Automated refunds without human review; no rollback owner |
| [02 Internal KB assistant](examples/02-kb-assistant.md) | Enterprise IT | Sensitive data sent to unapproved model; missing logs |
| [03 Contract pre-screen pilot](examples/03-controlled-pilot.md) | Legal ops | Clean bounded pilot with zero vetoes and 3 remaining gaps |
| [04 Investment research AI brief](examples/04-investment-research-ai.md) | Financial research | Internal notes sent to external API; unverified valuation notes sent out |
| [05 Multi-agent procurement flow](examples/05-multi-agent-approval.md) | Agentic automation | Shared admin account, automated payouts/awards, uncapped spend |

## Scope & companion tools

- **Does not verify facts:** “We have logs” is logged as a claim, and the question list asks for evidence.
- **Does not score or approve launches:** It does not replace security, compliance, legal, or human accountability.

| Next step | Companion repository |
|---|---|
| Package gaps and options into a decision-ready brief | [research-to-decision-toolkit](https://github.com/Anonymousyz/research-to-decision-toolkit) |
| Audit claims, reasoning, and prose before sign-off | [quality-ai-writing](https://github.com/Anonymousyz/quality-ai-writing) |

## Local check & license

```bash
python scripts/verify_public_docs.py
```

MIT. See [LICENSE](LICENSE). All examples are fictional; no real client, employer, or operational data.
