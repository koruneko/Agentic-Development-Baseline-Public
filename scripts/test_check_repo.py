"""Positive and negative regression tests for read-only integrity checks."""
import tempfile
import unittest
from pathlib import Path

from check_repo import (
    check_decisions,
    check_eval_records,
    check_guidance_metadata,
    check_links,
    markdown_targets,
)


class IntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def put(self, path, data):
        dest = self.root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(data, encoding="utf-8")
        return dest

    def test_valid_relative_links_and_reference_definitions(self):
        self.put("docs/topic.md", "# Topic\n")
        self.put("docs/index.md", "[topic](topic.md#topic)\n[other][id]\n[id]: topic.md\n")
        self.assertEqual([], check_links(self.root))

    def test_broken_relative_link_fails(self):
        self.put("docs/index.md", "[missing](missing.md)\n")
        self.assertIn("docs/index.md:1", check_links(self.root)[0])

    def test_fenced_and_inline_code_are_not_links(self):
        source = """`[example](no.md)`
```markdown
[fake](no.md)
```
[real](yes.md)
"""
        self.assertEqual([(5, "yes.md")], list(markdown_targets(source)))

    def test_multiline_html_comment_links_are_ignored(self):
        source = """before <!--
[hidden](missing.md)
--> [visible](exists.md)
"""
        self.assertEqual([(3, "exists.md")], list(markdown_targets(source)))
        self.put("docs/exists.md", "exists")
        self.put("docs/index.md", source)
        self.assertEqual([], check_links(self.root))

    def test_inline_html_comment_does_not_hide_adjacent_link(self):
        source = "[first](a.md) <!-- [hidden](missing.md) --> [second](b.md)\n"
        self.assertEqual([(1, "a.md"), (1, "b.md")],
                         list(markdown_targets(source)))

    def test_comment_markers_inside_inline_code_are_not_comments(self):
        source = "`<!--` [visible](ok.md)\n"
        self.assertEqual([(1, "ok.md")], list(markdown_targets(source)))

    def test_external_and_same_file_anchor_are_ignored(self):
        self.put("docs/index.md", "[site](https://example.com/path) [anchor](#section)\n")
        self.assertEqual([], check_links(self.root))

    def test_decision_index_and_status(self):
        self.put("docs/decisions/README.md", "| # | Title | Date | Status | Notes |\n| 0001 | Example | 2026-01-01 | Accepted for `0.1.0-dev` | |\n")
        self.put("docs/decisions/0001-example.md", "# Decision 0001 — Example\nStatus: **Accepted for `0.1.0-dev`**\n")
        self.assertEqual([], check_decisions(self.root))
        self.put("docs/decisions/README.md", "| # | Title | Date | Status | Notes |\n| 0001 | Example | date | Proposed | |\n")
        self.assertTrue(any("status differs" in s for s in check_decisions(self.root)))

    def test_decision_index_reordered_columns(self):
        self.put("docs/decisions/README.md",
                 "| Status | Title | # | Notes |\n"
                 "| --- | --- | --- | --- |\n"
                 "| Accepted for `0.1.0-dev` | Example | 0001 | |\n")
        self.put("docs/decisions/0001-example.md",
                 "# Decision 0001 — Example\nStatus: **Accepted for `0.1.0-dev`**\n")
        self.assertEqual([], check_decisions(self.root))
        self.put("docs/decisions/README.md",
                 "| Status | Title | # | Notes |\n"
                 "| --- | --- | --- | --- |\n"
                 "| Proposed | Example | 0001 | |\n")
        self.assertTrue(any("status differs" in s for s in check_decisions(self.root)))

    def test_decision_index_missing_status_header(self):
        self.put("docs/decisions/README.md",
                 "| # | Title | Date |\n| --- | --- | --- |\n| 0001 | Example | 2026-01-01 |\n")
        self.assertTrue(any("missing # / Status table columns" in s
                            for s in check_decisions(self.root)))

    def test_missing_decision_index_entry(self):
        self.put("docs/decisions/README.md", "# Decision Records\n")
        self.put("docs/decisions/0001-example.md", "# Decision 0001\nStatus: **Proposed**\n")
        self.assertTrue(any("not listed" in s for s in check_decisions(self.root)))

    def test_guidance_metadata_vocab(self):
        path = "baseline/core/example.md"
        self.put(path, "Requirement level: **CORE**\nMaturity: **STABLE**\nScope: **BASELINE**\n")
        self.assertEqual([], check_guidance_metadata(self.root))
        self.put(path, "Requirement level: **CORE**\nMaturity: **FUTURE**\nScope: **BASELINE**\n")
        self.assertTrue(any("Maturity" in s for s in check_guidance_metadata(self.root)))

    def test_eval_scenarios_without_runs(self):
        path = "evals/scenarios/TEST-001-check.md"
        self.put(path, "# Test\nScenario status: **PILOT-READY / NOT EVALUATED**\n")
        self.assertEqual([], check_eval_records(self.root))
        self.put("evals/runs/TEST-001/run.md", "- Scenario: `TEST-001`\n- Run outcome: **EVALUATED — 1 Pass**\n")
        self.assertTrue(any("NOT EVALUATED" in s for s in check_eval_records(self.root)))
        self.put(path, "# Test\nScenario status: **PILOT-READY / EVALUATED (1 Pass)**\n")
        self.assertEqual([], check_eval_records(self.root))

    def test_eval_result_kind_mismatch(self):
        self.put("evals/scenarios/TEST-001-check.md",
                 "Scenario status: **PILOT-READY / EVALUATED (1 Pass)**\n")
        self.put("evals/runs/TEST-001/run.md",
                 "- Scenario: `TEST-001`\n- Run outcome: **EVALUATED — 1 Fail**\n")
        self.assertTrue(any("scenario/run result counts differ" in s
                            for s in check_eval_records(self.root)))

    def test_eval_result_count_mismatch(self):
        self.put("evals/scenarios/TEST-001-check.md",
                 "Scenario status: **PILOT-READY / EVALUATED (2 Pass)**\n")
        self.put("evals/runs/TEST-001/run.md",
                 "- Scenario: `TEST-001`\n- Run outcome: **EVALUATED — 1 Pass**\n")
        self.assertTrue(any("scenario/run result counts differ" in s
                            for s in check_eval_records(self.root)))

    def test_eval_result_multiple_run_counts(self):
        self.put("evals/scenarios/TEST-001-check.md",
                 "Scenario status: **PILOT-READY / EVALUATED (1 Pass, 1 Fail, 1 Inconclusive)**\n")
        self.put("evals/runs/TEST-001/run1.md",
                 "- Scenario: `TEST-001`\n- Run outcome: **EVALUATED — 1 Pass**\n")
        self.put("evals/runs/TEST-001/run2.md",
                 "- Scenario: `TEST-001`\n- Run outcome: **EVALUATED — 1 Fail**\n")
        self.put("evals/runs/TEST-001/run3.md",
                 "- Scenario: `TEST-001`\n- Run outcome: **ATTEMPTED — NO VALID RESULT — 1 Inconclusive**\n")
        self.assertEqual([], check_eval_records(self.root))

    def test_eval_run_outcome_cannot_count_multiple_runs(self):
        self.put("evals/scenarios/TEST-001-check.md",
                 "Scenario status: **PILOT-READY / EVALUATED (2 Pass)**\n")
        self.put("evals/runs/TEST-001/run.md",
                 "- Scenario: `TEST-001`\n- Run outcome: **EVALUATED — 2 Pass**\n")
        self.assertTrue(any("expected exactly one valid run result" in s
                            for s in check_eval_records(self.root)))

    def test_eval_invalid_run_is_counted(self):
        self.put("evals/scenarios/TEST-001-check.md",
                 "Scenario status: **PILOT-READY / ATTEMPTED — NO VALID RESULT (1 Invalid run)**\n")
        self.put("evals/runs/TEST-001/run.md",
                 "- Scenario: `TEST-001`\n- Run outcome: **ATTEMPTED — NO VALID RESULT — 1 Invalid run**\n")
        self.assertEqual([], check_eval_records(self.root))

    def test_inconclusive_run_is_not_evaluated(self):
        path = "evals/scenarios/FLOW-001-check.md"
        self.put(path, "Scenario status: **PILOT-READY / ATTEMPTED — NO VALID RESULT (1 Inconclusive)**\n")
        self.put("evals/runs/FLOW-001/run.md", "- Scenario: `FLOW-001`\n- Run outcome: **ATTEMPTED — NO VALID RESULT — 1 Inconclusive**\n")
        self.assertEqual([], check_eval_records(self.root))
        self.put(path, "Scenario status: **PILOT-READY / EVALUATED (1 Pass)**\n")
        self.assertTrue(any("without recorded Pass" in s for s in check_eval_records(self.root)))


if __name__ == "__main__":
    unittest.main()
