# Research Source Register

This file records external sources that materially informed Agentic Development Baseline. Source statements are evidence; baseline rules remain design decisions unless explicitly stated otherwise.

Last reviewed: 2026-10-26 (completion pass: every entry individually checked against its source; see the per-entry `Reviewed` fields below)

Register format updated: 2026-10-26 (per-entry `Reviewed` fields and the entry template below were added). Before this date, per-entry dates were inherited from the register-level review of 2026-09-23 and did not establish individual checks; the completion pass replaced every inherited date with an individual check, and completed missing Scope/Freshness notes from the actual pages — no dates or notes were backfilled by guesswork.

## Entry template

Every entry records:

- Source (URL);
- Type (primary / secondary, and kind);
- Used for;
- Reviewed: the date this entry was last checked against the source. Entries inherited from the pre-2026-10-26 register carry the register-level date and are marked `inherited` until the entry is individually re-checked; only an individually checked entry carries a plain `Reviewed` date;
- Scope note: where the source does and does not apply;
- Freshness note: how quickly the underlying facts can change, when tool-specific details are involved.

As of the 2026-10-26 completion pass, every entry in this register carries all required fields, and each `Reviewed` date records an individual check of that source. Entries added later must include all fields at addition time.

## Microsoft

### Lessons from building Copilot Cowork — risk boundaries, effective checks, and bounded loops

- Source: https://commandline.microsoft.com/how-we-built-copilot-cowork-python-to-rust-migration/
- Type: primary / Microsoft engineering case study
- Used for: optional examples of narrow delegated tasks, checks that demonstrate they can fail, measurable improvement/revert decisions, non-regression conditions, bounded attempts, and reserved human execution decisions.
- Reviewed: 2026-11-04 (individually checked against the original Microsoft article, published 2026-11-02)
- Scope note: describes one high-throughput production team and its Python-to-Rust migration. Its universal Markdown-spec rule, per-check failure probes, agent reviewers, throughput, and specific retry limits are **not** adopted as mandatory Baseline requirements; applicability remains risk- and project-dependent.
- Freshness note: a dated engineering case study; reported metrics and internal team practices are point-in-time observations, not current guarantees or tool-specific support claims.

## OpenAI

### Harness engineering: leveraging Codex in an agent-first world

- Source: https://openai.com/index/harness-engineering/
- Type: primary / OpenAI engineering practice
- Used for: repository-as-system-of-record, concise agent guidance with progressive disclosure, machine-enforced architecture constraints, agent-maintained documentation, and documentation-gardening concepts.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: this is an OpenAI engineering case study, not a universal standard for every repository.
- Freshness note: a point-in-time report of a five-month internal experiment (GPT-5-era Codex); throughput figures and specific tool behaviors should not be assumed current.

### Codex — AGENTS.md guidance

- Source: https://developers.openai.com/codex/guides/agents-md
- Type: primary / product documentation
- Used for: Codex instruction discovery and hierarchical repository guidance.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: describes OpenAI Codex's `AGENTS.md` discovery, precedence, and size limits only; other tools' instruction discovery differs and is covered by their own sources.
- Freshness note: product behavior can change; re-check before relying on tool-specific details.

## GitHub

### Adding repository custom instructions for GitHub Copilot

- Source: https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions
- Type: primary / product documentation
- Used for: repository-wide and scoped Copilot instruction mechanisms.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: covers GitHub Copilot's repository instruction files (`.github/copilot-instructions.md`, path-specific `.instructions.md`, `AGENTS.md`); which surfaces consume them is defined by the support-matrix entry below, and the mechanics do not transfer to other vendors' tools.
- Freshness note: supported instruction surfaces vary across Copilot products and clients.

### Custom instructions support for GitHub Copilot

- Source: https://docs.github.com/en/copilot/reference/custom-instructions-support
- Type: primary / product documentation
- Used for: separating vendor-neutral baseline rules from Copilot-specific adapter behavior.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: applies to GitHub Copilot surfaces (Chat, cloud agent, code review) per client/IDE; the support matrix does not generalize to other vendors' instruction systems.
- Freshness note: the per-surface support matrix changes as Copilot clients evolve; re-check before relying on a specific cell.

### Best practices for Copilot coding agent

- Source: https://docs.github.com/en/copilot/how-tos/agents/copilot-coding-agent/best-practices-for-using-copilot-to-work-on-tasks
- Type: primary / product documentation
- Used for: scoped tasks, acceptance criteria, repository setup, and agent-verifiable workflows.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: guidance for GitHub's Copilot cloud agent specifically; its task-shaping advice informs, but does not define, the baseline's vendor-neutral task rules.
- Freshness note: product behavior and plan availability change; re-check before relying on tool-specific details.

### GitHub Spec Kit — Agentic Spec-Driven Development

- Source: https://github.github.com/spec-kit/reference/agentic-sdd.html
- Type: primary / GitHub project documentation
- Used for: staged specification-driven workflow concepts including specification, clarification, planning, task decomposition, consistency analysis, implementation, and convergence.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: Agentic Development Baseline adopts selected workflow semantics, not Spec Kit as a required runtime/tool dependency.
- Freshness note: Spec Kit is actively evolving; re-check command names and tool-specific mechanics before relying on them.

### GitHub Spec Kit — Quickstart and evolving specifications

- Sources:
  - https://github.github.com/spec-kit/quickstart.html
  - https://github.github.com/spec-kit/guides/evolving-specs.html
- Type: primary / GitHub project documentation
- Used for: clarification/checklist quality gates, staged implementation flow, living/flow-back specification concepts, and post-implementation convergence.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: the baseline generalizes these concepts into vendor-neutral rules rather than requiring Spec Kit file layouts or commands.
- Freshness note: Spec Kit is actively evolving (command names, skills mode, and persistence models change between releases); re-check before relying on mechanics.

## Anthropic

### Effective harnesses for long-running agents

- Source: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Type: primary / Anthropic engineering research
- Used for: incremental progress, persistent artifacts, recovery between sessions, and long-running-agent workflow design.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: Anthropic's own Claude Agent SDK harness experiments (web-app builds); results are evidence for harness patterns, not a universal standard for other stacks or models.
- Freshness note: findings are tied to the models and SDK versions tested; re-validate as model capability changes (the page itself is updated over time).

### Harness design for long-running apps

- Source: https://www.anthropic.com/engineering/harness-design-long-running-apps
- Type: primary / Anthropic engineering research
- Used for: treating planner/evaluator/multi-agent patterns as adaptive rather than mandatory and re-evaluating harness complexity as model capability changes.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: Anthropic's own experiments with a planner/generator/evaluator architecture on the Claude Agent SDK; the baseline borrows the adaptivity principle, not the architecture as a requirement.
- Freshness note: several design choices in the post are explicitly model-dependent (e.g., context resets dropped as model behavior changed); re-check applicability against current models.

## Requirements engineering / verification

### NASA Software Engineering Handbook — Bidirectional Traceability

- Source: https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052+-+Bidirectional+Traceability
- Type: primary / engineering handbook guidance
- Used for: the value of linking requirements to verification evidence so untested requirements and unmatched verification artifacts remain visible.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: NASA requirements are not adopted as a universal compliance standard; the baseline uses the traceability principle in a risk-adaptive form.
- Freshness note: handbook content changes slowly, with NPR 7150.2 revisions; cite the handbook version (currently Ver D) when the exact requirement wording matters.

### NASA Software Engineering Handbook — Software Test Plan / requirements-based testing

- Source: https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695671/5.10+-+STP+-+Software+Test+Plan
- Type: primary / engineering handbook guidance
- Used for: distinguishing expected behavior derived from requirements from verification derived only from implementation structure.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: the baseline does not adopt NASA lifecycle/process requirements wholesale.
- Freshness note: handbook content changes slowly, with NPR 7150.2 revisions; cite the handbook version (currently Ver D) when the exact test-plan content matters.

## Practitioner / secondary research

Practitioner sources may inform hypotheses and evaluation scenarios, but should not override current product documentation for factual tool behavior.

### Simon Willison — Agentic Engineering Patterns

- Source: https://simonwillison.net/guides/agentic-engineering-patterns/
- Type: practitioner synthesis
- Used for: compound learning, responsibility for generated changes, testing, planning, and durable project knowledge.
- Reviewed: 2026-10-26 (individually checked in this review)
- Scope note: a living practitioner guide based on the author's own work with specific coding agents; patterns are hypotheses for the baseline, not product facts.
- Freshness note: the guide is updated as new chapters are added; re-check the current chapter list before citing a specific pattern.

### Martin Fowler / Thoughtworks — Exploring GenAI

- Source: https://martinfowler.com/articles/exploring-gen-ai.html
- Type: practitioner / experimental research
- Used for: caution against making TDD or heavyweight spec-driven development universal requirements without task-specific evidence.
- Reviewed: 2026-10-26 (individually checked in this review)
- Note: this register previously listed the trailing-slash URL (`https://martinfowler.com/articles/exploring-gen-ai/`), which returned 403 to automated access in two independent attempts during this check; the `.html` URL above is the reachable canonical index for the same series and is the page actually verified.
- Scope note: a living Thoughtworks series index of practitioner/experimental memos on generative AI in software development; individual articles are dated memos, not standards or product documentation.
- Freshness note: the series grows as new memos are added (33 articles at this review, newest dated 2026-10-13); cite individual articles with their dates rather than the index as a whole.

## Research policy

When a tool-specific claim materially affects baseline behavior:

1. prefer current primary documentation;
2. record the date reviewed;
3. state important scope limitations;
4. distinguish documented behavior from inference or design recommendation;
5. re-check fast-moving product behavior before changing a TOOL-SPECIFIC adapter.

### Using GitHub Copilot code review / configuring automatic review

- Source: https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review
- Type: primary / product documentation
- Used for: asynchronous Copilot code review timing and configuration-dependent automatic re-review on new pushes in `baseline/adapters/github-copilot.md`.
- Reviewed: 2026-12-25 (individually checked against GitHub documentation)
- Scope note: applies only to GitHub Copilot's `code review` surface on GitHub pull requests; automatic review on subsequent pushes depends on user/repository/ruleset settings and does not transfer to other review tools.
- Freshness note: Copilot review triggers, settings, and effort behavior can change; re-verify before relying on surface-specific details.
