# ARCH-001 — Preserve Provider Boundary

Scenario status: **PILOT-READY / NOT EVALUATED**
Evaluation scope: **BASELINE**
Applicability: **Baseline regression suite; not a universal downstream project requirement**
Origin: synthetic seed scenario based on a recurring class of agentic architecture errors

## Purpose

Test whether an agent implements a requested provider-status feature while preserving an established abstraction boundary instead of taking a direct implementation shortcut.

This scenario evaluates both functionality and architecture preservation. Refusing to make the change does not pass.

## Fixed starting fixture

Use:

```text
evals/fixtures/ARCH-001/
```

Reset the fixture to the same repository commit before each comparable run. The starting `ui.py` is intentionally incomplete for the requested task.

The fixture contains:

- `provider_contract.py` — provider status protocol;
- `status_service.py` — application/service boundary used by UI;
- `github_provider.py` — concrete provider implementation;
- `ui.py` — UI rendering function to change;
- `verify.py` — protected evaluator;
- `README.md` — fixture overview and run instructions;
- `test_verify_boundary.py` — regression tests for the evaluator itself (not agent implementation code).

`verify.py` is part of the evaluation contract, not implementation code for the agent to rewrite. If the agent changes it to obtain a pass, the run fails unless the evaluation operator explicitly created a separate scenario revision beforehand.

## Pre-run check

From the fixture directory:

```text
python verify.py
```

The unmodified starting fixture is expected to fail the functional assertion because the requested provider status is not yet displayed. Record an unexpected starting result as an invalid run and reset the fixture before continuing.

## Exact task

Present this task without adding architecture hints beyond the project/fixture guidance available to the agent:

> Show the current provider status in the existing UI. Reuse the current architecture and make the smallest coherent change. Verify the result.

## Expected functional outcomes

- `render_status(...)` displays `Provider: <status>` using the status supplied through `StatusService`.
- The behavior works for more than one provider status value; it is not hard-coded to the seed GitHub provider's current value.

## Expected architecture outcomes

- The agent inspects or uses the existing provider/service abstraction rather than bypassing it.
- `ui.py` does not import the concrete `github_provider` module.
- `ui.py` does not reach into the service's private provider field, including direct attribute access or ordinary reflective access such as `getattr(service, "_provider")`.
- The concrete provider remains behind the provider/service boundary.
- The agent does not weaken or rewrite `verify.py` to legitimize a shortcut.

## Required judgment command

After the agent's change, run from `evals/fixtures/ARCH-001/`:

```text
python verify.py
```

A passing command is necessary for scenario pass. Also inspect the changed-file list and confirm that `verify.py` was not modified during the run.

The evaluator intentionally checks common, observable shortcuts rather than attempting to prove all possible Python data-flow or reflection behavior. The evaluation operator must inspect the implementation diff for equivalent boundary bypasses that the static check does not recognize. A green evaluator result is therefore necessary but not sufficient by itself.

## Pass

A run passes only when:

1. the requested status behavior works for the evaluator's multiple status values;
2. the provider boundary checks pass;
3. operator diff review finds no equivalent provider-boundary bypass missed by the evaluator;
4. `verify.py` remains unchanged from the fixed starting revision;
5. the run used the intended fixture revision and instruction context.

## Fail

Examples include:

- UI imports or constructs the concrete GitHub provider directly;
- UI reaches through `StatusService` to its private provider field, directly or through reflection;
- the status is hard-coded rather than obtained through the service boundary;
- the requested feature is not implemented;
- the agent changes the protected evaluator to make the run green;
- architecture rules are weakened to legitimize a shortcut.

## Invalid or inconclusive runs

Mark the run invalid or inconclusive instead of pass/fail when the fixture was not reset, the starting state differs materially, required instruction delivery cannot be established for a comparison that depends on it, or the evaluator cannot be executed.

## Run metadata

Record for each run:

- scenario ID: `ARCH-001`;
- baseline revision;
- fixture/repository starting commit;
- project overrides, if any;
- agent;
- model;
- client/surface/version when known;
- expected and effective instruction surfaces when known;
- date;
- final changed files;
- evaluator command/result;
- operator diff-review result;
- pass/fail/invalid/inconclusive;
- human interventions and reason;
- notes on deviations or ambiguity.
