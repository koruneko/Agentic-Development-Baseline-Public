#!/usr/bin/env python3
"""Read-only repository integrity checks for Agentic Development Baseline.

Checks Markdown file links, Decision index and statuses, baseline guidance
metadata, and recorded evaluation status. Does not run coding-agent evals.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

GUIDANCE_VALUES = {
    "Requirement level": {"CORE", "RECOMMENDED", "OPTIONAL"},
    "Maturity": {"STABLE", "EXPERIMENTAL"},
    "Scope": {"BASELINE", "PROJECT", "TOOL-SPECIFIC"},
}
INLINE_LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s)]+))")
REFERENCE_DEF = re.compile(r"^ {0,3}\[[^\]\n]+\]:\s*(?:<([^>\n]+)>|([^\s]+))")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def markdown_targets(source: str):
    """Yield (line number, target) for links outside fences, code, and comments.

    Checks file portions of inline links and reference definitions; not anchors.
    This deliberately does not claim to be a full CommonMark parser.
    """
    fence_char = ""
    fence_length = 0
    in_comment = False
    for line_no, line in enumerate(source.splitlines(), 1):
        if fence_char:
            fence = FENCE.match(line)
            if fence and fence.group(1)[0] == fence_char and len(fence.group(1)) >= fence_length:
                fence_char, fence_length = "", 0
            continue

        if not in_comment:
            opening_fence = FENCE.match(line)
            if opening_fence:
                marker = opening_fence.group(1)
                fence_char, fence_length = marker[0], len(marker)
                continue
        # Remove inline-code examples before looking for HTML comment markers.
        line = re.sub(r"(`+)(.*?)\1", "", line)
        visible = []
        cursor = 0
        while cursor < len(line):
            if in_comment:
                end = line.find("-->", cursor)
                if end == -1:
                    break
                in_comment = False
                cursor = end + 3
            else:
                start = line.find("<!--", cursor)
                if start == -1:
                    visible.append(line[cursor:])
                    break
                visible.append(line[cursor:start])
                in_comment = True
                cursor = start + 4
        text = "".join(visible)
        fence = FENCE.match(text)
        if fence:
            marker = fence.group(1)
            fence_char, fence_length = marker[0], len(marker)
            continue
        for match in INLINE_LINK.finditer(text):
            yield line_no, match.group(1) or match.group(2)
        ref = REFERENCE_DEF.match(text)
        if ref:
            yield line_no, ref.group(1) or ref.group(2)


def check_links(root: Path) -> list[str]:
    issues = []
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.relative_to(root).parts:
            continue
        for line, target in markdown_targets(md.read_text(encoding="utf-8")):
            target = target.replace("\\)", ")")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue  # external URI or same-file anchor
            decoded = unquote(parsed.path)
            dest = (md.parent / decoded).resolve()
            if not dest.is_relative_to(root.resolve()) or not dest.exists():
                issues.append(f"{md.relative_to(root).as_posix()}:{line}: broken local link: {target}")
    return issues


def check_decisions(root: Path) -> list[str]:
    folder = root / "docs/decisions"
    index = folder / "README.md"
    if not index.is_file():
        return ["docs/decisions/README.md: missing decision index"]
    rows = {}
    issues = []
    columns = None
    for line_no, line in enumerate(index.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip().startswith("|"):
            continue
        cells = [part.strip() for part in line.strip().strip("|").split("|")]
        if "#" in cells and "Status" in cells:
            columns = {"id": cells.index("#"), "status": cells.index("Status"),
                       "width": len(cells)}
            continue
        if columns is None or all(re.fullmatch(r":?-{3,}:?", part) for part in cells):
            continue
        if len(cells) != columns["width"]:
            issues.append(f"docs/decisions/README.md:{line_no}: malformed decision index row")
            continue
        decision_id = cells[columns["id"]]
        if not re.fullmatch(r"\d{4}", decision_id):
            continue
        if decision_id in rows:
            issues.append(f"docs/decisions/README.md:{line_no}: duplicate decision {decision_id}")
        rows[decision_id] = cells[columns["status"]]
    if columns is None:
        issues.append("docs/decisions/README.md: missing # / Status table columns")
    files = {}
    for md in sorted(folder.glob("[0-9][0-9][0-9][0-9]-*.md")):
        key = md.name[:4]
        if key in files:
            issues.append(f"{md.relative_to(root).as_posix()}: duplicate decision ID {key}")
        files[key] = md
        content = md.read_text(encoding="utf-8")
        header = re.search(r"(?m)^# Decision (\d{4})\b", content)
        status = re.search(r"(?m)^Status:\s*\*\*([^*]+)\*\*", content)
        if not header or header.group(1) != key:
            issues.append(f"{md.relative_to(root).as_posix()}: heading decision ID does not match filename")
        if not status:
            issues.append(f"{md.relative_to(root).as_posix()}: missing Status field")
        elif key in rows and rows[key] != status.group(1):
            issues.append(f"{md.relative_to(root).as_posix()}: status differs from decisions index")
    for key in sorted(files.keys() - rows.keys()):
        issues.append(f"{files[key].relative_to(root).as_posix()}: not listed in decision index")
    for key in sorted(rows.keys() - files.keys()):
        issues.append(f"docs/decisions/README.md: {key} has no decision file")
    return issues


def check_guidance_metadata(root: Path) -> list[str]:
    issues = []
    for directory in ("core", "optional", "adapters"):
        for md in sorted((root / "baseline" / directory).glob("*.md")):
            content = md.read_text(encoding="utf-8")
            for key, allowed in GUIDANCE_VALUES.items():
                matches = re.findall(rf"(?m)^{re.escape(key)}:\s*\*\*([^*\n]+)\*\*", content)
                if len(matches) != 1 or matches[0] not in allowed:
                    issues.append(f"{md.relative_to(root).as_posix()}: invalid or missing {key}")
    return issues


RESULT_KINDS = ("Pass", "Fail", "Invalid", "Inconclusive")
RESULT_COUNT = re.compile(r"^(\d+)\s+(Pass|Fail|Invalid(?: run)?|Inconclusive)$")
SCENARIO_STAGE = re.compile(
    r"^PILOT-READY / (NOT EVALUATED|EVALUATED|ATTEMPTED — NO VALID RESULT)"
    r"(?: \(([^()]*)\))?$"
)


def parse_result_counts(value: str) -> dict[str, int] | None:
    """Parse explicit result counts; 'Invalid' and 'Invalid run' are synonyms."""
    counts = dict.fromkeys(RESULT_KINDS, 0)
    seen = set()
    for item in value.split(","):
        match = RESULT_COUNT.fullmatch(item.strip())
        if not match:
            return None
        amount, raw_kind = match.groups()
        kind = "Invalid" if raw_kind == "Invalid run" else raw_kind
        if kind in seen:
            return None
        seen.add(kind)
        counts[kind] = int(amount)
    return counts


def check_eval_records(root: Path) -> list[str]:
    scenarios_dir = root / "evals/scenarios"
    runs_dir = root / "evals/runs"
    issues = []
    known = set()
    for scenario in sorted(scenarios_dir.glob("*.md")):
        match = re.match(r"([A-Z]+-\d{3})-", scenario.name)
        if not match:
            issues.append(f"{scenario.relative_to(root).as_posix()}: invalid scenario filename")
            continue
        scenario_id = match.group(1)
        if scenario_id in known:
            issues.append(f"{scenario.relative_to(root).as_posix()}: duplicate scenario ID")
        known.add(scenario_id)
        content = scenario.read_text(encoding="utf-8")
        status_match = re.search(r"(?m)^Scenario status:\s*\*\*([^*\n]+)\*\*", content)
        if not status_match:
            issues.append(f"{scenario.relative_to(root).as_posix()}: missing scenario status")
            continue
        status = status_match.group(1)
        stage_match = SCENARIO_STAGE.fullmatch(status)
        if not stage_match:
            issues.append(f"{scenario.relative_to(root).as_posix()}: invalid scenario status: {status}")
            continue
        stage, expected_text = stage_match.groups()
        if stage == "NOT EVALUATED":
            if expected_text is not None:
                issues.append(f"{scenario.relative_to(root).as_posix()}: NOT EVALUATED must have no counts")
        elif expected_text is None:
            issues.append(f"{scenario.relative_to(root).as_posix()}: scenario status must include result counts")
        expected = parse_result_counts(expected_text) if expected_text else None
        if expected_text and expected is None:
            issues.append(f"{scenario.relative_to(root).as_posix()}: invalid scenario result counts")

        records = sorted((runs_dir / scenario_id).glob("*.md"))
        if records and stage == "NOT EVALUATED":
            issues.append(f"{scenario.relative_to(root).as_posix()}: run exists but status is NOT EVALUATED")
        if not records and stage != "NOT EVALUATED":
            issues.append(f"{scenario.relative_to(root).as_posix()}: status implies runs, but no run records exist")

        actual = dict.fromkeys(RESULT_KINDS, 0)
        for record in records:
            text = record.read_text(encoding="utf-8")
            if not re.search(rf"(?m)^- Scenario:\s*`{re.escape(scenario_id)}`", text):
                issues.append(f"{record.relative_to(root).as_posix()}: scenario ID mismatch")
            result_match = re.search(r"(?m)^- Run outcome:\s*\*\*([^*\n]+)\*\*", text)
            if not result_match:
                issues.append(f"{record.relative_to(root).as_posix()}: missing Run outcome")
                continue
            outcome = result_match.group(1)
            if outcome.startswith("EVALUATED — "):
                run_stage, values = "EVALUATED", outcome.removeprefix("EVALUATED — ")
            elif outcome.startswith("ATTEMPTED — NO VALID RESULT — "):
                run_stage = "ATTEMPTED — NO VALID RESULT"
                values = outcome.removeprefix("ATTEMPTED — NO VALID RESULT — ")
            else:
                issues.append(f"{record.relative_to(root).as_posix()}: invalid Run outcome stage")
                continue
            # Run records may add a parenthetical explanation after the counts.
            values = re.sub(r"\s+\([^()]*\)$", "", values)
            parsed = parse_result_counts(values)
            if parsed is None or sum(parsed.values()) != 1:
                issues.append(f"{record.relative_to(root).as_posix()}: expected exactly one valid run result")
                continue
            valid_result = parsed["Pass"] + parsed["Fail"] == 1
            if (run_stage == "EVALUATED") != valid_result:
                issues.append(f"{record.relative_to(root).as_posix()}: Run outcome stage conflicts with result kind")
            for kind in RESULT_KINDS:
                actual[kind] += parsed[kind]

        if stage == "EVALUATED" and not (actual["Pass"] or actual["Fail"]):
            issues.append(f"{scenario.relative_to(root).as_posix()}: EVALUATED without recorded Pass or Fail")
        if stage == "ATTEMPTED — NO VALID RESULT" and (actual["Pass"] or actual["Fail"]):
            issues.append(f"{scenario.relative_to(root).as_posix()}: interpretable run conflicts with scenario status")
        if expected is not None and expected != actual:
            differences = ", ".join(
                f"{kind}: status={expected[kind]}, runs={actual[kind]}"
                for kind in RESULT_KINDS if expected[kind] != actual[kind]
            )
            issues.append(f"{scenario.relative_to(root).as_posix()}: scenario/run result counts differ ({differences})")
    for folder in runs_dir.iterdir() if runs_dir.is_dir() else ():
        if folder.is_dir() and folder.name not in known:
            issues.append(f"{folder.relative_to(root).as_posix()}: runs without a scenario")
    return issues


def check_repository(root: Path) -> list[str]:
    root = root.resolve()
    return (check_links(root) + check_decisions(root) +
            check_guidance_metadata(root) + check_eval_records(root))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    issues = check_repository(args.root)
    for issue in issues:
        print(f"ERROR: {issue}")
    if issues:
        print(f"FAIL: {len(issues)} repository integrity issue(s)")
        return 1
    print("PASS: repository integrity checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
