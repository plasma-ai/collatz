"""Check that the L715 assignment's appendices quote the pinned docs verbatim.

The assignment says Appendix A is docs/anatomy.md lines 338-370; Appendix B is
docs/verification.md lines 425-490; Appendix C is lines 586-681 and 878-884;
Appendix D is lines 146-170, 174-196 and 414-423; the only change is that two
quoted section headings move down one level. This script prints a unified diff
of each appendix body against those ranges, so any change other than the
heading level and the preparer's joining lines is visible.

The pinned revision is the default branch as committed at
2026-11-11T00:13:33Z. Rerun (read-only on the repository):
    git -C <collatz clone> fetch -q origin
    REV=$(git -C <collatz clone> rev-list -1 --first-parent \
        --before='2026-11-11T00:13:34Z' origin/main)
    nice -n 10 python3 -I check_assignment_appendices.py <collatz clone> \
        "$REV" ../assignment.md > check_assignment_appendices_output.txt
"""

import difflib
import re
import subprocess
import sys
from pathlib import Path


def doc_lines(repo, rev, path):
    text = subprocess.run(
        ["git", "-C", repo, "show", f"{rev}:{path}"],
        check=True, capture_output=True, text=True,
    ).stdout
    return text.split("\n")


def take(lines, ranges):
    out = []
    for a, b in ranges:
        out.extend(lines[a - 1:b])
    return out


def appendix_body(text, letter):
    m = re.search(rf"^## Appendix {letter}\..*$", text, re.M)
    start = m.end() + 1
    nxt = re.search(r"^## Appendix [A-Z]\..*$", text[start:], re.M)
    end = start + nxt.start() if nxt else len(text)
    return text[start:end].strip("\n").split("\n")


def main():
    repo, rev, assignment = sys.argv[1:4]
    text = Path(assignment).read_text()
    ver = doc_lines(repo, rev, "docs/verification.md")
    ana = doc_lines(repo, rev, "docs/anatomy.md")
    spec = {
        "A": take(ana, [(338, 370)]),
        "B": take(ver, [(425, 490)]),
        "C": take(ver, [(586, 681), (878, 884)]),
        "D": take(ver, [(146, 170), (174, 196), (414, 423)]),
    }
    for letter, want in spec.items():
        got = appendix_body(text, letter)
        # Drop blank lines on both sides: range joins differ only by blank
        # separator lines, which carry no content.
        want_nb = [l for l in want if l.strip()]
        got_nb = [l for l in got if l.strip()]
        diff = list(difflib.unified_diff(want_nb, got_nb, "doc", "assignment",
                                         lineterm="", n=0))
        print(f"==== Appendix {letter}: {len(got_nb)} nonblank lines in "
              f"assignment, {len(want_nb)} in the cited ranges")
        print("\n".join(diff) if diff else "(identical apart from blank lines)")


if __name__ == "__main__":
    main()
