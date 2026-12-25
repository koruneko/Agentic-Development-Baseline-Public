# Specification Lifecycle

Requirement level: **CORE**  
Maturity: **EXPERIMENTAL**  
Scope: **BASELINE**

The baseline uses specification-driven practices when they reduce material ambiguity or improve traceability, without requiring a heavyweight specification ritual for every task.

## Principle

Human intent should remain distinguishable from implementation choices throughout a change.

A request, issue, prompt, meeting note, or product brief may be a **requirement seed** rather than an implementation-ready specification. Agents should not silently turn materially ambiguous product intent into implementation decisions merely because a plausible choice exists.

Specification depth scales with risk, ambiguity, and the durability of the behavior being changed.

## 1. Decide whether an explicit specification is needed

An explicit feature specification is normally useful when one or more of the following apply:

- the change introduces material user-visible behavior;
- multiple requirements or edge cases must remain coherent;
- the work crosses modules, providers, services, or persistent-data boundaries;
- several implementation approaches could produce materially different outcomes;
- acceptance criteria are not already authoritative and discoverable;
- the change is medium, high, or critical risk and a durable intent record improves reviewability;
- the work is likely to span sessions, agents, or reviewers.

A trivial typo, mechanical refactor, dependency refresh, or narrow bug fix with already-authoritative expected behavior does not require a new specification artifact merely to satisfy process.

Projects may store specifications in repository files, issues, work-item systems, or another agent-accessible source. The baseline does not mandate a filename or directory layout.

## 2. Separate intent from implementation

A specification should primarily describe **what** outcome is required and **why** it matters.

Typical specification content includes:

- intent / problem statement;
- actors or affected users/systems;
- required observable behavior;
- acceptance criteria;
- important edge, failure, permission, or state-transition behavior;
- non-goals or explicit exclusions when scope could otherwise expand;
- unresolved questions and their status.

Implementation details such as concrete classes, libraries, internal module structure, algorithms, or migration mechanics normally belong in the implementation plan unless they are themselves externally imposed constraints.

Do not let an implementation choice silently redefine a requirement.

## 3. Clarification gate

Before planning or implementation, identify ambiguity or missing information that can materially change:

- observable behavior or acceptance criteria;
- data meaning, persistence, retention, or migration semantics;
- authentication, authorization, privacy, or security behavior;
- external side effects, costs, destinations, or production impact;
- public contracts or compatibility;
- architecture invariants or another protected normative rule.

For each material ambiguity:

1. inspect authoritative repository or external evidence when the answer may already exist;
2. resolve it from authoritative evidence when possible and record the source or resulting decision where appropriate;
3. otherwise ask the human or other authorized decision owner rather than silently choosing a product meaning;
4. update the authoritative specification or acceptance criteria with the resolved decision before relying on it downstream.

Agents should not ask humans to decide routine implementation details that are safely delegated and can be derived from project architecture, conventions, or technical judgment.

Examples normally owned by the agent include local names, file placement within established project conventions, and implementation mechanics that preserve the stated behavior and architecture.

Examples that commonly require clarification include conflicting observable behaviors, data-retention meaning, permission semantics, destructive behavior, or another choice that changes what the product is supposed to do.

### Non-interactive environments

If the active agent surface cannot ask a question interactively, record the unresolved question in a durable task/specification artifact and stop before the dependent implementation decision.

Use a clear state such as `BLOCKED_BY_CLARIFICATION` or the project's equivalent. Do not invent a requirement merely to continue execution.

## 4. Establish acceptance criteria and verification intent

For material behavior, acceptance criteria should be observable enough to verify independently of the implementation structure.

Before implementation for work where omission risk is material, identify how important acceptance criteria are expected to be verified. This is **verification intent**, not a universal requirement to write test code before production code.

Examples include:

- an automated unit/component/integration/system test;
- a runtime or end-to-end scenario;
- an architecture/dependency check;
- a security/policy check;
- a targeted manual procedure when automation is impractical.

Verification design must follow `verification.md`.

## 5. Plan and decompose without changing the requirement

Planning translates the required outcome into a technical approach. Work decomposition translates that approach into executable tasks.

The project should preserve enough linkage that a reviewer or agent can determine, at an appropriate level of detail:

- which acceptance criteria the plan addresses;
- whether all material requirements have implementation work;
- whether tasks introduce behavior not justified by the specification;
- whether a plan or task contradicts the specification or normative architecture.

Formal requirement identifiers or a traceability matrix are not required for every project. Use the lightest mechanism that makes material omissions and contradictions detectable.

### Verification ownership across increments

Define each executable task's completion conditions so they can be evidenced at that task's stage. A material requirement may need additional verification after downstream artifacts exist; do not make an upstream task's closure depend on a later task that itself requires the upstream task to be completed.

When verification must occur later:
- retain the original material acceptance condition in its authoritative requirement source;
- assign the deferred check, expected evidence, and an identifiable owner or later task/gate in the authoritative task and verification records;
- verify what exists now and keep the deferred condition **Unverified** or **Partially verified**, as supported by evidence, until the later check actually runs;
- distinguish the earlier task's scoped completion from verification of the entire requirement, feature, or system.

This changes **when and where evidence is collected**, not what the product must satisfy. Do not silently remove an accepted completion condition, close a task under a newly narrowed definition, or change dependencies without following the project's decision authority and updating the authoritative task breakdown, plan when affected, and acceptance-to-evidence mapping. If postponing a check would leave a near-term irreversible, data, security, compatibility, or other material decision unprotected, obtain suitable earlier evidence or block the dependent action instead. Follow `verification.md` for evidence states and residual risk.

### Progressive elaboration and planning exit

Plan in enough detail to make the **next consequential increment** implementable and verifiable, not to eliminate every uncertainty in the eventual product. Establish a shared high-level direction and cross-cutting invariants early; refine feature-specific behavior, technical design, and task dependencies when the affected increment approaches implementation.

The clarification gate in §3 remains cumulative: before deferring a question, check **all** material-ambiguity categories there, including observable behavior and acceptance criteria; data meaning, persistence, retention, and migration; authentication, authorization, privacy, and security; external effects, costs, destinations, and production impact; public contracts and compatibility; and architectural or other protected rules. Resolve ambiguity before any dependent decision or action, especially one that is irreversible or difficult to change. Questions genuinely independent of the next safe increment may remain explicit later decisions with an owner or decision point; they must not silently become implementation assumptions or weaken a required verification gate.

A planning or clarification round can stop when the next bounded increment has sufficiently clear accepted behavior, applicable constraints, verification intent, and known blockers for safe execution. An additional design possibility or review suggestion is not automatically a planning blocker. Distinguish **must resolve now**, **may decide during implementation**, and **future scope**; reopen upstream decisions when new evidence materially changes them.

Use the expected value of further exploration as a judgment input: consider rework risk, cost of late change, likelihood of obtaining better evidence through an early experiment, and review/agent effort. These are qualitative trade-offs, not quotas, fixed question counts, or permission to skip required gates. Prefer a narrow end-to-end experiment when it can safely test an uncertain integration before detailed downstream planning.


## 6. Analyze consistency before expensive implementation when useful

For medium/high-risk or materially ambiguous work, review the specification, plan, verification intent, and task breakdown for:

- uncovered acceptance criteria;
- implementation tasks with no justified requirement or architectural need;
- plan choices that contradict the specification;
- unresolved ambiguities that were accidentally converted into assumptions;
- verification gaps for material behavior;
- task completion gates that can only be checked after a dependent later task, without an assigned later verification owner.

Fix the artifact that owns the problem rather than compensating downstream. Requirement problems return to the specification/clarification step; technical-design problems return to planning; decomposition problems return to the task breakdown.

## 7. Flow discoveries back to the authoritative source

Implementation can reveal constraints, missing cases, or incorrect assumptions. Discovery is not permission to let code become the new requirement by accident.

When implementation discovery would materially change intended behavior:

1. stop the dependent implementation decision when needed;
2. determine whether the agent has explicit authority to change the affected product intent;
3. if that authority has not been explicitly delegated, obtain the authorized decision owner's decision before changing the authoritative requirement/specification;
4. update the authoritative requirement/specification only after the change is authorized, then update affected acceptance criteria, plan, tasks, and verification intent;
5. resume implementation against the revised authoritative intent.

An agent may update an authoritative specification without another clarification round when the change merely records an already-authorized decision or when explicit delegation permits the agent to make that class of product-intent decision.

If the discovery is purely technical and preserves intended behavior, update the plan or descriptive knowledge as appropriate without unnecessary requirement churn.

## 8. Verify correctness and check convergence

Verification asks whether relevant behavior and invariants have sufficient evidence.

Convergence asks whether the implemented result, taken as a whole, still matches the authoritative intent and whether required work was omitted or unjustified work was introduced.

For material specification-driven changes, completion review should therefore consider both:

- **correctness evidence** — do the implemented behaviors and invariants pass the relevant checks?;
- **intent convergence** — are the specification/acceptance criteria, plan, completed work, and final behavior materially aligned?

If a convergence review finds a requirement gap, return to the artifact that owns the gap rather than editing the specification after the fact merely to match the code.

## 9. Keep the process risk-adaptive

This lifecycle adds gates where they reduce real uncertainty; it does not make every task follow the same ceremony.

A low-risk change with authoritative expected behavior may move directly from understanding and risk classification to implementation and verification.

A medium-risk feature often benefits from explicit acceptance criteria, clarification of material ambiguity, a reviewable plan, requirement-derived verification intent, and a convergence check.

High/critical work should make material intent, unresolved decisions, architecture/security/data consequences, verification strategy, and required human gates explicit before consequential execution.

Project policy may strengthen these defaults.
