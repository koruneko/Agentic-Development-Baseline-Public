# Adopting Agentic Development Baseline

Requirement level: **CORE**  
Maturity: **EXPERIMENTAL**  
Scope: **PROJECT**

This guide defines the minimum adoption requirements for projects evaluating Agentic Development Baseline during the v0.1 Public Preview.

In this guide, a **pilot** is a trial in a real project. Record which rules apply, check that the agent can find them, and use comparable starting conditions across runs. Each project chooses when to adopt updates.

[日本語で導入手順を読む](../README.ja.md#自分のプロジェクトに導入する)

## 1. Pin the baseline revision

Record the exact baseline revision used to create or update the project guidance.

Prefer a commit SHA or release tag rather than a moving branch name.

In `AGENTS.md`, fill:

```text
Adopted baseline revision: <commit SHA or release tag>
```

A later change to this baseline repository does not automatically change an already-adopted project's policy.

## 2. Materialize effective project policy

Start with:

- `templates/project/AGENTS.md`
- `templates/project/ARCHITECTURE.md`

Use `templates/project/FEATURE_SPEC.md` when the project needs an explicit feature specification; do not create one for every trivial change merely because the template exists.

Replace placeholders with real project information and remove examples that are not true for the project.

The downstream agent must be able to reach the minimum rules it is expected to follow from the repository and active instruction mechanism. Do not claim baseline adoption based only on a remote document that the selected agent surface cannot access.

The project `AGENTS.md` contains the **minimum locally effective** risk, clarification, verification, delegation, and Human-Gate behavior needed for the pilot. `ARCHITECTURE.md` is the authority for the project's normative architecture **when `Adopted`**; in `Bootstrap`/`Draft`, its proposed rules do not supersede existing adopted architecture. A shorter entrypoint must not make these rules depend on a remote file that the agent cannot read.

For progressive disclosure:
- Keep mandatory safety/intent/verification boundaries in locally reachable project instructions; refer to the project's authoritative requirements, architecture, and verification documents for detail.
- **Do not assume** `baseline/` exists in a downstream checkout. References to `baseline/core/` or `baseline/optional/` identify documents in the separate **pinned Baseline repository**, not relative project-local paths.
- To consult additional source rationale when online and authorized, use the exact pinned revision and file path in the Baseline repository. If unavailable, follow the **local effective policy** rather than guessing missing rules or claiming they were loaded.
- Adopt optional patterns only where useful. If an adopted pattern becomes **mandatory project behavior**, materialize the required portion in clearly owned **project-local instructions** so it remains available without remote access. Pinned upstream material can provide optional background, not substitute for effective local policy. A project-local snapshot or vendored subset is optional, not a second independently edited authority. Record origin, revision, adopted scope, and update owner.
- Test the agent's instruction reachability from its actual work surface, including an **offline/repository-only** scenario where applicable: can it identify the applicable Human Gates, risk escalation, clarification stop, verification states, and authoritative locations without opening the Baseline repository? Mark failed delivery or unknown evidence explicitly.

Do not shrink guidance to an arbitrary line count. Remove repeated explanations and optional inline detail before removing a safety-critical decision boundary.

## 3. Record overrides and exceptions

Record:

- project rules that strengthen or specialize the baseline;
- tool-specific projections or overrides;
- approved exceptions that weaken a CORE rule;
- the rationale and approving decision for such exceptions.

Use stable repository paths for these records. If there are no overrides or exceptions, write `none` rather than leaving the state ambiguous.

A project-specific rule should remain project-specific unless later evidence supports generalizing it.

## 4. Define architecture authority

`ARCHITECTURE.md` is the designated project source of truth for **adopted** architecture rules, including:

- allowed dependency directions;
- architecture invariants;
- protected public contracts;
- approved architecture exceptions.

For a greenfield project, the template may start in **Bootstrap/Draft** while an agent proposes architecture. A draft is **not automatically normative**. Adoption of protected architecture choices requires the applicable Human Gate and a recorded decision; routine delegated drafting does not. Existing adopted rules continue to govern until an authorized replacement is adopted; marking a new document Draft cannot suspend them. **Superseded** must name the replacing adopted source and approval record. Design approval does not authorize protected deployment or external execution.

`AGENTS.md` should point to this source rather than independently maintaining a second copy of the same architecture rules.

Descriptive architecture may be updated by agents. Normative architecture changes follow the Human Gate. When an existing project's adopted constraints are undocumented or unclear, inspect current code, tests, contracts and durable decisions; do not assume that a new Draft overrides them. Escalate unresolved material boundary changes to the authorized decision owner under the applicable clarification/Human Gate.

If the project maintains roadmaps, backlog documents, future feature specifications, or architecture proposals, make their locations and status discoverable to the agent. Their presence must not be ambiguous with current behavior or normative architecture.

The baseline does not require a `ROADMAP.md`, a `docs/features/` directory, or another specific planning layout. Projects may use their existing issue tracker or documentation structure as long as current policy and future intent are distinguishable.

### Optional human-facing project read model

A project may maintain a concise human-facing project status/read-model document when doing so materially reduces orientation cost for maintainers or reviewers. This is **not required for baseline adoption**.

If adopted:

- identify it as a derived, non-authoritative view;
- keep authoritative ownership in the project's existing README/product docs, architecture source, Roadmap/backlog, Feature Specs, decisions, tests/CI, or verification records;
- update authoritative sources before refreshing the read model;
- refresh it after material changes to current capability, delivery status, planning state, or verification state;
- never use it to infer or overwrite requirements, architecture, or verification evidence;
- prefer links and concise summaries over copying long authoritative content.

The project may choose any clear filename or location. `docs/PROJECT_STATUS.md` is one example, not a required convention. See `baseline/optional/human-facing-project-read-model.md`.

## 5. Define specification and clarification ownership

If project work can include non-trivial feature development, record where authoritative feature requirements or specifications live when such artifacts exist.

A human-provided prompt, issue, brief, or request may be a requirement seed rather than an implementation-ready specification. The active agent should be able to:

- distinguish required observable behavior from technical implementation choices;
- identify material ambiguity before implementation;
- resolve answers from authoritative project evidence when available;
- ask the authorized human/decision owner when product meaning remains unresolved;
- record the resolved decision in the authoritative requirement/specification;
- stop dependent implementation in a non-interactive surface when material clarification is unavailable.

Do not require human clarification for routine implementation details that remain within delegated technical judgment.

For projects using explicit feature specs, the content of `templates/project/FEATURE_SPEC.md` can be materialized or adapted into the project's chosen authoritative specification location. The template filename is not itself a second required artifact.

If a project has chosen repository files for feature artifacts, has no clear agent-accessible convention or other authoritative source already serving the same semantic roles, and no selected tool owns an equivalent authoritative layout, `baseline/optional/project-artifact-layout.md` provides a recommended default under `docs/features/<feature-slug>/`. This is a default for discoverability, not a CORE layout requirement. Do not create a second parallel artifact tree when an issue/work item, clear existing project convention, or tool-owned layout is already authoritative. If authority is unclear, identify the project-designated owner before selecting or creating a competing specification location. Selecting a new tool does not itself transfer authority; if the authoritative location changes, update the ownership rule and references explicitly and make the old source's superseded/reference-only status unambiguous.

## 6. Define verification

Record a primary verification entry point in project guidance.

Examples may be a script, task, command set, or documented manual procedure. The baseline does not require one universal toolchain.

For material behavior, verification should preserve enough acceptance-to-evidence linkage that required behavior omitted from implementation does not disappear merely because implementation-derived tests pass.

The project must be able to report material conditions as:

- Verified
- Partially verified
- Unverified

If important verification is unavailable, the project must not silently treat the condition as successful.

During greenfield bootstrap only, if no runnable verification entry point exists yet, record `bootstrap-pending` with a named owner and explicit milestone by which risk-appropriate verification will be established. This records an incomplete setup, **not** successful verification or a waiver of applicable checks. Before affected implementation or protected execution, establish the required verification approach; low-risk work is not automatically exempt.

## 7. Select tool adapters and delivery surfaces

For each coding-agent environment used in the pilot:

1. identify the relevant adapter under `baseline/adapters/`;
2. record the exact client/surface used;
3. identify which instruction mechanisms are expected to deliver the project policy;
4. apply any required minimal projection/reference for that surface;
5. collect the best available evidence that the intended instruction set is reachable.

Instruction ownership and instruction delivery are separate. A Copilot-specific or Codex-specific file may deliver a rule without becoming the authoritative source of that vendor-neutral rule.

If delivery cannot be confirmed, record it as `unknown`. Do not later classify a failure as an instruction wording defect without considering delivery as an alternative explanation.

Delivery evidence is graded: observed client/platform instruction-load logs or equivalent direct traces are stronger evidence; a fresh-session orientation/canary answer about pinned revision, architecture status and verification entry point is **supporting evidence only**, because it may be inferred from other context; file existence alone does not prove loading (`unknown`). Use canary checks when adopting a new surface or diagnosing suspected delivery failure, not as a mandatory prompt on every session. Record source and limits of evidence.

## 8. Confirm delegated external scope

Before a pilot task that can touch external systems, record or establish the relevant authorization boundary, especially for:

- production/shared environments;
- persistent data;
- secrets or credentials;
- paid or externally visible API actions;
- deployment or messaging actions;
- destructive or irreversible operations.

Permission to prepare code or commands does not automatically authorize executing them against a protected target.

## 9. Adoption check

Before the first comparable pilot run, confirm:

- [ ] exact baseline revision is recorded;
- [ ] project `AGENTS.md` has no unresolved required placeholders;
- [ ] `ARCHITECTURE.md` records status and decision owner; `Adopted` has its adoption record; `Bootstrap`/`Draft` distinguishes proposals from any existing adopted source; `Superseded` identifies the approved replacement authority;
- [ ] if future planning / feature specs exist, their location and non-current / non-normative status are distinguishable;
- [ ] project overrides are recorded or explicitly `none`;
- [ ] approved exceptions are recorded or explicitly `none`;
- [ ] the project can distinguish a requirement seed from implementation-ready intent when material ambiguity exists;
- [ ] material clarification can reach an authorized human or be recorded as a blocking question when the agent surface is non-interactive;
- [ ] primary verification entry point is recorded; for a greenfield **initial setup only**, `bootstrap-pending` may be recorded with explicit owner/milestone, but a comparable pilot execution must establish the applicable verification approach and satisfy required starting conditions; pending work is not claimed Verified;
- [ ] material acceptance criteria can be linked to verification evidence at a risk-appropriate level;
- [ ] active coding-agent client/surface is recorded;
- [ ] expected instruction-delivery mechanism is recorded;
- [ ] instruction-delivery evidence is recorded or explicitly `unknown`;
- [ ] protected external scope is understood for tasks that can cause side effects.

A pilot run that materially violates its required starting conditions should be marked invalid for like-for-like comparison rather than forced into pass/fail evidence.

## 10. Updating an adopted project

When moving a project to a newer baseline revision:

1. compare the adopted revision with the proposed revision;
2. identify changes that affect local project policy, adapters, templates, specification practices, or eval assumptions;
3. preserve project overrides and approved exceptions unless intentionally changed;
4. update the recorded baseline revision only after the effective project policy is updated;
5. re-run relevant project checks or evals when the baseline change is meant to affect agent behavior.

The v0.1 pilot does not require automated synchronization. Explicit, reviewable updates are preferred while the baseline is still changing rapidly.
