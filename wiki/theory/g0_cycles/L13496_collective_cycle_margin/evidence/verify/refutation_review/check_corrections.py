#!/usr/bin/env python3
"""Check that each correction of the grade applies mechanically.

Usage: check_corrections.py <subject folder>

For each correction, the old text must occur exactly once in its file of the
frozen extraction. The replaced file is not written; the new text and its
longest line are printed.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True

CORRECTIONS = [
    (
        "C1",
        "_proof.md",
        "    sum of eta_C  <  (1 / (4 ln 2)) (sum of 1/x over x in P, x >= Z),\n",
        "    sum of eta_C  <=  (1 / (4 ln 2)) (sum of 1/x over x in P, x >= Z),\n",
    ),
    (
        "C2",
        "_proof.md",
        "the total and the `1/4`; the table and the remarks of section 9; Lemma\n"
        "4.1 on three positive rational cycles of `T`; and controls that fail\n"
        "when a hypothesis is dropped. It does not rerun the published\n",
        "the total and the `1/4`; the table and the first and third remarks of\n"
        "section 9 (the second, on convergents, is not checked); Lemma 4.1 on\n"
        "three positive rational cycles of `T`; and controls that fail when a\n"
        "hypothesis is dropped. It does not rerun the published\n",
    ),
    (
        "C3",
        "_proof.md",
        "`min(1/4, B(K)) = 1/4`, and the flat clause adds nothing to claim (b).\n",
        "`min(1/4, B(K)) = 1/4`, and under (H68) the flat clause adds nothing\n"
        "to claim (b).\n",
    ),
    (
        "C4",
        "evidence/main.py",
        "Runtime: about 2 s full; under 1 s with --quick, which shortens the lemma\n",
        "Runtime: about 2 s full; about 1 s with --quick, which shortens the lemma\n",
    ),
]


def main() -> int:
    """Check every correction and return the exit status."""
    folder = Path(sys.argv[1])
    bad = 0
    for name, relative, old, new in CORRECTIONS:
        text = (folder / relative).read_text()
        count = text.count(old)
        bad += count != 1
        widest = max(len(line) for line in new.split("\n"))
        print(f"{name} in {relative}: old text occurs {count} time(s); new widest line {widest}")
        for line in text.replace(old, new).split("\n"):
            if line and line in new:
                print(f"    {line}")
    print("ALL APPLY" if bad == 0 else f"{bad} corrections do not apply")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
