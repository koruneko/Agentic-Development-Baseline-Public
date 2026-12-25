# Codex Adapter

Requirement level: **RECOMMENDED**
Maturity: **STABLE**
Scope: **TOOL-SPECIFIC**
Last reviewed: 2026-09-17

Maturity note: **STABLE** here covers the ownership and delivery-separation principles in this adapter. Statements about current Codex product behavior are as of the Last reviewed date and must be re-verified before relying on them.

This adapter contains Codex-specific delivery guidance only. Vendor-neutral principles belong in `baseline/core/` and downstream project policy.

## Instruction discovery

Codex supports repository guidance through `AGENTS.md` files, including hierarchical/scoped guidance as documented by OpenAI.

Project templates should therefore keep the root `AGENTS.md` concise and use deeper scoped guidance only when a subtree genuinely needs different rules. Conciseness must not omit the minimum locally effective rules required by the adoption contract (see `docs/adoption.md`); prefer referencing scoped documents over dropping required rules.

When diagnosing unexpected instruction behavior, record which guidance sources were actually in effect — including any guidance loaded from outside the repository — rather than assuming the repository files were the only input.

Instruction ownership and instruction delivery are distinct. A vendor-neutral project rule remains project-owned even when Codex-specific discovery behavior determines where a reference or scoped copy must be placed.

## Baseline mapping

For Codex projects:

- put durable repository-wide agent guidance in the root `AGENTS.md`;
- keep architecture detail in `ARCHITECTURE.md` or linked project documents rather than duplicating it into `AGENTS.md`;
- use scoped/deeper `AGENTS.md` files only where local rules differ materially;
- keep project verification commands discoverable from repository guidance;
- record the expected instruction hierarchy during baseline adoption;
- confirm the working directory and applicable instruction chain when diagnosing an apparent instruction failure;
- update this adapter when current Codex behavior or instruction-loading semantics change.

## Instruction-delivery evidence

When a learning report claims that Codex misunderstood a rule, first distinguish that from the rule not being discovered for the working directory or being overridden by more specific guidance.

Record when known:

- Codex client/surface and version;
- working directory or relevant project root;
- applicable root and scoped `AGENTS.md` files;
- baseline/project revision;
- relevant overrides.

Unknown delivery state should remain explicit rather than being converted into a wording defect.

## Do not encode here

Do not duplicate vendor-neutral rules such as “verify changes” or “preserve architecture invariants” here unless Codex requires a special delivery or execution detail.

## Source

See `docs/research/sources.md` for the current OpenAI documentation used by this adapter.
