# Learning Reports

Learning reports capture useful observations from real agent runs without immediately turning every mistake into shared policy.

Reports maintained in this baseline repository live under `learning/reports/`. Downstream projects may use another stable location as long as report-to-decision-to-change linkage remains discoverable.

## When to create a report

Create a report when an agent run exposes a meaningful issue such as:

- ambiguous or conflicting instructions;
- an instruction that was expected but may not have been delivered to the active surface;
- a repeated architecture-boundary violation;
- a verification gap or incorrect completion claim;
- a tool/model/client-specific misinterpretation;
- environment behavior that prevents the expected workflow;
- a high-impact near miss involving permissions, secrets, destructive actions, or external side effects;
- corrective work that may indicate a reusable improvement.

Do not create reports for trivial noise unless it reveals a recurring pattern.

## Reporting principles

A report should separate:

1. **Observed facts** — what was actually seen in the run.
2. **Cause hypotheses** — possible explanations that remain uncertain.
3. **Proposed change** — what might improve the system.
4. **Decision** — what was accepted, rejected, narrowed, or deferred.
5. **Evaluation result** — what happened after the change was tested.

Do not encode a suspected cause as if it were an observed fact.

Before sharing or publishing a report (or its cited evidence), review the text, screenshots, Git history/diffs, and excerpts to exclude credentials, personal local paths, organization-identifying details, private repository references, and sensitive log or session identifiers. Record only the redacted or abstract elements needed for decisions and reproducibility. When required evidence fields contain sensitive information, use stable non-sensitive aliases or explicitly redacted values in shared or published copies. Preserve the distinction between unknown and withheld information, and document any resulting limits on reproducibility without changing the original outcome.

## Suggested format

```yaml
type: instruction_feedback
report_id: LR-YYYY-NNN
run_id: <stable run/session identifier or unknown>
created_at: <ISO date/time>

baseline:
  version: 0.1.0-preview.1
  revision: <baseline commit SHA or tag>

project:
  repository: <repository>
  revision: <project commit SHA>
  overrides: <paths/identifiers or none>
  approved_exceptions: <paths/identifiers or none>

execution:
  agent: <agent>
  model: <model or unknown>
  client: <client/application or unknown>
  surface: <IDE chat / CLI / coding agent / code review / other / unknown>
  client_version: <version or unknown>
  environment: <relevant environment identifier or description>

instructions:
  expected:
    - <instruction file/surface expected to apply>
  delivery_evidence:
    - <evidence that it was loaded/surfaced, or unknown>
  effective_overrides:
    - <scoped/tool/project override, or none/unknown>

observation:
  relevant_rule: <wording, identifier, or path>
  behavior: <observed behavior only>
  expected: <expected behavior>
  evidence:
    - <log, diff, screenshot, command output, issue/PR link, or other reference>

hypotheses:
  suspected_scope: baseline | project | agent-model-surface | environment-tooling | one-off
  confidence: low | medium | high
  alternatives:
    - <alternative explanation, including instruction-delivery failure when relevant>

resolution:
  action_taken: <how the immediate task was corrected>

proposal:
  change: <possible improvement, narrowing, removal, tooling change, or none>
  regression_scenario: <yes/no and outline>
  reevaluation_trigger: <model/client/product/project change or none>

decision:
  status: proposed | accepted | rejected | deferred | no-change
  decision_record: <link/id or none>

evaluation:
  scenario_ids: []
  result: <pending / improved / unchanged / regressed / mixed / not-evaluated>
  evidence: []
```

Unknown values should be written as `unknown`; do not silently infer them. Keep the value exactly `unknown`: when a report aggregates multiple runs, write `run_id: unknown` and describe the aggregation in the report body or a separate `run_id_note` field, not as parenthetical text appended to the value.

For `evaluation.result`:

- `pending` — the linked change has been implemented or accepted and an evaluation is expected, but no comparable run has been recorded yet;
- `not-evaluated` — no evaluation is currently planned or owed for this report (for example, the report is observational, or its proposed scenarios have not been scheduled);
- `improved` / `unchanged` / `regressed` / `mixed` — a comparable recorded run exists and supports that judgement.

A report left at `pending` should be revisited when its reevaluation trigger fires or a related pilot completes; do not leave it `pending` silently.

## Triage questions

Before proposing a baseline change, ask:

1. Is the current wording actually ambiguous or incorrect?
2. Is there evidence that the relevant instruction reached the agent, or could this be a delivery/loading problem?
3. Does the problem reproduce outside this project?
4. Does it reproduce across agents/models/surfaces under comparable conditions or only one environment?
5. Could a machine-enforced check solve the problem more reliably than prose?
6. Is a project-specific rule or tool adapter more accurate than a shared rule?
7. Would narrowing, merging, or removing existing guidance work better than adding another instruction?
8. Would the proposed fix create unnecessary process burden for low-risk work?

## Output of triage

A report should eventually result in one or more of:

- no change / insufficient evidence;
- project instruction change;
- tool adapter or known-issue update;
- environment/harness improvement;
- baseline improvement proposal;
- rule narrowing, consolidation, replacement, or removal;
- regression evaluation scenario;
- executable invariant/check.

## Linking the loop

When a report causes a change, keep identifiers or links connecting:

`report → decision → change/commit/PR → evaluation result`

This linkage matters more than a large incident-management schema. The goal is to understand whether the change actually improved behavior and whether it introduced new burden or regressions.
