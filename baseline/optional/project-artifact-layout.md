# Recommended Project Artifact Layout

Requirement level: **RECOMMENDED**

Maturity: **EXPERIMENTAL**

Scope: **PROJECT**

This guidance provides a default physical layout for feature-oriented specification artifacts when a downstream project does not already have an established convention.

It does **not** change the semantic rules in `baseline/core/specification-lifecycle.md`. The baseline continues to distinguish requirement seeds, authoritative intent, planning, task decomposition, verification, and convergence independently of filenames or directories.

## When to use this default

Use this layout when:

- the project needs an explicit feature specification;
- the project has chosen repository files as the authoritative location for that feature's specification artifacts;
- there is no already-authoritative issue, work item, document, or other agent-accessible source serving the same semantic role;
- the project does not already have a clear, agent-accessible convention for feature artifacts; and
- no selected tool or workflow owns an equivalent authoritative physical layout.

Do not create a repository `spec.md` merely because this default exists when an issue, work item, or other project-designated source is already the authoritative specification for that change.

If it is unclear whether an existing issue, work item, document, or tool-managed artifact is only a requirement seed or is the authoritative specification, determine the project's ownership rule before creating a competing authoritative artifact. If that ownership cannot be established from agent-accessible project guidance or evidence, treat the authority question as unresolved rather than silently choosing a second source of truth.

Do not reorganize an established project merely to match this recommendation. Existing conventions should be preserved when their ownership and meaning are clear to agents and reviewers.

If a tool such as a specification framework or agent harness owns an equivalent authoritative artifact layout, follow that tool-owned layout instead of duplicating the same semantic artifacts into this layout. If the tool requires only additional metadata or delivery files, add only those tool-specific artifacts rather than treating them as a second authoritative specification tree. Tool-required physical structure is an adapter/tooling concern; the vendor-neutral semantic roles remain the same.

Selecting or installing a tool does **not** by itself transfer authority away from an existing project artifact. When adopting a tool requires moving an authoritative semantic role to a new location, update the project's ownership rule deliberately, update references to the new source, and mark the previous artifact as superseded or reference-only as appropriate. Do not leave two artifacts appearing equally authoritative during the transition.

## Recommended default

```text
docs/
└─ features/
   └─ <feature-slug>/
      ├─ spec.md
      ├─ plan.md
      ├─ tasks.md
      └─ verification.md
```

Only create artifacts that are useful for the change. The tree above is a naming and placement convention, **not** a requirement to create four files for every feature.

### `spec.md`

Primary durable record of feature intent when an explicit specification is warranted.

Typical content:

- distinct status dimensions (specification/intent acceptance, delegated implementation scope, implementation progress, and verification/convergence status, or links to where each is tracked) rather than one conflated lifecycle label;
- owner / decision authority;
- source request / issue / work item when applicable;
- problem / intent and why it matters;
- required observable behavior;
- acceptance criteria;
- material edge, failure, permission, or state-transition behavior;
- non-goals;
- unresolved material questions and decisions;
- verification intent for material acceptance criteria.

`spec.md` should primarily describe **what / why**. Its state and decision authority should make clear whether recorded intent is still exploratory/planned or has been accepted for implementation. It must not be rewritten after implementation merely to legitimize code that diverged from accepted intent.

When using `templates/project/FEATURE_SPEC.md`, apply that template's content to the project's chosen authoritative specification location (for example `docs/features/<feature-slug>/spec.md`). Do **not** create both `FEATURE_SPEC.md` and `spec.md` as parallel authoritative copies.

### `plan.md`

Technical implementation approach for the accepted specification.

Typical content:

- affected boundaries and modules;
- technical approach and alternatives;
- migrations or rollout considerations;
- architecture impact;
- verification approach details that belong to implementation planning.

Use this file only when a durable or reviewable plan adds value. A small change may use an issue, PR description, or short-lived working plan instead.

A feature-local `plan.md` is not a second normative architecture source. Project-wide architecture invariants remain owned by the project's designated normative architecture document.

A starting template is available as `templates/project/FEATURE_PLAN.md`; apply its content at the project's chosen plan location rather than keeping two parallel plan authorities.

### `tasks.md`

Executable work decomposition derived from the specification and plan.

Use it when decomposition improves coordination, resumability, or omission detection across sessions or agents. It is a working artifact, not automatically durable project knowledge. A starting template is available as `templates/project/FEATURE_TASKS.md`.

Projects may omit the `tasks.md` **file**, keep equivalent tasks in an issue/work-item system, or remove/archive it after completion when it contains no durable knowledge. This does not waive CORE planning or task-decomposition expectations when the applicable risk level requires them.

### Reviewable task draft before issue/work-item migration

When a project expects many interdependent tasks or substantial review-driven restructuring, it may first draft the decomposition in a reviewable repository artifact (for example, `tasks.md` in a pull request), then transfer accepted executable tasks to an issue/work-item system for delivery tracking. This is **an optional migration pattern**, not a requirement to create Markdown tasks before every issue.

This can make scope, task boundaries, sequencing, dependencies, and acceptance coverage easier to review together before creating many individual work items. It does not justify detailing distant increments prematurely; a project may preserve a coarse backlog and prepare only the next increment's tasks for migration.

If used:

1. Mark the Markdown draft as provisional, identify the authority for requirements and planning, and review the task set for material omissions, contradictions, unnecessary tasks, dependencies, and completion checks that can only be verified in a later increment.
2. After the applicable plan/task decision is accepted, create or update work items with stable task identities, relevant acceptance references, dependencies, and explicit ownership for checks deferred to later tasks/gates. Verify that the transfer did not omit or change material information.
3. Explicitly switch the task-status/dependency authority to the work-item system in project guidance. Remove or archive the draft, or mark it clearly as historical/reference-only with a fixed revision link; do not maintain two independently editable task authorities.
4. Record later task changes in the current authority. Update the authoritative plan/specification only when the underlying technical approach or accepted intent changes; routine status changes do not require rewriting planning documents.

For cross-stage verification, apply the CORE rule in `baseline/core/specification-lifecycle.md`: transfer *verification responsibility*, not the requirement itself. Record the later task/gate and evidence location in the project's chosen authority without creating a second task-status source. An earlier task's completion does not turn a deferred material check into Verified.

For small, independently reviewable tasks or projects with an established issue-first workflow, direct work-item creation remains appropriate.


### `verification.md`

Optional durable verification evidence for the feature.

Use it when preserving feature-specific evidence in the repository is valuable, for example:

- acceptance criterion → evidence mapping;
- runtime/manual scenarios that are not self-evident from automated tests;
- verification limitations or residual risk;
- evidence needed for later audit, handoff, or regression analysis.

Do not create it merely to restate test code, CI output, or information already maintained authoritatively elsewhere.

Verification **intent** may remain in `spec.md`; feature-local `verification.md` is primarily for durable execution evidence when such a record is useful.

A starting template is available as `templates/project/FEATURE_VERIFICATION.md`.

This optional feature-local artifact is distinct from the baseline's CORE verification guidance in `baseline/core/verification.md`. A project may omit the feature-local `verification.md` **file**, but it may not omit verification required by CORE or applicable project policy. Required evidence may live in tests, CI, a project verification record, an issue/work item, or another authoritative evidence location.

## Why there is no default `implementation.md`

The implemented code and executable configuration are normally the authoritative implementation.

A generic `implementation.md` tends to duplicate the codebase and become stale. Create descriptive implementation documentation only when the project has a concrete need for it, and place it according to the project's normal documentation ownership model rather than making it a mandatory feature artifact.

## Additional artifacts

Projects may add artifacts such as:

- `research.md`;
- `data-model.md`;
- `contracts/`;
- migration or rollout notes;
- domain-specific test plans.

Add them only when they carry distinct useful knowledge. Do not copy every artifact used by every referenced methodology or tool.

## Discovery and authority

Familiar filenames improve human and agent discoverability, but filenames alone do not establish authority.

The project should still record where authoritative knowledge lives, for example in its effective agent guidance:

```text
Current behavior        → README / product docs
Normative architecture  → ARCHITECTURE.md
Future planning         → roadmap / backlog
Feature specifications  → docs/features/
Durable decisions       → decision log
Verification evidence   → tests / CI / verification docs
```

Repository-defined ownership is stronger than relying on a model to infer meaning from a familiar filename.

Related optional guidance: [bounded agent autonomy](bounded-agent-autonomy.md) offers operational decision aids for the judgments these artifacts record — verification sufficiency for the next decision, stopping an attempt versus ending all work, and transferring deferred verification to a named owner (for example in the tasks and verification artifacts above). The verification semantics themselves remain owned by CORE (`verification.md`; `specification-lifecycle.md`). The [human-facing project read model](human-facing-project-read-model.md) may summarize the project-designated authoritative sources for humans, whatever their location; it derives from them and never replaces them. This layout is one possible location for those sources, not a requirement: an established issue/work-item system or tool-managed artifacts may remain authoritative instead.

## Migration rule

When applying the baseline to an existing repository:

1. inspect the existing documentation and task conventions;
2. preserve established locations when their meaning is clear and compatible with CORE semantics;
3. fill any semantic ownership gaps explicitly;
4. use this recommended layout only when no clear, agent-accessible established convention or already-authoritative source serves the same semantic role;
5. when a newly adopted tool requires a different authoritative location, explicitly migrate the ownership rule and references before retiring or demoting the previous source;
6. do not create parallel copies of the same specification merely to conform to this recommendation.

The goal is consistent semantics and discoverability, not directory uniformity for its own sake.

## Pilot observations

Because this recommendation is EXPERIMENTAL, evaluate behavior rather than assuming the layout improves agent performance.

Useful pilot cases include:

- a small change with an already-clear authoritative source → do not create unnecessary feature artifacts;
- a new feature that genuinely needs a repository specification → create only the artifacts that add value;
- an issue or work item that is already authoritative → do not duplicate it into `spec.md`;
- a tool that requires metadata/delivery files only → do not move the authoritative specification unnecessarily;
- a tool that truly requires a new authoritative artifact location → migrate ownership deliberately and avoid dual authority;
- a High/Critical change where `tasks.md` or feature-local `verification.md` is omitted → still perform and record the required decomposition, verification, and evidence elsewhere.

Observe especially whether agents create unnecessary files, duplicate authoritative intent, misidentify authority, or mistake optional files for optional process obligations.
