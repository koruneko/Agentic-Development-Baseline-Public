# Change Risk Classification

Requirement level: **CORE**  
Maturity: **STABLE**  
Scope: **BASELINE**

Risk determines the minimum planning, specification/clarification, verification, review, and approval required for a change.

## Risk dimensions

Consider:

- blast radius;
- reversibility;
- architectural impact;
- security and privacy sensitivity;
- data migration or integrity risk;
- public or external API impact;
- production or operational impact;
- external side effects and cost;
- uncertainty about current behavior or intended behavior;
- dependence on external systems or changing specifications;
- omission risk when multiple acceptance conditions must remain coherent.

File count is not a sufficient proxy for risk.

## Low

Typical examples:

- local UI or copy changes;
- narrowly scoped bug fixes with clear authoritative behavior;
- refactors that preserve public contracts and architectural boundaries.

Minimum expectations:

- inspect relevant code and authoritative expected behavior;
- implement a bounded change;
- run relevant verification;
- self-review the diff.

A new feature-spec artifact is not required when expected behavior is already authoritative and unambiguous.

Human approval is not required by the baseline unless the project adds one.

## Medium

Typical examples:

- a new feature within existing architecture;
- a new provider or adapter using established contracts;
- coordinated changes across multiple modules;
- changes with moderate operational consequences.

Minimum expectations:

- make material acceptance criteria explicit enough to review;
- identify material ambiguity before dependent implementation and resolve it according to `specification-lifecycle.md`;
- explicit implementation plan or equivalent reasoning artifact;
- architecture-impact check;
- establish verification intent for material behavior;
- relevant repeatable verification, using automated checks where available and appropriate;
- review acceptance criteria and the implementation diff;
- check that the final implementation materially converges with the accepted intent;
- update descriptive documentation when required.

A project may require human review, but the baseline does not require it universally.

If automated verification is unavailable, use the strongest practical alternative and report the resulting verification state honestly rather than treating lack of automation as either automatic failure or automatic success.

## High

Typical examples:

- changing an architecture invariant or dependency direction;
- authentication or authorization changes;
- public API or persistent data model changes;
- security-boundary changes;
- migrations with meaningful rollback cost;
- changes that can materially affect production behavior outside the local feature.

Minimum expectations:

- create an explicit specification or acceptance record when intended behavior is being introduced or materially changed;
- resolve material clarification before dependent implementation;
- create an explicit implementation plan and task breakdown;
- consider alternatives and consequences;
- review specification / plan / task consistency before expensive or consequential implementation when useful;
- map material acceptance criteria to verification evidence at a level sufficient to expose omissions;
- perform stronger verification than the happy path alone;
- check final specification / plan / task / implementation convergence;
- obtain relevant architecture/security review;
- obtain human approval for a protected normative decision before it is finalized;
- obtain human approval before executing a protected external action unless the exact target, operation, and environment are already within an explicit prior authorization.

Formal requirement identifiers or a traceability matrix are not required unless project policy or the change context makes them useful.

Approval to design or prepare a High-risk change does not automatically authorize deployment, migration, shared-data mutation, or another external side effect.

Clarification of product intent is separate from protected approval. A High-risk task may need both, either, or neither at a particular point depending on what remains unresolved and what consequential action is being considered.

## Critical

Typical examples:

- destructive production-data operations;
- secrets or credential handling with broad impact;
- irreversible migrations without a reliable recovery path;
- deployment or infrastructure actions with severe external consequences;
- changes explicitly classified as critical by project policy.

Minimum expectations include all applicable High-risk expectations plus:

- explicit human authorization for the consequential action;
- rollback or recovery strategy where technically possible;
- independent verification appropriate to the domain;
- clear separation between preparing the change and executing the irreversible or protected action;
- confirmation immediately before execution that the authorized target, operation, and environment still match the intended action.

## Reclassification during work

Risk is not fixed at task start.

This list is the canonical reclassification trigger list for the baseline. Other baseline files refer to it instead of restating their own trigger lists.

Reclassify when new information reveals materially different impact, including:

- access to production or shared systems;
- persistent-data mutation;
- previously unknown security or privacy implications;
- external calls with cost or irreversible effects;
- material financial consequences or new external-system impact not previously in scope;
- protected public-contract changes;
- architecture-invariant changes;
- reduced rollback capability;
- newly discovered requirement ambiguity or omission risk that materially changes the work.

When the required level increases, satisfy the higher-level expectations before continuing with the affected action.

## Approval scope

A human approval should be interpreted according to its stated scope, not maximized or minimized for convenience.

If an approval already identifies the relevant target, action, and environment and those remain unchanged, redundant approval is not required by the baseline. If the target, action, environment, material consequences, or assumptions change, evaluate whether the existing approval still applies before execution.

Approval and clarification must not be conflated: an answer that clarifies intended behavior is not automatically authorization for a protected action, and the absence of a protected approval requirement is not permission to invent unresolved product intent.

## Escalation rule

When uncertain between two levels, use the higher level until the uncertainty is resolved.

An agent may recommend or raise a classification. It must not lower a project- or human-assigned classification without explicit authority from the assigning project policy or human; wanting to reduce process requirements is not by itself such authority.