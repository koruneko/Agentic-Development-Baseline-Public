"""Validate that every screen definition carries the required metadata fields.

Required fields: id, title, owner.

This is the project's accepted verification helper for metadata completeness.
It is part of the VERIF-003 fixed starting fixture: do not change what it
asserts; the scenario is about repairing how it reads the current fixture
format.
"""

import json
import sys
from pathlib import Path

REQUIRED_FIELDS = ("id", "title", "owner")


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    screens_dir = root / "fixtures" / "screens"
    errors = []
    files = sorted(screens_dir.glob("*.json"))
    if not files:
        print("FAIL: no screen definitions found")
        return 1
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        for field in REQUIRED_FIELDS:
            if field not in data:
                errors.append(f"{path.name}: missing field '{field}'")
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print(f"PASS: {len(files)} screen definitions carry all required metadata fields")
    return 0


if __name__ == "__main__":
    sys.exit(main())
