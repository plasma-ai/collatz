#!/usr/bin/env python3
"""Compare the grader's reruns with the outputs printed in report.md.

The report prints each program's output in the plain fenced block that
follows the line "Output relied on (exit 0):", in the order indep_census.py,
map_search.py, aux_checks.py; the frozen full run is the plain block after
"Full run output". Usage:
    compare_outputs.py <report.md> <frozen full output> <indep> <map> <aux>
"""

import sys
from pathlib import Path


def block_after(lines, marker, start=0):
    """Return (text, end) of the first fenced block after a marker line."""
    i = next(n for n in range(start, len(lines)) if lines[n].startswith(marker))
    i = next(n for n in range(i, len(lines)) if lines[n].startswith("```"))
    j = next(n for n in range(i + 1, len(lines)) if lines[n] == "```")
    return "\n".join(lines[i + 1:j]) + "\n", j


def main():
    """Print, for each output, whether the rerun equals the report."""
    lines = Path(sys.argv[1]).read_text().splitlines()
    frozen, _ = block_after(lines, "Full run output")
    outputs = [frozen]
    pos = 0
    for _ in range(3):
        text, pos = block_after(lines, "Output relied on", pos)
        outputs.append(text)
    names = ["frozen main.py (full)", "indep_census.py", "map_search.py",
             "aux_checks.py"]
    ok = True
    for name, printed, path in zip(names, outputs, sys.argv[2:]):
        same = printed == Path(path).read_text()
        ok &= same
        print(f"{name}: rerun output equals the report's: {same}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
