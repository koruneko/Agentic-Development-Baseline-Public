# Development Loop

Requirement level: **CORE**  
Maturity: **STABLE**  
Scope: **BASELINE**

The baseline uses a risk-adaptive loop rather than one mandatory workflow for every task.

## Default loop

```text
Understand → Classify risk → Define/confirm intent as needed → Clarify as needed → Plan/decompose as needed → Implement/prepare → Verify → Check convergence as needed → Review as needed → Update knowledge → Report
```

This is iterative, not strictly linear. New impact may require reclassification, failed verification may require revision, implementation discoveries may require returning to the authoritative specification, and any change made after verification that affects behavior, a protected rule, or a verification target requires the relevant checks to be run again.

The specification and clarification stages are risk-adaptive. A trivial change with authoritative expected behavior does not require a new feature specification merely to follow the diagram. Follow `specification-lifecycle.md` when requirements, acceptance criteria, ambiguity, or traceability are material to the change.

## 1. Understand

Before changing code, the agent should establish enough current state to make the change safely.

At minimum, inspect:

- the requested behavior and acceptance criteria;
- the relevant implementation and tests;
- repository instructions and architecture constraints that apply to the changed paths;
- relevant external API or tool behavior when the task depends on it;
- the delegated scope for external systems, data, credentials, and side effects when applicable.

Treat a prompt, issue, product brief, or other request as a requirement seed when it is not yet implementation-ready. Do not replace inspection with assumptions that can be checked cheaply.

## 2. Classify risk

Use `risk-classification.md` to determine the minimum process required.

Risk classification is about the consequences and uncertainty of the change, not the number of files alone.

Reclassify before continuing when investigation, clarification, implementation, or verification reveals previously unknown material impact, using the canonical trigger list in `risk-classification.md`.

An agent may raise its own classification. It must not lower a human- or project-assigned classification without explicit authority.

## 3. Define or confirm intent as needed

For work where omission or ambiguity is material, establish an authoritative statement of intended behavior and acceptance criteria before implementation.

Keep **what/why** separate from technical **how**. A feature specification may be a repository document, issue, work item, or another project-designated source; the baseline does not require a particular format or path.

Use `specification-lifecycle.md` to decide when an explicit specification is warranted.

## 4. Clarify material ambiguity as needed

Resolve important ambiguity before letting implementation choices silently decide product behavior.

Investigate authoritative existing evidence first. When no authoritative answer exists and the choice can materially change observable behavior, data meaning, security/permission semantics, external effects, public contracts, or normative architecture, ask the authorized decision owner.

Do not escalate routine implementation details that remain within delegated technical judgment.

If the active agent cannot ask interactively, record the unresolved question and stop the dependent implementation work rather than inventing a requirement.

## 5. Plan and decompose as needed

Planning depth should scale with risk and ambiguity.

A low-risk local fix may require only a short internal plan. A medium/high-risk change should make the intended approach, affected boundaries, migration concerns, execution boundary, and verification strategy explicit enough to review.

Where omission risk is material, establish verification intent from acceptance criteria before relying on the implementation as the source of expected behavior.

Plans and task breakdowns are working artifacts. They should not become permanent documentation unless they contain durable knowledge. They must not silently redefine the authoritative requirement.

## 6. Implement / prepare

During implementation:

- prefer the smallest coherent change;
- preserve unrelated behavior;
- follow existing abstractions unless there is a justified reason to change them;
- avoid silently changing normative architecture rules or agreed product behavior;
- keep the working state understandable enough to recover from failed approaches;
- distinguish preparing a protected action from executing it against an external or production target.

If implementation reveals a material requirement gap or contradicts an accepted assumption, flow the discovery back to the authoritative specification/decision before treating the changed behavior as valid. If authority to change product intent has not been explicitly delegated to the agent, obtain the authorized decision owner's decision before updating the authoritative requirement/specification.

Preparation within delegated scope may proceed without repeatedly asking for approval. Before a protected external side effect, apply `human-gates.md` and confirm that the exact target, action, and environment remain within the authorized scope.

## 7. Verify

Verification is mandatory. Use `verification.md` to select evidence appropriate to the change.

Verification should cover both requested behavior and relevant invariants. When authoritative requirements or acceptance criteria exist, material product behavior must not be verified solely by tests inferred from the implementation.

If verification fails, fix the implementation or explicitly explain why the expected check is not applicable. Do not weaken tests, architecture rules, specifications, or acceptance criteria merely to make the change pass.

Verification itself may have side effects. A command described as a test does not bypass the human-gate policy if it writes shared data, invokes a paid or production API, deploys, migrates, or performs another protected action.

After a corrective change, rerun the checks affected by that change.

## 8. Check convergence as needed

For material specification-driven work, compare the final implementation and completed tasks against the authoritative intent, acceptance criteria, plan, and verification evidence.

Look for:

- required behavior that was never implemented;
- behavior that was implemented without a requirement, architectural need, or authorized scope;
- specification/plan/task contradictions;
- unresolved questions that became implicit assumptions;
- acceptance criteria without sufficient evidence.

Convergence is not permission to rewrite requirements after implementation merely to match the code. Return to the artifact that owns the mismatch and resolve it there.

## 9. Review as needed

Review depth scales with risk.

Possible review mechanisms include:

- self-review against the diff, acceptance criteria, and specification when present;
- independent agent review;
- specialized security or architecture review;
- human review.

Human review is required only where the human-gate policy or project policy requires it.

If review changes implementation, behavior, normative documentation, a specification, or an evaluation/verification target, return to the relevant verification/convergence step before relying on earlier evidence.

## 10. Update knowledge

If the change makes repository knowledge stale, update the relevant descriptive documentation as part of the task.

If the task implements, rejects, or materially changes a recorded future plan or feature specification, update the project's authoritative planning/specification record so planned intent does not remain stale or appear unimplemented after the fact.

If the change creates a durable architectural decision, record it using the project's decision mechanism.

Do not convert temporary implementation detail into permanent policy without reason. Do not rewrite normative architecture or product intent to make a non-compliant implementation appear compliant.

Documentation changes that can affect agent behavior, architecture constraints, product behavior, or verification expectations must be considered when deciding which checks to rerun.

## 11. Report

At completion, report:

- what changed;
- the final risk classification and any reclassification that materially affected the task;
- authoritative acceptance criteria or important invariants and their evidence;
- material clarifications/assumptions that affected the result;
- verification state for material conditions: Verified, Partially verified, or Unverified;
- checks that failed or could not be run and why;
- important unresolved uncertainty;
- protected actions that were prepared versus actually executed;
- whether a convergence mismatch remains;
- whether a learning observation should be recorded.

Completion reporting should provide evidence, not merely claim success.
