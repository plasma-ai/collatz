#!/usr/bin/env python3
"""Check the word-for-word corrections of a grade against the frozen extraction.

Usage: check_corrections.py GRADE_FILE FOLDER

GRADE_FILE is the grade in Markdown. FOLDER holds the frozen extraction under
subject/. In the grade, each correction names its extracted file as
"(extraction: `subject/...`)" and then gives an "Old text:" and a "New text:"
block fenced as text; each "Card text" block is new text for the card.

For each extracted file the corrections are applied in the order the grade
gives them. The check fails unless every old text occurs exactly once in the
file as it stands when the correction is applied, every line of every new
text and card text is at most 72 characters long, and every corrected Python
file still compiles.
"""

import re
import sys
from pathlib import Path

WIDTH = 72


def blocks(grade: str) -> list[tuple[str, str, str]]:
    """Return (kind, extraction, body) for each Old, New and Card block, in order."""
    out = []
    extraction = ""
    lines = grade.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        found = re.search(r"\(extraction: `(subject/[^`]+)`\)", line)
        if found:
            extraction = found.group(1)
        kind = next((k for k in ("Old text", "New text", "Card text") if line.startswith(k)), None)
        if kind:
            j = i + 1
            while lines[j].strip() == "":
                j += 1
            if lines[j] != "```text":
                raise ValueError(f"line {j + 1}: expected a text fence after {kind!r}")
            k = j + 1
            while lines[k] != "```":
                k += 1
            out.append((kind, extraction, "\n".join(lines[j + 1 : k])))
            i = k
        i += 1
    return out


def main() -> int:
    grade = Path(sys.argv[1]).read_text()
    folder = Path(sys.argv[2])
    texts: dict[str, str] = {}
    bad = 0
    pending = None
    count = {"Old text": 0, "New text": 0, "Card text": 0}
    for kind, extraction, body in blocks(grade):
        count[kind] += 1
        if kind != "Old text":
            long = [line for line in body.split("\n") if len(line) > WIDTH]
            if long:
                bad += 1
                print(f"{kind} for {extraction or 'the card'}: {len(long)} line(s) over {WIDTH}:")
                for line in long:
                    print(f"    {len(line)}: {line}")
        if kind == "Old text":
            pending = (extraction, body)
        elif kind == "New text":
            source, old = pending
            if source not in texts:
                texts[source] = (folder / source).read_text()
            hits = texts[source].count(old)
            if hits != 1:
                bad += 1
                print(f"old text in {source} occurs {hits} times: {old[:60]!r}...")
            else:
                texts[source] = texts[source].replace(old, body)
                print(f"applied to {source}: {old.split(chr(10))[0][:56]!r}")
            pending = None
    for source, text in texts.items():
        if source.endswith(".py"):
            try:
                compile(text, source, "exec")
                print(f"{source} after the corrections compiles")
            except SyntaxError as err:
                bad += 1
                print(f"{source} after the corrections does not compile: {err}")
    print(f"old texts: {count['Old text']}, new texts: {count['New text']},"
          f" card texts: {count['Card text']}, failures: {bad}")
    return 0 if bad == 0 and count["Old text"] == count["New text"] else 1


if __name__ == "__main__":
    sys.exit(main())
