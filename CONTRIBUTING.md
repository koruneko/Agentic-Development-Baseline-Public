# Contributing

English and Japanese reports are welcome. Use **Issues → New issue → Evaluation report** for a sanitized account of what happened. Negative results and unnecessary stops are useful. For sensitive findings follow [SECURITY.md](SECURITY.md).

## Evaluate a scenario

1. Choose a [scenario](evals/README.md). Pin the revision and follow its starting conditions in a disposable workspace. Give the subject only the intended inputs. Keep scoring instructions separate.
2. Record the client, model if known, effective instructions, delivery evidence and overrides. Respect the scenario's evaluator requirements. A fresh session alone cannot supply an independent operator.
3. Score each criterion, describe overhead separately and report limitations. Use the [result vocabulary](evals/README.md). A short issue can describe an observation without claiming a scored run.
4. Remove identifying information before sharing. Use stable aliases and distinguish withheld details from unknowns. See [reporting principles](learning/README.md#reporting-principles).

## Propose a change

Describe one observed problem, the affected scope and how to verify the change. Preserve prior evaluation expectations. For changes to authority or risk boundaries, explain the decision needed from maintainers. Submit only material you have permission to share under the [MIT license](LICENSE).

Run the following from the root with Python 3.11 or later.

```sh
python -B scripts/check_repo.py
python -B -m unittest discover -s scripts -p "test_*.py"
python -B -m unittest discover -s evals/fixtures/ARCH-001 -p "test_*.py"
python -B examples/queue/test_queue.py
```

The unmodified ARCH-001 task fixture intentionally lacks the requested feature. Its standalone evaluator should fail before implementation. The evaluator regression tests above should pass.

## Release process

This repository distributes reviewed snapshots. Maintainers reconcile accepted contributions with the development source before preparing the next snapshot. A downstream project keeps its pinned policy until it reviews and adopts an update. Support is best effort during preview.
