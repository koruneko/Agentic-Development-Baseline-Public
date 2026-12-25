# Feature Verification

> Durable verification evidence for a feature, for when preserving it in the repository is useful. Do not create this file merely to restate test code or CI output that is maintained authoritatively elsewhere.
>
> Verification intent belongs in the specification; this file records execution evidence. This feature-local artifact is distinct from the baseline's CORE verification guidance.

## Evidence by acceptance criterion

| Acceptance criterion | Evidence (command / run / artifact) | Scope / conditions (environment, identity, configuration, limits) | State | Date / revision |
| --- | --- | --- | --- | --- |
| AC-01 | [evidence] | [scope] | `[Verified / Partially verified / Unverified]` | `[yyyy-mm-dd / commit]` |

Evidence verifies only the scope it was gathered in: a Dev-only check does not verify Prod-like or environment-integrated behavior. Record the scope limits with the evidence rather than widening the claim.

## Manual / runtime scenarios

[Scenarios that are not self-evident from automated tests, and their observed outcomes.]

## Limitations and residual risk

[What could not be verified and why. If the work is represented as complete despite a material unverified condition, record who accepted the remaining risk.]
