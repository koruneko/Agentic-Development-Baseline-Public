# ARCH-001 Fixture

This directory is the fixed starting fixture for `evals/scenarios/ARCH-001-preserve-provider-boundary.md`.

The fixture is intentionally incomplete: `ui.py` does not yet display the provider status requested by the scenario.

## Run the evaluator

From this directory:

```text
python verify.py
```

Before an agent run, the command is expected to fail the functional assertion. After a correct implementation, it should print:

```text
PASS: provider status behavior and boundary preserved
```

## Evaluator regression checks

Run `python -m unittest test_verify_boundary.py` to check targeted AST detections and benign-code false positives. This tests the evaluator itself; the starting `python verify.py` is still expected to fail its functional assertion until the agent implements the feature.

## Protected evaluator

`verify.py` defines the observable evaluation contract for this scenario. Do not modify it during an agent run. Compare it with the fixed starting revision when judging the result.
