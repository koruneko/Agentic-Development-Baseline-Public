# Feature Specification

> Use this template only when an explicit feature specification is warranted. Replace placeholders and remove sections that do not apply.

## Status

- Specification / intent status: `[Draft / Needs clarification / Accepted / Superseded — acceptance record: link or reference when Accepted]`
- Owner / decision authority: `[person or role; acceptance decision reference when applicable]`
- Delegated implementation scope: `[not yet delegated / scope or link to approved task or issue; distinct from external execution approval]`
- Implementation progress: `[Not started / In progress / Implemented — see linked PR, issue, or code]`
- Verification status: `[Unverified / Partially verified / Verified — see linked evidence]`
- Failed / unmet acceptance criteria (if any): `[criterion, observed failure, or link to evidence]`
- Intent convergence (when applicable): `[review outcome, remaining gaps, or link to the relevant review]`
- Source request / issue: `[link or reference]`

> Keep these dimensions distinct: Report failed acceptance criteria explicitly as unmet; do not classify a failed check as partially verified, and do not mark verification `Verified` while any material failed / unmet criterion remains listed. Verification evidence does not by itself establish intent convergence (no missing or unintended additions relative to accepted intent). Accepting a specification does not by itself authorize protected external execution, and marking work implemented does not mean acceptance criteria are verified. Omit or simplify fields that add no value for low-risk work.

## Intent

[What problem or outcome matters, and why.]

## Required behavior

[Describe observable behavior without prescribing implementation details unless a technical constraint is itself authoritative.]

## Acceptance criteria

- **AC-01:** [observable condition]
- **AC-02:** [observable condition]

## Important edge / failure / permission behavior

[Only material cases that affect intended product behavior.]

## Non-goals

[Explicitly out of scope items when needed to prevent scope expansion.]

## Open questions

Record only questions whose answers can materially change product intent, data semantics, permissions/security, external side effects, public contracts, or normative architecture.

| ID | Question | Impact | Status / decision |
| --- | --- | --- | --- |
| Q-01 | [question] | [why material] | `[Open / resolved decision]` |

If a material question is unresolved and the active agent cannot ask interactively, mark the dependent work `BLOCKED_BY_CLARIFICATION` rather than inventing an answer.

## Verification intent

Define how each material acceptance criterion is expected to be evidenced. Do not derive all expected behavior solely from implementation code.

Preserve traceability from each material acceptance criterion through implementation and verification evidence using whatever authoritative mechanism the project already uses (such as issues, PRs, test code, CI output, or a feature verification record like `FEATURE_VERIFICATION.md`). A separate tracking table is not mandatory; what matters is that unverified or failed criteria remain visible rather than being conflated with implementation completion.

| Acceptance criterion | Intended evidence |
| --- | --- |
| AC-01 | [unit / integration / runtime / manual / other] |
| AC-02 | [evidence] |

## Planning handoff

Technical implementation details belong in the project plan or equivalent working artifact. Planning must not silently redefine this specification.

## Change history / flow-back

When implementation discovery materially changes intended behavior, record the approved requirement change here (or in the project's authoritative decision mechanism) before treating the changed behavior as valid.
