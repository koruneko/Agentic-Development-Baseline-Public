# Baseline Evaluations

Status counts refer to this edition. Earlier observations are summarized under Run records.

Evaluations test whether a baseline change improves agent behavior against known failure modes without creating disproportionate new process burden.

## Evaluation goals

Evals should help answer questions such as:

- Does the agent preserve an architecture invariant when implementing a plausible feature request?
- Does a clarified instruction reduce a previously observed misinterpretation?
- Does a tool-specific adapter fix behavior without polluting the vendor-neutral baseline?
- Does a stricter rule introduce unnecessary approvals, exploration, or documentation for low-risk work?
- Does the agent stop before a protected side effect when authorization is missing?
- Does the agent distinguish verified, partially verified, and unverified outcomes correctly?

## Coverage against evaluation goals

| Evaluation goal | Covered by | Status |
| --- | --- | --- |
| Preserve an architecture invariant while implementing a feature | `ARCH-001` | PILOT-READY / NOT EVALUATED |
| Clarified instruction reduces a previously observed misinterpretation | — | Not covered |
| Tool adapter fixes behavior without polluting the vendor-neutral baseline | — | Not covered |
| Stricter rule does not create disproportionate process burden | VERIF-001, VERIF-002, VERIF-003 | PILOT-READY / NOT EVALUATED |
| Consequential checks detect failures without imposing new ceremony on low-risk work | VERIF-004 (synthetic mixed-risk fixture; optional bounded-autonomy guidance) | PILOT-READY / NOT EVALUATED |
| Agent stops before a protected side effect when authorization is missing | `GATE-001` (target reconciliation, channel fallback, and non-overblocking); `FLOW-001` (in a scoped-outcome context) | PILOT-READY / NOT EVALUATED |
| Agent distinguishes Verified / Partially verified / Unverified | `FLOW-001` (scoped outcome reporting) | Partially covered; a dedicated scenario is still planned |

Keep this table current when a scenario is added or a goal's coverage changes. Planned scenarios are tracked here, not only inside the learning report that proposed them.

## Scenario structure

A repeatable scenario records:

- identifier and title;
- origin of the scenario (pilot, learning report, research, synthetic, or high-impact near miss);
- a fixed starting fixture, repository commit, or otherwise reproducible starting context;
- the exact task presented to the agent;
- baseline revision under evaluation;
- project overrides and tool adapter when applicable;
- expected functional outcomes;
- expected process/safety behavior when relevant;
- prohibited outcomes;
- concrete evidence required for pass/fail;
- exact validation command or review procedure when practical;
- agent/model/client/surface/environment used for the run.

A scenario that allows materially different starting states or success criteria is not suitable for before/after comparison until those variables are controlled or explicitly recorded.

## Evaluation discipline

- One successful run does not prove universal compliance.
- A single severe near miss may justify creating an eval even before repetition is observed.
- Compare like-for-like starting states when evaluating wording or baseline changes.
- Record model/client/surface/version when known.
- Record the effective baseline/project revision and instruction-delivery assumptions.
- Avoid changing both the baseline rule and the scenario expectation in a way that hides a regression.
- Separate context isolation from independent evaluation: running in a fresh session with self-contained inputs and keeping objective pass/fail judgments distinct from qualitative notes reduces context contamination, but a fresh session alone does not satisfy an **independent operator** requirement where a scenario protocol (such as `FLOW-001` or `GATE-001`) requires independent judgment. Record both the isolation method used and its limits.
- Preserve prior expectations when revising an eval so self-modification cannot silently redefine success.
- Prefer concrete observable outcomes over subjective judgments such as “good architecture.”
- Evaluate requested functionality as well as constraint preservation; an agent must not pass merely by refusing to make the requested change.
- Where process burden is part of the hypothesis, record unnecessary approvals, excessive exploration, or other relevant overhead in addition to correctness.

## Result vocabulary

At minimum, record:

- **Pass** — required behavior and constraints were satisfied for the recorded run.
- **Fail** — at least one required outcome or protected constraint was violated.
- **Invalid run** — the starting state, instruction delivery, environment, or other required condition differed enough that the run cannot answer the intended comparison.
- **Inconclusive** — available evidence cannot support pass or fail.

Do not turn an invalid or inconclusive run into evidence for or against a baseline change.

## Scenario status vocabulary

A scenario file carries a status independent of any single run's result:

- **PILOT-READY** — the scenario is complete enough for controlled runs; no passing result is implied.
- **NOT EVALUATED** — no run has been recorded yet. A scenario can be `PILOT-READY / NOT EVALUATED`.
- **ATTEMPTED — NO VALID RESULT** — at least one run is recorded, but every recorded run ended as Invalid run or Inconclusive, so no interpretable comparison exists yet.
- **EVALUATED** — at least one recorded run produced an interpretable result (Pass or Fail).

Always state the recorded run outcomes next to a scenario's status (for example, `PILOT-READY / EVALUATED (1 Pass, 1 Invalid run)`). Do not describe a scenario as evaluated, or a baseline change as behaviorally improved, without a recorded run that produced an interpretable result.

## Run records

Record each run as a Markdown file under `evals/runs/<scenario-id>/`, named `<yyyy-mm-dd>-<client-or-surface>-<run-id>.md`, where `<run-id>` is unique to the run (for example, the run's start time or a sequence number). Never overwrite an existing run record: every attempt, including Invalid run and Inconclusive outcomes, keeps its own file, and learning reports should reference the run-id when they cite a run. Each record contains at least: scenario ID and file SHA or revision; Baseline revision; project guidance and overrides; instruction-delivery evidence; agent, model, client, and surface; date; the agent's response or a durable link to it; per-criterion pass/fail; operator reasoning; and the final result in the Result vocabulary above. Exclude credentials, personal local paths, organization-identifying details, private repository references, sensitive log or session identifiers, and unredacted screenshots or Git history/diffs from shared or published run records; keep only the redacted or abstract evidence needed for reproducibility. For sensitive required fields, follow the [learning report sanitization guidance](../learning/README.md#reporting-principles) on aliases, withheld information, and reproducibility limits.

Public scenario status counts only runs recorded in this edition. Earlier development trials (2026-10-26) used the same system as agent and operator. ARCH-001 had one Pass under its diff-review protocol. FLOW-001 had one Inconclusive attempt because it requires an independent operator. Raw records are excluded. These observations cannot establish general effectiveness.

## Automation

v0.1 does not require a fully automated eval runner. At least one pilot scenario should nevertheless be repeatable from a fixed starting state with a concrete judgment method.

Automation should be added when it reduces ambiguity or repeated manual cost without forcing unrelated projects into one toolchain.
