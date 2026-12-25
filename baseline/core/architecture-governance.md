# Architecture Governance

Requirement level: **CORE**  
Maturity: **STABLE**  
Scope: **BASELINE**

Architecture governance exists to preserve important constraints without forcing agents to follow one universal implementation style.

## Normative vs descriptive architecture

Keep these distinct:

- **Normative architecture** defines invariants: allowed dependency directions, protected public contracts, security constraints, explicit exceptions, and other rules that must remain true.
- **Descriptive architecture** explains the current structure and behavior of the system.

Agents may routinely maintain descriptive architecture. Material changes to normative architecture require the approval appropriate to their risk level.

A project should designate one authoritative repository location for each normative architecture rule. Discovery documents such as `AGENTS.md` may summarize or link to those rules, but should not become independently maintained competing sources of truth.

The v0.1 project template designates `ARCHITECTURE.md` as the authority for dependency directions, architecture invariants, protected public contracts, and architecture exceptions.

## Future plans and architecture proposals

Product roadmaps, planned features, backlog items, and feature specifications do not become normative architecture merely because they are recorded in the repository.

Keep these distinctions explicit:

- **planned product or capability intent** says what may be built later;
- **architecture proposals** describe possible future structural changes and remain non-normative until adopted;
- **normative architecture** contains the rules that apply now.

A project may keep future planning near architecture documentation when that is useful, but the status must remain unambiguous. Prefer linking from the authoritative architecture document to planning material rather than copying future product requirements into normative sections.

When a future proposal is adopted and materially changes an architecture invariant, public contract, security boundary, or other protected rule, apply the project's Human Gate and update the authoritative normative source after the decision is accepted.

The baseline does not require a particular roadmap filename, feature-spec directory, or documentation layout.

## Invariants

Projects should identify a small set of architecture invariants that matter enough to preserve.

Examples:

- UI code must not depend on provider implementations directly;
- one module may consume another only through an exported contract;
- domain logic must not depend on infrastructure concerns;
- external API details must not leak across an adapter boundary.

Do not use vague labels such as “loosely coupled” as the only constraint when a concrete dependency rule can be stated.

## Machine enforcement

Where practical, architecture invariants should be expressed as executable checks: dependency tests, lint rules, type boundaries, schemas, package constraints, or CI checks.

Prioritize machine enforcement when the invariant is important, objectively observable, repeatedly violated, and cheap enough to check without excessive false positives.

Prose remains useful for intent and exceptions, but prose alone is weaker than enforceable feedback.

## Changing an invariant

When a requested change conflicts with an invariant, do not silently bend the implementation or rewrite the rule.

The agent should:

1. identify the conflict;
2. explain why the current invariant blocks the requested design;
3. propose alternatives that preserve the invariant where feasible;
4. if a change is still justified, draft the normative change and rationale;
5. obtain the required human approval before adopting the new architecture policy;
6. update executable checks and dependent guidance only after the policy decision is accepted.

Changing an implementation and then editing the rule to match it is not descriptive maintenance.

## Exceptions

Exceptions should be explicit, narrow, attributable, and reviewable. Prefer a documented local exception over weakening a shared rule for every project.

Where useful, record an exception's scope, reason, approval, and re-evaluation trigger rather than letting it silently become the new architecture.
