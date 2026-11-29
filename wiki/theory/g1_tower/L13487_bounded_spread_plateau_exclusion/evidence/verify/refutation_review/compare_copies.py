#!/usr/bin/env python3
"""Compare the grader's copies of the reviewer's programs with report.md.

Each program sits in report.md in a fence opened by a line "```python"
right after a line "**<name>**" and a blank line. The script prints, for
each of the four names, whether the copy in this folder equals the
fenced block exactly (with one trailing newline).
"""

import sys
from pathlib import Path

NAMES = ("exact.py", "thresholds.py", "search.py", "capcheck.py")


def blocks(text: str) -> dict:
    """Return {name: block text} for the bold-titled python fences."""
    lines = text.split("\n")
    out = {}
    for i, line in enumerate(lines):
        for name in NAMES:
            if line == f"**{name}**" and lines[i + 2] == "```python":
                end = lines.index("```", i + 3)
                out[name] = "\n".join(lines[i + 3 : end]) + "\n"
    return out


def main() -> int:
    """Run the comparison."""
    report = Path(sys.argv[1]).read_text()
    here = Path(__file__).resolve().parent
    found = blocks(report)
    ok = True
    for name in NAMES:
        same = name in found and (here / name).read_text() == found[name]
        ok &= same
        print(f"{name}: identical to the report's block: {same}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
