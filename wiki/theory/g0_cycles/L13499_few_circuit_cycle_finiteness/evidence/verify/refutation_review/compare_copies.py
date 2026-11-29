#!/usr/bin/env python3
"""Compare the reviewer's programs as copied with the fenced blocks of the report."""

import sys
from pathlib import Path

NAMES = ("review_blocks.py", "review_r2_sup.py", "review_cycles.py", "review_constants.py")


def main() -> int:
    report = Path(sys.argv[1]).read_text()
    here = Path(sys.argv[2])
    blocks = []
    for chunk in report.split("```python\n")[1:]:
        blocks.append(chunk.split("\n```", 1)[0] + "\n")
    print(f"python blocks in the report: {len(blocks)}")
    bad = 0
    for name, block in zip(NAMES, blocks):
        same = (here / name).read_text() == block
        bad += not same
        print(f"{name}: {'identical' if same else 'DIFFERS'}")
    return 0 if bad == 0 and len(blocks) == len(NAMES) else 1


if __name__ == "__main__":
    sys.exit(main())
