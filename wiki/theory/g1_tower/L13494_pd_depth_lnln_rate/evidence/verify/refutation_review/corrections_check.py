#!/usr/bin/env python3
"""Check the word-for-word corrections of a grade against the extraction.

Usage: corrections_check.py GRADE SUBJECT

GRADE is the grade in Markdown. Each correction in it is a line
"File: `<repository path>`", then a line "Old text:" and a block fenced
as text, then a line "New text:" and a block fenced as text. SUBJECT is
the review's extraction folder. For each correction this prints whether
the old text occurs exactly once in the extracted file, whether it still
occurs exactly once after the earlier corrections to the same file are
applied in order, and whether every line of the new text has at most 72
characters. The card file is extracted only in part (its statement field
and Statement section), so for it the count covers the extraction only.
"""

import sys
from pathlib import Path

PREFIX = "wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/"
EXTRACTED = {
    PREFIX + "_index.md": "statement.md",
    PREFIX + "_proof.md": "_proof.md",
    PREFIX + "evidence/_index.md": "evidence/_index.md",
    PREFIX + "evidence/main.py": "evidence/main.py",
}


def fenced(lines: list[str], start: int) -> tuple[str, int]:
    """Return the text block opened at or after start, and the next index."""
    i = start
    while lines[i] != "```text":
        i += 1
    j = i + 1
    while lines[j] != "```":
        j += 1
    return "\n".join(lines[i + 1:j]) + "\n", j + 1


def corrections(grade: str) -> list[tuple[str, str, str]]:
    """Return (path, old, new) for every correction of the grade."""
    lines = grade.split("\n")
    found = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("File: `"):
            path = lines[i][len("File: `"):-1]
            while lines[i] != "Old text:":
                i += 1
            old, i = fenced(lines, i)
            while lines[i] != "New text:":
                i += 1
            new, i = fenced(lines, i)
            found.append((path, old, new))
        else:
            i += 1
    return found


def main() -> int:
    grade = Path(sys.argv[1]).read_text()
    subject = Path(sys.argv[2])
    current: dict[str, str] = {}
    ok = True
    for number, (path, old, new) in enumerate(corrections(grade), 1):
        original = (subject / EXTRACTED[path]).read_text()
        text = current.get(path, original)
        once = original.count(old) == 1
        still = text.count(old) == 1
        longest = max(len(line) for line in new.split("\n"))
        short = longest <= 72
        current[path] = text.replace(old, new)
        good = once and still and short
        ok = ok and good
        print(f"  [{'ok' if good else 'FAIL'}] correction {number}, {path}:"
              f" old text once {once}, once after earlier corrections {still},"
              f" longest new line {longest}")
    print("ALL PASS" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
