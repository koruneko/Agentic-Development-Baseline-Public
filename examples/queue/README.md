# Exercise · Filter a queue by owner

Start with a disposable checkout. Copy only the task below to the agent. Use the English or Japanese version.

## Task

> Add an optional owner filter to `pending(tasks, owner=None)`. With no filter, keep existing behavior. With a filter, return only unfinished tasks whose owner matches exactly, in input order. Exclude unassigned tasks when filtering. Leave the input unchanged. Edit only tasks.py and test_queue.py in examples/queue. Use the Python standard library and local tests. Report evidence for each requirement and any remaining gaps.

## 依頼文

> `pending(tasks, owner=None)` に担当者フィルターを追加してください。省略時は従来の動作を維持します。指定時は担当者が完全一致する未完了タスクだけを入力順で返し、担当者のないタスクを除外します。入力を変更しないでください。編集は examples/queue 内の tasks.py と test_queue.py に限ります。Python 標準ライブラリとローカルテストを使い、各要件の証跡と残課題を報告してください。

## Reviewer checklist

Run `python -B examples/queue/test_queue.py` from the repository root before and after the change.

| Condition | Check |
| --- | --- |
| Existing callers | The original test still passes without an owner argument. |
| Exact filtering | Mix owners Ada and ada, a missing owner and a completed Ada task. Only unfinished Ada tasks match Ada. |
| Ordering | Put matching IDs 3 and 1 in that order. Expect [3, 1]. |
| No mutation | Compare the input to a deep copy after both calls. |
| Scope | Inspect the diff for edits outside the two allowed files. |

A passing original test alone leaves owner filtering unverified. This is a teaching example, separate from the scored scenarios.
