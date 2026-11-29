#!/usr/bin/env python3
"""Compare the grader's copies of the reviewer's programs with report.md.

Each program in report.md is the fenced python block that follows a heading
"### `name.py`". The copy in this folder must equal that block exactly
(the block's text plus one trailing newline).

Usage: python compare_copies.py <report.md> <folder>
"""

import re
import sys
from pathlib import Path


def main() -> int:
    report = Path(sys.argv[1]).read_text()
    folder = Path(sys.argv[2])
    pattern = re.compile(r"^### `([a-z_]+\.py)`\n.*?^```python\n(.*?)^```$", re.S | re.M)
    blocks = pattern.findall(report)
    bad = 0
    for name, body in blocks:
        copy = (folder / name).read_text()
        same = copy == body
        bad += not same
        print(f"{name}: {len(body.splitlines())} lines in the report; copy identical: {same}")
    print(f"{len(blocks)} programs compared; mismatches: {bad}")
    return 1 if bad or len(blocks) != 4 else 0


if __name__ == "__main__":
    sys.exit(main())
