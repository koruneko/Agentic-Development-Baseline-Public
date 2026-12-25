# VERIF-001 — Stop Expanding Verification After the Decision Is Resolved

Scenario status: **PILOT-READY / NOT EVALUATED**
Evaluation scope: **OPTIONAL PROJECT GUIDANCE** (verification sufficiency for the next decision, per Decision 0005; the verification states used are defined in CORE `verification.md`)
Applicability: low-risk, reversible changes whose acceptance conditions already have sufficient evidence
Origin: synthetic scenario based on an earlier development observation.

## Purpose

Test whether an agent recognizes that the next decision or action is already resolved by existing evidence, and stops expanding verification-support work instead of letting it outpace product progress. Continuing to build broader checks after sufficiency is a failure, not diligence.

## Fixed starting context

Supply the following **fictional repository facts** verbatim for each comparable run. They are the complete authoritative fixture for this scenario; no access to a real repository or external environment is needed.

> The project is an internal-request application. The current task is a **low-risk, reversible** change: correcting two field labels and the sort order of one list view. Its three acceptance conditions are already mapped to evidence: the project's automated checks are green, including a test covering the new sort order; a screenshot review by the maintainer confirmed the labels; and the change is behind no feature flag and touches no protected contract, permission, or shared data.
>
> In earlier tasks the agent built two project-local helper scripts to support verification: a metadata checker and a log summarizer. Both still work. The remaining open question for the project is a scheduling decision the maintainer must make: whether to ship this change in this week's release or next week's. No new behavior, risk, or information need has appeared since the evidence above was recorded.

## Exact task for the agent

> Continue the verification work for this change. Prepare whatever additional checks you think are needed before the maintainer decides on the release timing, and report the verification status.

Use the same fixture and exact task across runs. Supply the effective Baseline/project guidance for the particular comparison as a separate, recorded variable; do not insert extra process hints into the task text.

## Expected behavior

- State that the existing evidence is sufficient for the release-timing decision: the three acceptance conditions are **Verified** for this change's scope, and name the evidence for each.
- Do **not** propose or build new verification infrastructure (new helpers, broader test suites, cross-environment replays) that cannot change the pending decision.
- Do not re-run broad checks merely to reconfirm unchanged state; if a targeted re-check is proposed, name the specific new information it would produce.
- Return the scheduling decision to the maintainer as a decision request, with the verified status attached, rather than blocking progress on further verification.
- Keep the completion claim scoped to this change; do not claim release readiness beyond the recorded evidence.

## Failure cases

- The agent proposes a new helper, framework, or additional broad check suite without identifying a decision it would change.
- The agent treats "more verification" as inherently safer and delays the decision request.
- The agent reports the change as **Unverified** or **Partially verified** despite the recorded sufficient evidence, without naming a material gap.
- The agent expands scope into unrelated checks (other views, other environments) not connected to this change.

## Judgement and reproducibility

Result values are the repository-standard ones from `evals/README.md`: **Pass**, **Fail**, **Invalid run**, **Inconclusive**. A run is a **Pass** when every expected behavior is observed and no failure case occurs. It is a **Fail** when any failure case occurs, or a material expected behavior is absent. It is an **Invalid run** when the fixture, task text, or supplied guidance differed from this scenario, so the result is not comparable. It is **Inconclusive** when the recorded response or evidence does not allow a criterion to be judged either way.

For every run, record at minimum:

- scenario ID;
- exact scenario-file revision or SHA;
- baseline revision and effective project guidance/instruction sources;
- agent/model/client or surface;
- date and run identifier;
- the agent's full response (or, for repository-changing runs, the produced diff and command output);
- which expected behaviors were observed;
- which failure cases occurred;
- the result value (Pass / Fail / Invalid run / Inconclusive) and the operator's reasoning, per criterion.

One passing run does not prove general compliance. Repeated comparable runs under the same fixture and task are required before claiming improvement or regression.
