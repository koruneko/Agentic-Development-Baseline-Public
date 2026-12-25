# Architecture

> Describe current architecture and rules that matter to safe change. Distinguish **proposed** architecture from **adopted normative** policy; do not treat a draft as authorization for consequential implementation.

## Architecture status and authority

- Architecture status: `[Bootstrap / Draft / Adopted / Superseded]`
- Normative decision owner: `[person or role]`
- Adoption decision / record: `[link to approval, or none while unadopted]`
- Existing adopted architecture source, if any: `[path or none]`
- Replacement authority when Superseded: `[path and approved replacement decision, or not applicable]`

**Bootstrap / Draft:** An agent may investigate, outline options and propose initial architecture within delegated planning scope. Draft normative sections are **proposals**, not current rules, unless an existing authoritative policy independently makes them binding. Existing CORE/project Human Gates, security constraints, protected contracts, and risk classifications still apply. An agent must not execute a protected change merely because it drafted an architecture.

**Adopted:** Following approval by the authorized decision owner when required, the identified normative sections become current project architecture policy. Record the decision and align applicable architecture checks. Routine descriptive updates do not require a new adoption decision.

**Superseded:** Use this status only after an authorized replacement is adopted. Preserve the prior decision/provenance and record the replacement's normative source and approved adoption decision; old rules remain binding until that transition.

In an **existing** project, the current adopted architecture remains binding even if this file is initialized or revised in Draft. Bootstrap is for genuinely unestablished initial architecture, **not** a mechanism for bypassing existing rules. Do not reclassify adopted rules as drafts or lower human-/project-assigned risk without authorization. When the status is unknown, inspect existing authoritative decisions before dependent changes.

## Document contract

**When Adopted**, this document is the normative source for:

- allowed dependency directions;
- architecture invariants;
- protected public contracts and compatibility promises;
- explicit architecture exceptions.

Other sections may describe the current implementation. An agent may update descriptive sections when code changes make them stale. During Bootstrap/Draft, propose normative changes for review; once Adopted, materially changing normative rules follows the project's Human Gate. Approval of the design and authorization to execute a protected external action are separate.

## System overview — descriptive

[What the system does and the major runtime/deployment shape.]

## Major components — descriptive

[Describe the primary modules, services, features, layers, or packages and their current responsibilities.]

## Allowed dependency directions — normative

[State the allowed dependency directions explicitly. Prefer a small diagram plus concrete rules.]

> The diagram below is an **example only**. It is not normative for your project; replace it with your actual adopted directions before this document's status becomes Adopted.

```text
[Example]
UI → Application → Domain
          ↓
      Provider contracts
          ↑
   Provider implementations
```

Also state prohibited dependency directions when they are important and observable.

## Architecture invariants — normative

These rules define what must remain true and should be machine-enforced when practical.

- [Invariant 1]
- [Invariant 2]
- [Invariant 3]

For each important invariant, prefer an observable rule over a vague quality such as “keep things loosely coupled.”

## Integration boundaries — descriptive unless explicitly protected

[External APIs, persistence, messaging, operating-system integration, or other boundaries.]

If a boundary has a protected security, compatibility, or authority rule, place that rule in a normative subsection or link to the project's normative security/policy document.

## State ownership — descriptive unless explicitly protected

[Where important state is owned and how it moves through the system.]

## Protected public contracts — normative

[List interfaces, APIs, schemas, events, file formats, or other contracts whose compatibility is intentionally protected. State what kinds of breakage require explicit approval.]

If there are no protected public contracts, say so explicitly rather than leaving the section ambiguous.

## Architecture verification

[Document dependency checks, architecture tests, lint rules, schemas, or other executable enforcement.]

For important prose-only invariants, note whether executable enforcement is unavailable, deferred, or intentionally unnecessary.

## Future plans and proposals — non-normative unless adopted

Product roadmaps, planned features, backlog items, and feature specifications are not normative architecture merely because they are documented.

Architecture proposals remain non-normative until they are explicitly adopted through the project's decision / Human Gate process. Prefer linking to the project's planning or feature-spec documents rather than duplicating future product requirements here.

If the project does not maintain future architecture proposals in this document, say so or remove this section.

## Known exceptions and debt

Exceptions do not silently redefine the intended architecture.

For each approved exception, record or link to:

- the violated or relaxed rule;
- scope;
- reason;
- approving decision where required;
- whether the exception is temporary or indefinite;
- re-evaluation trigger if applicable.

## Decision history

See `[path to decision records, or none]` for durable architecture decisions and rationale.
