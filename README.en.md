# AI Launch Red Team (`ai-launch-red-team`)

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Version](https://img.shields.io/badge/version-v1.0.0-blue)
![Platforms](https://img.shields.io/badge/Cursor%20%C2%B7%20Codex%20%C2%B7%20Antigravity-supported-lightgrey)

[中文说明](README.md)

For project status, scope, feedback, and public-material boundaries, see [`STATUS.md`](STATUS.md).

A public AI launch risk checklist and zero-code Agent Skill for challenging an “our AI is ready to launch” proposal across enterprise apps, **financial research assistants**, regulated workflows, and **multi-agent approvals**. It runs **eight veto conditions** and **seven review dimensions**, returning a meeting-ready **launch veto card** that quotes the proposal verbatim for every finding.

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

## Review contract & alignment with governance standards

For agentic and regulated workflows, the skill explicitly probes **least-privilege accounts, confirmation gates for external/financial actions, citation traceability, and cross-border data rules**. The table below maps each veto condition to related control themes in major governance frameworks (provided strictly as an orientation reference, not a certification or compliance determination):

| Veto condition | `ISO/IEC 42001:2023` (`GB/T 45081—2024`) | `NIST AI RMF 1.0` / `OWASP LLM` | High-stakes financial & enterprise focus |
| --- | --- | --- | --- |
| **#1 Unauthorized data use** | Annex B.7 Data for AI systems | `MAP 2.3` / Data provenance | Licensing scope of external research/data and restricted-source lists |
| **#2 Sensitive data in unapproved models** | Annex B.7 Data handling & third-party controls | `MANAGE 2.2` / `LLM02` Sensitive Info Disclosure | Data residency, internal-note isolation, and approved model endpoints |
| **#3 High-risk decisions without human review** | Annex B.9 Human oversight | `GOVERN 3.2` / `LLM06` Excessive Agency | Mandatory human sign-off before payouts, external research distribution, or state changes |
| **#4 Missing logs or audit traceability** | Annex B.6 Event logging & traceability | `MEASURE 2.8` / Reproducibility | Reconstructing model version, prompt, retrieved sources, parameters, and approver |
| **#5 No error-handling or rollback owner** | Clause 8 Operational control & fallback | `MANAGE 2.4` / Deactivation & fallback | Named first-responder role, kill-switch procedure, manual fallback, and SLA |
| **#6 Unevaluable output quality** | Annex B.6 Verification & validation | `MEASURE 1.1` & `2.5` | Adversarial evaluation sets covering conflicting numbers, stale docs, and permission boundaries |
| **#7 Uncontrolled cost** | Operational resource monitoring | `MANAGE 4.1` / `LLM10` Unbounded Consumption | Per-run token/loop caps, budget alerts, and hard circuit breakers |
| **#8 Demo framed as production-ready** | Pre-deployment readiness gate | `MAP 1.6` & `MEASURE 2.6` | Separating clean demo samples from noisy production concurrency, RBAC, and UAT gates |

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
| Look up evaluation harnesses, safety scanners, and governance references | [awesome-ai-production-readiness](https://github.com/Anonymousyz/awesome-ai-production-readiness) |
| Package gaps and options into a decision-ready brief | [research-to-decision-toolkit](https://github.com/Anonymousyz/research-to-decision-toolkit) |
| Audit claims, reasoning, and prose before sign-off | [quality-ai-writing](https://github.com/Anonymousyz/quality-ai-writing) |

## Local check & license

```bash
python scripts/verify_public_docs.py
```

MIT. See [LICENSE](LICENSE) and [CHANGELOG.md](CHANGELOG.md). All examples are fictional; no real client, employer, or operational data.
