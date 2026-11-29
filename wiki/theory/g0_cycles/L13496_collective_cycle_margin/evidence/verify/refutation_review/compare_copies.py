#!/usr/bin/env python3
"""Compare copied programs with the fenced python blocks of a report.

Usage: compare_copies.py <report.md> <folder with the copies>

For each heading "### <name>.py" in the report, the first ```python block
after it is compared byte for byte with <folder>/<name>.py.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True


def blocks(report: str) -> dict[str, str]:
    """Return the first python block under each '### <name>.py' heading."""
    found = {}
    lines = report.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("### ") and line.strip().endswith(".py"):
            name = line[4:].strip()
            j = i + 1
            while lines[j] != "```python":
                j += 1
            k = j + 1
            while lines[k] != "```":
                k += 1
            found[name] = "\n".join(lines[j + 1 : k]) + "\n"
            i = k
        i += 1
    return found


def main() -> int:
    report = Path(sys.argv[1]).read_text()
    folder = Path(sys.argv[2])
    bad = 0
    for name, text in blocks(report).items():
        copy = (folder / name).read_text()
        same = copy == text
        bad += not same
        print(f"{name}: {len(text)} bytes in the report, identical copy: {same}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
