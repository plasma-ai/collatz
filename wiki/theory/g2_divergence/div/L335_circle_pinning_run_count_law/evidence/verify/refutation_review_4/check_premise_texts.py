#!/usr/bin/env python3
"""Grade check: which premise texts L335 consumed, and which texts stand where.

Grader's check for the refutation review of
wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/ (statement
field, _proof.md, evidence/main.py), as frozen at 2026-11-11T00:28:46Z; graded
2026-11-11 (UTC) by a fresh-context grader.

Part (e) of the report contract asks whether each load-bearing premise stands
at tier 1. The live ledger row of a premise is about the text on the default
branch, and the fresh grades of L325 and L329 accept their frozen statement
texts. This check compares three texts of each premise's `statement:` field:

  P1. the text L335 consumed (the L335 extraction, from the pinned revision);
  P2. the text the premise's own fresh grade accepted (that review's
      extraction of the premise's `statement:` field);
  P3. the text on the default branch, read with `git show DEFAULT_BRANCH:<path>`.

It prints whether P1 == P2 and P1 == P3 for L325 and L329, and for L327 and
L330 whether P1 == P3, and a unified diff of the `statement:` field wherever
P1 != P3. It prints nothing of the cards outside their `statement:` fields.

The check that must hold (exit 1 otherwise): P1 == P2 for L325 and for L329,
so the fresh acceptances cover exactly the premise texts L335 consumed.

Run:  python3 -I -B check_premise_texts.py <clone> <batch_folder>
where <batch_folder> holds the L335, L325 and L329 commission folders.
"""

import difflib
import subprocess
import sys
from pathlib import Path

clone, batch = sys.argv[1], Path(sys.argv[2])
DEFAULT_BRANCH = "<default-branch ref>"
failures = []

CARDS = {
    "L325": "wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md",
    "L327": "wiki/theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index.md",
    "L329": "wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md",
    "L330": "wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index.md",
}


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        failures.append(name)


def statement_field(text):
    lines = text.splitlines(keepends=True)
    start = next(i for i, line in enumerate(lines) if line.startswith("statement: |"))
    stop = start + 1
    while stop < len(lines) and (lines[stop].startswith("  ") or lines[stop].strip() == ""):
        stop += 1
    return "".join(lines[start:stop])


def default_branch(path):
    out = subprocess.run(["git", "-C", clone, "show", f"{DEFAULT_BRANCH}:{path}"],
                         check=True, capture_output=True).stdout.decode("utf-8")
    return statement_field(out)


for claim, path in CARDS.items():
    consumed = statement_field((batch / "L335" / "subject" / path).read_text(encoding="utf-8"))
    live = default_branch(path)
    if claim in ("L325", "L329"):
        accepted = statement_field((batch / claim / "subject" / path).read_text(encoding="utf-8"))
        check(f"P1 == P2: {claim} text consumed by L335 == text its fresh grade accepted",
              consumed == accepted)
    same = consumed == live
    print(f"  [data] P1 == P3: {claim} text consumed by L335 == default-branch text: {same}")
    if not same:
        for line in difflib.unified_diff(live.splitlines(), consumed.splitlines(),
                                         f"{claim} statement, default branch",
                                         f"{claim} statement, consumed by L335",
                                         lineterm="", n=1):
            print("      " + line)

print("FAILURES: " + ", ".join(failures) if failures else "ALL CHECKS PASS")
sys.exit(1 if failures else 0)
