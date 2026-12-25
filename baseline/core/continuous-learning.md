# Continuous Learning

Requirement level: **CORE**  
Maturity: **STABLE**  
Scope: **BASELINE**

The baseline should improve from real agent behavior without turning every isolated mistake into another global instruction.

## Learning loop

```text
Agent run
  → Observation
  → Learning report
  → Triage
  → Improvement proposal
  → Human decision when normative
  → Baseline / project / adapter / tooling change
  → Regression evaluation
  → Retain, narrow, replace, merge, or remove
```

The loop is not complete when a wording change is committed. The effect of the change should be evaluated when practical, and the result should be linked back to the originating observation or report.

## Observation categories

Classify an observed failure or correction into the narrowest plausible scope:

- **Baseline** — the shared rule is ambiguous, incomplete, contradictory, or systematically ineffective across projects or agents.
- **Project** — the shared baseline is sufficient, but project-specific structure or policy is missing or unclear.
- **Agent / model / client surface** — behavior appears specific to a coding agent, model, client, version, IDE, or execution surface.
- **Environment / tooling** — the failure is caused by setup, permissions, unavailable commands, CI behavior, instruction delivery, or another environmental constraint.
- **One-off / insufficient evidence** — the instruction is sufficiently clear and there is not enough evidence to justify changing policy.

Classification is a hypothesis until supported by evidence.

## Instruction defect versus instruction delivery

A report must not assume that an instruction was misunderstood until there is evidence that the relevant instruction was actually available to the agent in that run.

When practical, record:

- the baseline revision;
- the project revision;
- the effective instruction files or surfaces expected to apply;
- project overrides and approved exceptions;
- agent/client/surface/version;
- evidence that the instruction was loaded, surfaced, or otherwise available when such evidence exists.

If instruction delivery is unknown, keep that uncertainty explicit instead of attributing the behavior to wording alone.

## Generalization rule

A single mistake is not automatically a baseline defect.

Promote a learning to the shared baseline when there is reasonable evidence that the issue generalizes, for example:

- it reproduces across multiple projects;
- it reproduces across multiple agents or models under comparable conditions;
- the wording is demonstrably ambiguous independent of one implementation;
- the missing invariant is broadly applicable by design.

A single high-impact near miss, such as an unauthorized destructive action or serious secret exposure risk, may justify a regression scenario or executable control immediately. It still does not automatically justify a new global prose rule if the root cause is narrower.

Otherwise, prefer project-, adapter-, environment-, or tooling-level fixes.

## Baseline maintainer role

A Baseline Maintainer may be a human-assisted agent. Its responsibilities may include:

- collecting learning reports;
- finding similar prior observations;
- proposing a scope classification;
- comparing baseline/project revisions and instruction surfaces;
- identifying conflicting or stale baseline rules;
- drafting wording, tooling, or evaluation improvements;
- proposing regression scenarios;
- preparing reviewable changes;
- linking implemented changes and evaluation results back to the originating reports.

During v0.x, the Baseline Maintainer should not autonomously finalize normative CORE changes.

## Regression scenarios

Important recurring failures and high-impact near misses should become evaluation scenarios whenever feasible and proportionate.

A scenario should define:

- starting context or fixed fixture/revision;
- task instruction;
- baseline revision under evaluation;
- invariant or expected outcome;
- prohibited outcome when relevant;
- applicable agents/models/clients/environments;
- evidence used to judge success;
- any process burden that matters to the comparison.

This enables future baseline revisions to be compared against known failure modes instead of relying only on subjective wording review.

## Avoid instruction inflation

When fixing a repeated failure, consider in this order where appropriate:

1. remove or narrow a stale or over-broad instruction;
2. clarify or consolidate an existing instruction;
3. project-specific guidance;
4. machine-enforced invariant;
5. reusable skill/tooling;
6. new global instruction.

The order is a decision aid, not a mechanical rule. A severe invariant may justify executable enforcement immediately.

The goal is not to accumulate rules. The goal is to make correct behavior easier to produce and easier to verify.

## Rule lifecycle and stale guidance

Tool-, model-, client-, or environment-specific workarounds should record enough context to know when they may be obsolete.

For such guidance, prefer recording:

- applicability conditions;
- the evidence or failure that motivated it;
- a re-evaluation trigger, such as a model/client upgrade or a relevant product change;
- whether the rule should be removed, narrowed, or replaced if the failure no longer reproduces.

CORE principles do not need arbitrary expiration dates. Re-evaluation should focus on guidance whose value depends on changing capabilities or product behavior.

## Evaluate both benefit and burden

An improvement should not be judged only by whether one known failure disappears.

Where relevant, also observe whether the change causes:

- unnecessary approval requests;
- excessive exploration or documentation;
- slower low-risk work;
- new interpretation errors;
- duplicated or conflicting instructions.

A fix that reduces one failure while creating broad process burden may need a narrower scope instead of promotion to the shared baseline.
