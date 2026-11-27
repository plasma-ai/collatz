#!/usr/bin/env python3
"""Grade check: does the default branch carry the reviewed L335 bytes?

Grader's check for the refutation review of
wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/ (statement
field, _proof.md, evidence/main.py), as frozen at 2026-11-11T00:28:46Z; graded
2026-11-11 (UTC) by a fresh-context grader.

A tier-1 acceptance binds the frozen statement. This check compares each
reviewed L335 file with the same path on the default branch and prints one
boolean per file. It prints no card text: the card's standing text and tier are
processed but never displayed. For the evidence page it compares the whole
pinned page with the whole default-branch page.

Run:  python3 -I -B check_subject_drift.py <clone> <rev> <commission_folder>
Exit 0 always (the result is data for the grade's binding condition), unless a
file cannot be read.
"""

import subprocess
import sys
from pathlib import Path

clone, rev, folder = sys.argv[1], sys.argv[2], Path(sys.argv[3])
base = "wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/"
DEFAULT_BRANCH = "<default-branch ref>"


def show(ref, path):
    return subprocess.run(["git", "-C", clone, "show", f"{ref}:{path}"],
                          check=True, capture_output=True).stdout


def statement_field(text):
    lines = text.splitlines(keepends=True)
    start = next(i for i, line in enumerate(lines) if line.startswith("statement: |"))
    stop = start + 1
    while stop < len(lines) and (lines[stop].startswith("  ") or lines[stop].strip() == ""):
        stop += 1
    return "".join(lines[start:stop])


frozen_statement = (folder / "subject" / base / "_index.md").read_text(encoding="utf-8")
live_statement = statement_field(show(DEFAULT_BRANCH, base + "_index.md").decode("utf-8"))
print(f"  [data] statement field on the default branch == frozen statement field: "
      f"{live_statement == frozen_statement}")
for name in ("_proof.md", "evidence/main.py"):
    same = (folder / "subject" / base / name).read_bytes() == show(DEFAULT_BRANCH, base + name)
    print(f"  [data] {name} on the default branch == frozen bytes: {same}")
same = show(rev, base + "evidence/_index.md") == show(DEFAULT_BRANCH, base + "evidence/_index.md")
print(f"  [data] evidence/_index.md on the default branch == pinned page: {same}")
for name in ("tools/core/harness.py", "tools/core/maps.py", "tools/core/dyadic.py"):
    same = (folder / "subject" / name).read_bytes() == show(DEFAULT_BRANCH, name)
    print(f"  [data] {name} on the default branch == frozen bytes: {same}")
