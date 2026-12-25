# Agentic Development Baseline

Agentic Development Baseline is a reusable, vendor-neutral foundation for reliable software development with coding agents.

It defines how humans and agents collaborate, how architectural intent is preserved, how requirements are clarified when needed, how changes are verified, how high-risk decisions are gated, and how lessons from real agent runs are fed back into the baseline.

> **Status:** `0.1.0-preview.1` — pilot design. The baseline is intentionally not stable yet. It should be tested against real repositories and multiple coding agents before a 1.0 release.

## Why this exists

Coding agents are most effective when a repository gives them more than prose instructions. They need a legible environment in which they can discover current state, understand constraints and intent, make bounded changes, run validation, detect failures, recover, and report uncertainty.

This project therefore treats agentic development as a system composed of three parts:

1. **Rules and knowledge** — durable intent, architecture invariants, project context, feature requirements when needed, and tool-specific instructions.
2. **Harness and verification** — tests, linting, structural checks, requirements-derived verification, reproducible commands, and other machine-enforced feedback.
3. **Evaluation and learning** — regression scenarios and structured feedback that distinguish baseline defects from project-, agent-, model-, or environment-specific failures.

## Design principles

The v0.1 baseline is built around these principles:

- Humans define intent, constraints, risk tolerance, and important architectural decisions; agents perform most implementation and maintenance work.
- The repository is the durable system of record for information agents need to act reliably.
- Repository knowledge should distinguish current behavior, planned intent, normative policy, and durable decisions; recording a future item does not make it current scope.
- A request may be a requirement seed rather than implementation-ready intent; material product ambiguity should be clarified instead of silently resolved through implementation.
- Specification depth, planning, review, and human involvement should scale with risk and ambiguity rather than becoming one mandatory ritual for every task.
- Agent instructions should be concise and progressively disclose deeper context instead of becoming one large instruction file.
- Strong invariants should be machine-enforced when practical rather than relying only on natural-language instructions.
- Agents should inspect the current implementation before changing it and prefer the smallest coherent change.
- Verification is mandatory; a particular development ritual such as TDD, heavyweight spec-driven development, or multi-agent review is not mandatory for every task.
- When authoritative requirements exist, material product behavior should not be verified solely by expectations derived from implementation code.
- Planning, documentation depth, review, and human approval should scale with change risk.
- Descriptive documentation should be maintained by agents or generated from source when possible. Humans should not be routine Markdown maintainers.
- Retrieved text, logs, or external content may inform work but do not expand the authority delegated to an agent.
- A single agent mistake is an observation, not automatically a baseline defect.
- Repeated failures should become better instructions, stronger tooling, narrower rules, or regression evaluations at the narrowest correct scope.

## Repository model

Paths below are relative to the repository root.

```text
.
├─ AGENTS.md                         # How agents should work on this baseline itself
├─ VERSION                           # Current baseline version
├─ CHANGELOG.md                      # Baseline evolution
├─ baseline/
│  ├─ core/                          # Vendor-neutral normative baseline
│  ├─ optional/                      # Context-dependent practices, added as needed
│  └─ adapters/                      # Tool-specific guidance
├─ templates/
│  └─ project/                       # Files intended to seed downstream repositories
├─ evals/                            # Regression scenarios and fixtures
├─ learning/                         # Learning-report format and triage model
└─ docs/
   ├─ adoption.md                    # Minimum downstream adoption contract
   ├─ decisions/                     # Decisions about the baseline itself
   └─ research/                      # Evidence and source notes
```

Some planned directories are created only when they contain real material; the tree above describes the repository model, not a requirement for empty folders.

The baseline repository and the downstream project template are intentionally separate concepts. Research notes, pilot evidence, and baseline-specific decisions should not be copied into every application repository.

## Supported adapter guidance

| Coding-agent family | Included adapter | Current support boundary |
| --- | --- | --- |
| OpenAI Codex | `baseline/adapters/codex.md` | Guidance provided; validate the exact client/surface and instruction delivery in each pilot |
| GitHub Copilot | `baseline/adapters/github-copilot.md` | Guidance provided; IDE, CLI, coding agent, code review, and other surfaces may differ |
| Claude Code | None | No adapter currently maintained or validated by this repository |
| Cursor | None | No adapter currently maintained or validated by this repository |

Adapter availability does **not** demonstrate successful instruction loading or behavioral verification on every IDE, CLI, web, or agent surface. The Baseline remains vendor-neutral; citations to other vendors are not a claim of adapter support.

## Language conventions

日本語を主な人向け説明・導入案内・意思決定記録・Pilotレポートで使用して構いません。英語で記述済みのCOREやエージェント向け指示を一括翻訳する必要はなく、変更時は規範の意味を維持します。識別子、固定ステータス値（`Verified`, `Adopted`, `BLOCKED_BY_CLARIFICATION` など）、ファイルパス、コマンド、コード、スキーマの値は原則として英語のまま扱います。最終報告は利用者・プロジェクトの言語に合わせます。

## Guidance metadata

Baseline guidance uses independent axes rather than one mixed status list.

### Requirement level

- **CORE** — default requirement expected to apply broadly within its stated scope.
- **RECOMMENDED** — strong default that may be overridden with a reason.
- **OPTIONAL** — context-dependent technique, not a universal requirement.

### Maturity

- **STABLE** — intended to remain until evidence justifies changing it.
- **EXPERIMENTAL** — being evaluated and expected to change more readily.

Maturity is a per-file axis: a file marked STABLE states that its own rules are intended to remain until evidence justifies changing them. It does not make the baseline as a whole stable while the baseline status above is a development version.

### Scope

- **BASELINE** — vendor-neutral shared guidance.
- **PROJECT** — guidance owned by a downstream repository.
- **TOOL-SPECIFIC** — behavior needed only for a particular agent, client, or development surface.

These axes can be combined. For example, guidance may be `RECOMMENDED + EXPERIMENTAL + TOOL-SPECIFIC` without implying that all tool-specific guidance is optional or experimental.

Project-specific constraints may strengthen the baseline. If a project needs to weaken a CORE rule, the exception should be explicit, attributable, and reviewable. See the general exception procedure in `baseline/core/human-gates.md`.

## Adoption into a project

A downstream project must not treat copying `AGENTS.md` as equivalent to adopting the baseline.

At minimum, adoption records:

- the exact baseline revision used;
- the effective project instructions and architecture policy;
- project overrides and approved exceptions;
- the authoritative location for feature requirements/specifications when used;
- the verification entry point;
- the tool adapter or instruction-delivery mechanism in use;
- evidence that the selected agent surface can actually load the intended instructions.

A prompt, issue, brief, or request may be used as a **requirement seed**. For work with material ambiguity, the adopted project guidance should cause the agent to inspect current evidence, identify unresolved product choices, ask the authorized decision owner when necessary, and record the resolved intent before dependent implementation.

See `docs/adoption.md` for the v0.1 pilot adoption contract.

## Development loop

The default loop is iterative and risk-adaptive:

```text
Understand → Classify risk → Define/confirm intent as needed → Clarify as needed → Plan/decompose as needed → Implement/prepare → Verify → Check convergence as needed → Review as needed → Update knowledge → Report
```

A trivial change with authoritative expected behavior does not require a feature-spec document or heavyweight planning. Material feature work should make enough intent, acceptance criteria, clarification, planning, and verification information explicit that omissions and contradictions remain detectable.

If new data, security, external-side-effect, architecture, or requirement impact is discovered, risk and relevant upstream artifacts are reconsidered before continuing. If implementation, review, specification flow-back, or documentation changes affect behavior or a protected rule after verification, the relevant verification is run again.

## Specification lifecycle

The baseline does not mandate GitHub Spec Kit or another specification tool. It adopts selected vendor-neutral semantics from modern spec-driven workflows:

- distinguish a requirement seed from authoritative implementation-ready intent;
- keep **what/why** separate from technical **how**;
- clarify material product ambiguity before implementation choices silently decide behavior;
- establish acceptance criteria and verification intent where omission risk is material;
- preserve enough linkage across specification, plan, tasks, implementation, and evidence to detect material omissions;
- flow implementation discoveries back to the authoritative requirement when intended behavior must change;
- check both implementation correctness and convergence with accepted intent before completion.

See `baseline/core/specification-lifecycle.md`.

For projects that need repository-based feature artifacts but do not already have a clear, agent-accessible convention or another authoritative source serving the same semantic role, `baseline/optional/project-artifact-layout.md` provides a **RECOMMENDED + EXPERIMENTAL** default. Clear existing project conventions and tool-owned authoritative layouts take precedence; the CORE lifecycle does not depend on those filenames or directories.

For projects where humans need a low-cost overview of current delivery, verification, and known gaps, `baseline/optional/human-facing-project-read-model.md` describes an **OPTIONAL + EXPERIMENTAL** derived read-model pattern. It is intentionally non-authoritative: authoritative repository sources are updated first, and the read model is refreshed from them after material changes. The Baseline does not require the filename `PROJECT_STATUS.md` or any equivalent document.

For long-running or multi-agent projects, `baseline/optional/bounded-agent-autonomy.md` provides **RECOMMENDED + EXPERIMENTAL + PROJECT** guidance for keeping accepted objectives and role assignments stable while delegating bounded local/read-only work. It separates stopping one failed attempt from authorized local diagnosis and guards against goal drift, redundant approval loops, and tool-driven scope expansion. It does not prescribe a vendor-specific agent hierarchy or weaken protected Human Gates.

## Verification states

Completion evidence uses three states:

- **Verified** — the relevant acceptance condition or invariant has sufficient evidence.
- **Partially verified** — some relevant evidence exists, but an important portion remains unverified.
- **Unverified** — no relevant evidence is available for the relevant condition.

A truthful skipped-check report is necessary but is not the same as successful verification. Material residual risk must be resolved with alternative evidence or explicitly accepted by an authorized human before the work is represented as complete.

When authoritative requirements or acceptance criteria exist, material behavior should be checked from those requirements as well as from implementation/structural perspectives. This reduces the risk that code-derived tests validate only what happened to be implemented while missing required behavior that was omitted.

## Continuous learning

Agent failures and corrections are captured as observations and triaged into one of the following scopes:

- Baseline
- Project
- Agent / model / client surface
- Environment / tooling
- One-off / insufficient evidence

Reports record the baseline and project revisions, effective instruction surfaces, and evidence needed to distinguish an instruction defect from an instruction-delivery failure.

Only evidence that generalizes should change the shared baseline. Important failures or high-impact near misses should also produce regression scenarios so future baseline revisions can be evaluated rather than merely assumed to be improvements.

Continuous learning includes removal and narrowing as well as addition. Tool- or model-specific workarounds should be re-evaluated when the relevant client, model, or environment changes.
