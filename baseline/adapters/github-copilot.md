# GitHub Copilot Adapter

Requirement level: **RECOMMENDED**
Maturity: **STABLE**
Scope: **TOOL-SPECIFIC**
Last reviewed: 2026-09-17

Maturity note: **STABLE** here covers the ownership and delivery-separation principles in this adapter. Statements about current Copilot product behavior are as of the Last reviewed date and must be re-verified before relying on them. Exception: the `code review` timing and configuration-dependent re-review statement below was individually reviewed on 2026-12-25 (see `docs/research/sources.md`); the rest of the file was not re-verified on that date.

This adapter contains GitHub Copilot-specific delivery guidance only. Vendor-neutral principles remain owned by `baseline/core/` and the downstream project's normative documents.

## Source of truth versus delivery surface

The location that **owns** a rule and the mechanism used to **deliver** that rule to Copilot are not necessarily the same thing.

A project should keep one authoritative copy of its vendor-neutral rule while allowing an adapter to reference, generate, or minimally project that rule into a Copilot-specific instruction surface when the selected Copilot surface would otherwise not receive it.

Do not treat `AGENTS.md` support on one Copilot surface as proof that every Copilot surface will load the same instructions.

## Instruction surfaces

GitHub Copilot supports multiple instruction mechanisms whose availability can vary by product surface. This adapter intentionally does not publish a per-surface support matrix: surface support changes faster than this baseline's review cadence, and a stale matrix would be worse than none. Record the surfaces verified at adoption time in the project's adoption record instead.

For projects using Copilot:

- use the shared project `AGENTS.md` for durable cross-agent repository guidance where the selected surface supports it;
- use `.github/copilot-instructions.md` when repository-wide Copilot delivery is needed for that surface, including a minimal projection or pointer to vendor-neutral project rules when necessary;
- use path-specific instruction files when rules genuinely apply only to a subset of files and the selected surface supports them;
- keep reusable task workflows or prompts separate from standing architecture rules;
- verify current support for the exact Copilot client/surface in use before relying on an instruction mechanism;
- during baseline adoption, record which instruction surfaces are expected to apply and verify that the intended project rules actually reach the selected surface.

## Avoid authority duplication

Do not independently maintain two authoritative copies of the same rule.

If a Copilot-specific file must repeat shared guidance for delivery, make the ownership relationship explicit and prefer generated, referenced, or intentionally minimal projection over a second independently edited policy set.

## Product variance

Behavior can differ across IDE chat, coding agent, CLI, code review, and other Copilot surfaces. When an issue reproduces only on one surface, classify it as tool-specific until evidence shows it generalizes.

On asynchronous review surfaces such as `code review`, review feedback takes time to arrive and whether subsequent pushes trigger an automatic re-review depends on user, repository, or ruleset configuration. Do not treat "zero review threads at check time" as proof of completion: confirm whether a review run has completed for the latest `head` commit (treat unverifiable completion as unverified), and keep review-run completion distinct from resolving or addressing review findings.

Learning reports for Copilot should record the client/surface and version when known, not merely `GitHub Copilot` as a single undifferentiated agent.

## Adoption check

Before a Copilot pilot run, record:

- the Copilot surface being used;
- the instruction mechanisms expected to be active;
- the baseline/project revision;
- any Copilot-specific projection or override;
- available evidence that the intended rules were loaded or surfaced.

If instruction delivery cannot be confirmed, record it as unknown rather than assuming a later behavior is an instruction-interpretation failure.

## Source

See `docs/research/sources.md` for the current GitHub documentation used by this adapter.
