# Feature Tasks

> Executable work decomposition derived from the specification and plan. This is a working artifact, not automatically durable project knowledge.
>
> If task authority moves to an issue/work-item system, mark this file historical/reference-only and record the switch. Do not maintain two independently editable task authorities.

## Source artifacts

- Specification: `[path or work item]`
- Plan: `[path or work item, or none]`
- Task authority: `[this file / issue or work-item system (link)]`

## Tasks

| ID | Task | Status | Depends on | Acceptance reference | Owner / stage |
| --- | --- | --- | --- | --- | --- |
| T-01 | [task] | `[Open / In progress / Blocked / Done, or project vocabulary]` | `[none / T-xx]` | `[AC-xx]` | `[owner or increment]` |

The Status column matters when this file is the task authority. When an issue/work-item system owns task status instead, drop the column and treat that system as the only status source.

## Deferred checks

Checks that can only be verified in a later increment. Verification responsibility is transferred, not the requirement itself; an earlier task's completion does not turn a deferred material check into Verified.

| Check | Owning task / gate | Evidence location |
| --- | --- | --- |
| [check] | [task or gate] | [path or system] |

## Completion notes

[What was transferred to the work-item system, archived, or removed when the work finished.]
