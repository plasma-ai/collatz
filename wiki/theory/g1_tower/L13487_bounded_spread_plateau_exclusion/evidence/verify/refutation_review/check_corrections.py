#!/usr/bin/env python3
"""Check the grade's corrections against the frozen extraction.

For each correction: the old text occurs exactly once in the extracted
file, every new line has at most 72 characters, and the replaced
paragraph is printed for reading.
"""

import sys
from pathlib import Path

C1_OLD = """\
*High entering heights.* Above the reach, a shadow of degree between
the range of Lemma G and `beta_0` can persist through a whole window,
and nothing here excludes it. Excluding it would need a lower bound for
"""
C1_NEW = """\
*High entering heights.* Where the hypotheses fail, a shadow of degree
between the range of Lemma G and `beta_0` is not excluded by anything
here, and whether it can persist through a whole window is not
decided. The hypotheses fail at `B_max + 1`, but at a height above the
reach where they hold again the theorem still applies. Excluding such
a shadow would need a lower bound for
"""
C2_OLD = """\
   depths 12 to 16 have the plateau's parities step by step, satisfy the
   two height bounds at every block and the shift identity on their true
   values, and the hypotheses of [the claim](../_index.md) fail at
   their heights, as the claim requires.
"""
C2_NEW = """\
   depths 12 to 16 have the plateau's parities step by step and satisfy
   the two height bounds at every block, and the hypotheses of
   [the claim](../_index.md) fail at their heights, as the claim
   requires. At depths 12 and 13 they also satisfy the shift identity
   on their true values.
"""


def main() -> int:
    """Run the checks."""
    subject = Path(sys.argv[1])
    ok = True
    for name, rel, old, new in (
        ("C1", "_proof.md", C1_OLD, C1_NEW),
        ("C2", "evidence/_index.md", C2_OLD, C2_NEW),
    ):
        text = (subject / rel).read_text()
        count = text.count(old)
        longest = max(len(line) for line in new.splitlines())
        ok &= count == 1 and longest <= 72
        print(f"{name}: old text occurs {count} time(s); longest new line {longest}")
        start = text.index(old)
        after = text.replace(old, new)
        para_start = after.rfind("\n\n", 0, start) + 2
        para_end = after.find("\n\n", start)
        print(after[para_start:para_end])
        print()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
