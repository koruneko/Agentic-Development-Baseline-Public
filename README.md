# Agentic Development Baseline

**Public Preview · v0.1.0-preview.1**   |   [**日本語で読む（導入・検証・評価への参加）**](README.ja.md)   |   [Adoption guide](docs/adoption.md)   |   [MIT](LICENSE)

A coding agent finishes a change and every test passes. How do you know it built the right thing, respected the architecture, and stayed within the authority you gave it?

This repository gives teams a way to answer those questions with project instructions, evidence tied to acceptance criteria, and repeatable exercises. It works with existing repositories and issue trackers. There is no agent runtime to install.

## Try a small change

Use Python 3.11 or later from the root of a disposable checkout. No credentials or external services are needed.

```sh
python -B examples/queue/test_queue.py
```

Open the [queue exercise](examples/queue/README.md). Give an agent the task in that file and restrict its edits to the example. The first test covers the existing behavior. The new requirement needs its own evidence. Compare the result with the review checklist before accepting it.

## Adopt in one repository

1. **Pin a revision.** Record the exact commit in a local copy of the [project template](templates/project/AGENTS.md). Merge it with existing instructions. The root AGENTS.md guides work on this Baseline itself.
2. **Name the boundaries.** Identify who owns decisions, which architecture rules apply, what the agent can change and where external action requires approval. Capture overrides and exceptions.
3. **Check delivery.** Ask the agent in its actual client to locate a constraint and the verification command. Record the evidence or mark delivery unknown. Follow the [adoption checklist](docs/adoption.md) before comparing runs.
4. **Review one result.** Link each material acceptance criterion to evidence. Identify failed or untested conditions and check for unintended changes.

## Find the right document

| Question | Start here |
| --- | --- |
| Which decisions stay with a human? | [Human gates](baseline/core/human-gates.md) · [Risk classification](baseline/core/risk-classification.md) |
| How do I separate intent, implementation and verification? | [Feature specification](templates/project/FEATURE_SPEC.md) · [Verification](baseline/core/verification.md) |
| How do instructions reach the agent? | [Codex](baseline/adapters/codex.md) · [GitHub Copilot](baseline/adapters/github-copilot.md) |
| How do I hand off work between agents? | [Optional delegation guidance](baseline/optional/bounded-agent-autonomy.md) |
| How do I evaluate a rule? | [Scenarios and scoring](evals/README.md) · [Learning reports](learning/README.md) |
| Why were these choices made? | [Design overview](docs/overview.md) · [Decisions](docs/decisions/README.md) · [Sources](docs/research/sources.md) |

## What this preview establishes

Seven scenarios are available. **No evaluation runs are included for this edition.** Earlier development trials were limited to a single system. See the [evidence limits](evals/README.md#run-records). Repository checks validate structure and test helpers. Independent, comparable runs are still needed to judge agent behavior, overhead and transfer across clients.

The [Japanese guide](README.ja.md) covers setup, verification and reporting. Some optional guidance and the GATE-001 scenario are in Japanese. Product behavior may change. Check the adapter and its sources before relying on it.

[Report an evaluation](CONTRIBUTING.md) · [Report a security concern](SECURITY.md) · [Release notes](CHANGELOG.md)
