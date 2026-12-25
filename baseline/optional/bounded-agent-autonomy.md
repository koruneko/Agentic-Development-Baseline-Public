# Bounded Agent Autonomy and Goal-Drift Control

Requirement level: **RECOMMENDED**
Maturity: **EXPERIMENTAL**
Scope: **PROJECT**

This is a project-adopted coordination pattern for long-running or multi-agent work where repeated investigations, tool changes, or session handoffs can lose the approved objective. It does **not** create a new CORE human gate, prescribe a particular agent hierarchy, or require a coordinator for simple tasks. Existing CORE Human Gates and project overrides take precedence.

## Preserve intent while delegating methods

Humans or other authorized decision owners establish the outcome, material constraints, protected decisions, and acceptable risk. Within those bounds, agents should be able to choose ordinary implementation techniques, perform local diagnosis and testing, and conduct proportionate read-only investigation without repeatedly requesting the same approval.

At the start of a new session, after a responsibility handoff, or before a materially different approach, re-establish from the project's **authoritative** sources:

- the approved objective, immediate acceptance/decision point, and explicit non-goals;
- effective architecture, security, data, verification, and protected-action rules;
- accepted decisions and the current status of tasks, blockers, and evidence;
- which role or agent owns coordination, implementation, review, GUI interaction, and unsupported-tool work **if those distinctions matter for this project**;
- the permitted external targets, operations, environments, and any data/cost limits.

Follow a project-designated source of truth; chat summaries, old plans, issue comments, and tool outputs are useful leads, not authority to silently replace an accepted decision. If an authoritative source conflicts with an explicitly approved recent decision, reconcile the source and approval scope before relying on either to expand work.

## Define a bounded delegation rather than an approval for every step

For work that needs it, record or link a compact operating boundary in existing project instructions, an accepted task/plan, or the authorized execution record. It should be sufficient to answer:

1. **Why** is the investigation or implementation needed, and which next decision or acceptance condition does it support?
2. **What** is in scope (systems, repositories, entities, fields, environments, data classes, and intended evidence) and explicitly out of scope?
3. **Who** owns the necessary decisions and actions, including protected writes and any tool-specific handoff?
4. **Which** local changes, read-only operations, and reviewed new attempts are delegated, subject to access, privacy, rate limits, and cost?
5. **When** must the agent stop, escalate, or obtain fresh approval?

Do not create a second authoritative plan or a mandatory new document if those answers are already discoverable. A project may keep tool-specific role assignments in its local orchestration instructions; this baseline does not assume Codex, Copilot, or any other fixed command hierarchy.

When delegating or handing off work across agents or sessions, preserve safety constraints, permitted scope, stop conditions, and acceptance criteria without silent omission or alteration, and confirm that the receiving agent can access and understand them. Do not mandate one fixed transfer format: full-text handoff, authoritative-source references with confirmed reads, structured delegation, or a summary paired with verbatim mandatory constraints are all valid when they preserve fidelity with proportionate effort.

Read-only operations are not automatically risk-free: broad enumeration, regulated or private data, paid endpoints, rate limits, or unexpected privileges may make them protected by project policy. A permission to inspect one target is not permission to query every adjacent target. A read-only allowance never authorizes a write, publish, delete, deployment, access-control change, or relaxation of an interface safety boundary.

## Separate stopping an attempt from ending all technical work

- **Unexpected live execution error:** stop the affected attempt at the project's agreed boundary; preserve the error, actual partial effects/results, and which operations did not run. Never infer a failed write was rolled back or an unqueried count was zero.
- **Local diagnosis:** agents may inspect code, reproduce with isolated fixtures, make bounded local repairs, and rerun relevant offline checks when already delegated. A stop-on-first-error rule for an approved live attempt need not prohibit separate local analysis.
- **New read-only attempt:** where the approved operating boundary explicitly delegates it, the responsible agent may review the fix, confirm target/scope and evidence, and start a *new* attempt. Do not silently reuse a consumed single-use approval, an execution reservation, or a frozen source authorization; if project rules restrict each attempt, obey that restriction.
- **Escalation:** always stop the affected attempt when a tool safety/policy check blocks it, or a mandatory stop condition is met; do not bypass the stop. For material state mismatches, new permissions/costs, broader investigations, repeated unexplained failures, unresolved product choices, responsibility changes, or protected side effects, seek the authorized decision owner **only when the next decision/action is outside the still-valid explicit delegation, the authority is unclear, or an applicable Human Gate requires approval**. Where a specific decision and recovery action remain delegated and no gate applies, the responsible agent may resolve and document them without redundant approval; stopping an unsafe attempt is not permission to resume it unchanged.

Prefer reducing uncertainty by inspecting the specific failing contract over repeatedly running a full inventory. Do not disable safety checks, switch to an unapproved write path, or invent a successful state to recover progress.

## Check for goal drift before branching work

Before substantial additional investigation, a new helper/framework, a different agent/tool route, or a task expansion, ask:

- Does this directly reduce uncertainty for the **next approved decision or acceptance condition**?
- Is there a simpler, narrower way to get adequate evidence?
- Am I treating an implementation preference, inherited historical check, or platform-internal metadata value as a product requirement?
- Would this change the scope, role ownership, risk, protected action, or authoritative acceptance condition?

If the work is necessary and its decisions and actions remain within explicit, still-valid delegation, proceed and record the relevant evidence. If the technical purpose is unclear, narrow the proposed work first. A change to accepted scope, role ownership, or material intent is **not automatically a new Human approval request** when the project explicitly delegated that class of decision and no applicable Human Gate requires approval; record authorized changes in their authoritative sources and re-verify affected checks. When the change exceeds delegation, authority is uncertain, or a Human Gate applies, present the existing rule, proposed change, rationale, consequences, and decision needed to the authorized owner before the affected action. A novel tool or agent is not an improvement solely because it is available.

**Risk classification is not included in the delegated-intent exception above.** Follow CORE `risk-classification.md` and `human-gates.md`: agents may recommend or raise their own risk classification, but may not unilaterally change a classification assigned by a human or project policy. Material newly discovered impact requires reclassification and satisfaction of the applicable higher-level expectations and gates **before the affected action**. Delegation of routine methods or product-intent decisions does not waive a risk-classification Human Gate.

## Distinguish a usable outcome from unfinished enabling work

For a multi-stage task, use three **separate questions** before proposing more verification or holding another increment:

1. **Scoped outcome:** What usable result has actually been verified, for which environment, time, identity, and evidence limits? Use the existing [CORE verification states](../core/verification.md#verification-states), not a new status vocabulary.
2. **Task/requirement completion:** Which accepted task conditions and material requirements still lack evidence, and where is their authoritative ownership recorded?
3. **Next-action readiness:** What specific next increment is safe and authorized **now**, based on its own authoritative dependencies and protected-action gates?

This is a **decision-timing checklist**, not an additional completion rule. [CORE — Verification ownership across increments](../core/specification-lifecycle.md#verification-ownership-across-increments) remains authoritative for stage-scoped completion, deferred checks and their owners/evidence, and proposed changes to task gates or dependencies. A usable bounded result neither closes an unfinished issue nor verifies broader requirements. If splitting a gate or transferring later verification would help, **propose** it through the project's existing decision/task authority; do not silently perform the edit or create a competing task authority.

Assess an action-specific block using the existing [Separate stopping an attempt from ending all technical work](#separate-stopping-an-attempt-from-ending-all-technical-work) guidance: a blocked publication or external write stays blocked, but this does not automatically block **independently authorized** local work. Do not bypass security hooks, dismiss real private-path findings, or infer that unverified downstream operations are safe. Before expanding supporting work, classify it as **needed before the next decision**, **owned by a later increment**, or **independent remediation**, and reconsider whether it directly advances the accepted outcome.

The [CORE verification rules](../core/verification.md), [risk classification](../core/risk-classification.md), and [Human Gates](../core/human-gates.md) still govern evidence, risk, and authorization. This optional aid introduces no new gate, artifact, status, or permission.

## Decide when verification is sufficient for the next decision

Verification is part of delivery, not an unlimited parallel deliverable. Select meaningful checks from accepted outcomes, material invariants, risk, and the scope of the next decision—not from a target test count or a demand for exhaustive evidence.

Before expanding a test suite, repeating a broad capture, or building another verification helper, consider:

- **Coverage:** Which material acceptance condition, invariant, or credible failure mode remains untested? Distinguish new evidence from repeated confirmation of the same fact.
- **Value:** Could the result change the next implementation, release, protected-action, or risk decision? Prefer the narrowest reliable check or existing reusable reader/test when it can answer the question.
- **Cost and regressions:** Would added test code, fixtures, manifests, approvals, or investigations introduce more defects and maintenance burden than the risk they are meant to reduce? Use independent negative cases for consequential guards, not merely more self-consistent fixtures.
- **Delivery progress:** Is verification resolving a blocker for the intended product or becoming a new workstream without a clear acceptance decision? Record the distinction between product/feature progress, platform supplementation, and test-harness development.

Where material acceptance conditions and required invariants have adequate scoped evidence, and no unresolved material risk calls for more immediate checking, move to the next authorized delivery task rather than automatically adding another verification layer. A diminishing return is a **reason to reassess**, not a fixed numerical cutoff or permission to mark unknown conditions Verified. For remaining gaps, record their risk and owner, narrow the claim, obtain explicitly required risk acceptance, or transfer verification to the correct downstream stage without losing accountability.

Do not skip mandatory security/permission checks, protected-action gates, or checks needed for newly discovered high-impact risk simply to save time. After a material change, rerun the **affected** checks as CORE requires; this does not imply repeating every historical inventory. Prefer correcting and reusing a shared verification contract to creating a new target-specific framework for each failure.

## Confirm that consequential checks can actually fail

A green check is useful only if it covers the intended behavior and would detect a credible failure. This is a **risk-calibrated diagnostic**, not a requirement to run mutation testing, build a second test framework, or add negative cases to every low-risk change.

- For a **new or materially changed check** guarding consequential authorization, data integrity, protected contracts, external side effects, or a material release decision, establish that the check fails on an intentionally invalid but safely isolated case. For CI wrappers, guard against empty target lists, lost exit status, and false-green skipped work where these would defeat the claimed coverage. Use existing test infrastructure first.
- When a consequential fix is claimed to be protected by a newly written regression test, consider verifying that the test fails **without that fix** (for example, with a controlled revert in an isolated checkout), if safe and proportionate. Distinguish a test that exercises the behavior from one that merely mirrors the new implementation. Do not run a destructive, shared-environment, paid, or otherwise protected negative test without its applicable authorization.
- Record enough evidence to support the check's scope: what was exercised, what failed as expected, and what passed with the intended behavior. Counts or explicit input-set assertions are useful where an empty collection could falsely pass; they are not a universal reporting format.
- For a small, reversible PoC or a low-risk local change, relevant existing checks, a focused manual check where appropriate, and diff self-review may be sufficient. Do not add checker-of-checker infrastructure solely because a large-scale case study used it. Apply CORE risk classification, verification, and Human Gates if new impact is discovered.

## Bound measurable improvement loops when justified

Automated feedback loops are an **optional technique** for recurring, measurable work—not a required factory for every project. Prefer a direct bounded fix for one-off PoCs and low-volume issues. Consider a loop when repeated signals, stable evaluation, and the expected reduction in recurring work justify its setup and maintenance.

Before delegating a repeated loop, define in the **existing authoritative task or plan**, when material:

1. **Target and baseline:** which measurable defect, latency, cost, or quality signal should improve, and how the starting state is measured.
2. **Non-regression conditions:** which accepted behavior, important tail cases, permissions, and safety constraints must not become worse; do not trade away coverage to improve a speed metric.
3. **Keep/revert evidence:** an objective comparison or scoped acceptance check that decides whether each proposed iteration is retained, rejected, or inconclusive.
4. **Bounds:** a project-appropriate attempt/time/cost limit, repeated-failure stop conditions, and escalation for changed scope or risk. Do not copy a particular team's numerical limits as universal policy.
5. **Execution authority:** which local proposals and read-only checks are delegated, and which merges, configuration changes, shared-data operations, deployments, or releases still require the applicable approval.

After an authorized rollout, compare the relevant signal on versions that **actually contain the change**; absent or incomparable observations do not establish improvement. Keep the loop's evidence and outcome scoped, and stop or return to the decision owner when conditions are not met. CORE verification states, risk reclassification, and protected-action boundaries remain in force; this guidance creates no new permission, gate, or mandatory artifact.

## Preserve evidence and assess the pilot

Keep observed facts, hypotheses, policy proposals, and approvals distinguishable. Record current versus historical results, failed versus unperformed actions, and the scope of each verification result. A newly approved acceptance rule applies prospectively; do not retroactively rewrite a failure as a passing run. Task completion, requirements verification, tool-native success, and manual/platform supplementation are separate claims where material. Attribute execution paths and tool behavior to actual invoked tools, logs, and primary documentation rather than inferring them from output format alone, and distinguish documented tool or specification behavior from autonomous agent fallback. When execution evidence is unavailable or inconclusive, record the attribution as unknown or explicitly hypothetical; documented capability alone does not establish what occurred in a particular run.

After a bounded trial, evaluate both **correctness and overhead**: protected actions stayed gated, decisions remained consistent across sessions, appropriate investigations progressed autonomously, unnecessary approval requests declined, and broad diagnostic detours or extra artifacts did not increase. Do not generalize a single project/client/tool observation into universal policy without further evidence.

Proposed rationale and pilot/evaluation limits: [Decision 0005](../../docs/decisions/0005-pilot-bounded-agent-autonomy.md).

Evaluation: [FLOW-001 — scoped outcome and independent blockers](../../evals/scenarios/FLOW-001-scoped-outcome-and-blockers.md) (one earlier self-operated development attempt recorded as Inconclusive; an independently operated run is still outstanding).

Related CORE guidance: [`human-gates.md`](../core/human-gates.md), [`development-loop.md`](../core/development-loop.md), [`verification.md`](../core/verification.md), and [`continuous-learning.md`](../core/continuous-learning.md).

Related optional guidance: [project artifact layout](project-artifact-layout.md) — one optional way to record scoped outcomes, deferred checks, and their verification owners as feature artifacts, when that layout is separately adopted; [human-facing project read model](human-facing-project-read-model.md) — how the state held in the project's authoritative sources can be surfaced to humans without creating a second authority. The semantics of verification ownership themselves are owned by CORE (`verification.md`; `specification-lifecycle.md`, "Verification ownership across increments"); this guide is an operational decision aid for applying them.
