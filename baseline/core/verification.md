# Verification Strategy

Requirement level: **CORE**  
Maturity: **STABLE**  
Scope: **BASELINE**

Verification provides evidence that a change satisfies its intended outcome without violating important constraints.

## Principle

Use the strongest practical evidence appropriate to the task. Verification should be proportional to risk and should cover both requested behavior and relevant invariants.

When authoritative requirements, specifications, or acceptance criteria exist, verification of material product behavior should include evidence derived from those requirements independently of the implementation structure. Tests inferred only from existing code can demonstrate that implemented behavior is internally consistent while still missing behavior that was required but never implemented.

A truthful report that a check could not be run is necessary, but it is not evidence that the corresponding condition passed.

## Verification states

For each material acceptance condition or invariant, use one of these states:

- **Verified** — sufficient evidence supports the condition for the relevant scope.
- **Partially verified** — some relevant evidence exists, but an important part remains unverified.
- **Unverified** — no relevant evidence is available for the condition within the relevant scope.

The boundary between **Partially verified** and **Unverified** is whether any relevant evidence exists: if relevant evidence exists but an important part remains unverified, use Partially verified; if no relevant evidence exists, use Unverified.

Evidence also has direction. A check that conclusively fails is relevant evidence that the condition is **unmet**: report the failure as a failure. It does not make the condition Partially verified, which means the supporting evidence covers only part of the condition. For example, one acceptance criterion with passing evidence and a second criterion with no evidence is Partially verified for the pair; a failing runtime check against either criterion is a failed condition, not partial success.

Do not collapse partially verified or unverified conditions into a generic success state.

## Verification perspectives

Use complementary perspectives rather than treating one test-generation source as complete.

### Specification-derived verification

Start from authoritative intent, acceptance criteria, contracts, or externally required behavior.

This perspective is intended to detect:

- required behavior that the implementation omitted entirely;
- incorrect observable outcomes or state transitions;
- missing error, edge, permission, or compatibility behavior that is part of the requirement;
- acceptance conditions that have no evidence.

Where omission risk is material, identify verification intent before implementation or before implementation structure becomes the de facto source of expected behavior.

### Implementation and structural verification

Inspect the implementation and system structure for defects or invariant violations that may not be enumerated in product requirements.

This perspective includes:

- formatting and linting;
- type checking;
- unit and component tests informed by code structure and edge conditions;
- integration tests;
- dependency or architecture checks;
- build/package validation;
- security or policy checks;
- runtime robustness checks.

Neither perspective replaces the other.

## Verification layers

Possible layers include:

- formatting and linting;
- type checking;
- unit and component tests;
- integration tests;
- dependency or architecture checks;
- build/package validation;
- security or policy checks;
- end-to-end or runtime validation;
- screenshots or other UI evidence;
- targeted manual checks when automation is unavailable.

Not every task requires every layer.

## Acceptance-to-evidence mapping

For material behavior, preserve enough linkage that another reviewer or agent can determine which evidence supports each important acceptance condition.

The mechanism should scale with risk. Examples range from a short checklist such as:

```text
AC-01 → unit test X
AC-02 → integration scenario Y
AC-03 → targeted manual runtime check Z
```

to a more formal traceability record for high-impact work.

A formal matrix and requirement identifiers are not mandatory for every task. The requirement is that material omissions and unverified conditions remain visible.

## Agent behavior

Before completion, the agent should:

1. identify the material acceptance conditions and invariants relevant to the change;
2. map each important condition to the strongest practical evidence available;
3. when authoritative requirements exist, ensure material behavior is not tested solely from implementation-derived expectations;
4. run the applicable checks that are available and within delegated scope;
5. investigate failures rather than bypass them;
6. distinguish pre-existing failures from failures introduced by the change when possible;
7. record each material condition as verified, partially verified, or unverified;
8. report checks that could not be run and why;
9. rerun affected verification after any later change that can alter behavior, a protected rule, a specification/acceptance condition, or the verification target itself.

## Completion and residual risk

A task should not be represented as fully verified when a material acceptance condition remains partially verified or unverified.

Where direct verification is unavailable, acceptable next steps may include:

- stronger alternative evidence;
- a narrower claim about what has actually been verified;
- escalation to a project-specific manual or independent check;
- explicit acceptance of the remaining material risk by an authorized human when the project permits it.

Residual-risk acceptance must not be implied from silence.

## Verification can have side effects

A verification command does not receive special authority merely because it is called a test.

If verification would deploy, mutate shared data, invoke a production or paid API, access protected credentials, send external messages, or cause another protected side effect, apply the risk and human-gate policies before executing it.

## Do not optimize for green checks

An agent must not make a check pass by silently weakening the requirement it is meant to protect.

Examples of invalid shortcuts include:

- deleting a failing test that captures intended behavior;
- loosening an architecture rule solely to permit the implementation;
- changing a specification or acceptance criterion after implementation without explicit agreement;
- deriving the expected result from the implementation when an independent authoritative requirement exists and doing so would hide an omission;
- suppressing a meaningful error without addressing its cause;
- changing an eval expectation together with the baseline rule in a way that hides a regression.

## Project verification entry point

Projects should prefer a small number of documented verification entry points, such as a script or task that agents can run reproducibly.

The exact toolchain is project-specific; the requirement for discoverable and repeatable verification is baseline-level.

Verification evidence should identify the relevant project revision and execution conditions well enough that another reviewer can understand what was actually tested.
