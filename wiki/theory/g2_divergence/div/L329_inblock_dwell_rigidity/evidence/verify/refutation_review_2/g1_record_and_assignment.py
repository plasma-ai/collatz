#!/usr/bin/env python3
"""Grade check g1 -- the L329 record, its filing and its assignment.

What this checks
----------------
A. Filing: report.md equals the report text inside the reviewer's
   returned record (reviewer_return.json, field "summary"), from the
   title line "# Refutation review of L329 (in-block dwell rigidity)"
   to the end of the field, plus exactly one final newline -- the
   transformation filing_note.md declares. Also that the title occurs
   once, that the returned verdict field is "refutation-failed", and
   that the report's verdict section carries the same words in full.
B. Report hygiene: report.md contains no 40- or 64-hex identifier and
   no blob, tree or commit id from the extraction manifest; it names
   the subject by repository-relative paths, the freeze date and UTC
   time, and the examination date.
C. Report contract headings: the subject block, the independence
   section, parts (a) to (e) and the verdict are present as sections,
   and part (b) gives a verdict line for each of the 7 canonical
   failure modes, the Collatz-specific item and the 12 named patterns.
D. Assignment fidelity: every block the assignment quotes as verbatim
   from docs/verification.md, docs/anatomy.md and docs/approach_vetting.md
   at the pinned revision equals those line ranges there.
E. Extraction fidelity: each verbatim subject file has the git blob id
   the manifest lists and equals the file at the pinned revision; each
   excerpt equals the listed kept lines of the file at the pinned
   revision. Only pass/fail and line counts are printed, never cut text.
F. Live dependency standing: the rows of L320 and L325 in wiki/standing.md
   on the default branch (only those two rows are printed).

Which input would make it fail
------------------------------
A report.md that differs from the returned text by any byte other than
the one final newline; a hex id in the report; a missing contract
section or checklist verdict; an assignment quotation that differs from
the contract at the pinned revision; an extraction file that differs
from the pinned bytes; or a live standing row that is missing.

Rerun
-----
    python3 g1_record_and_assignment.py --l329 <path to the L329 workspace folder> \
        --repo <path to a clone of the repository> --rev <pinned revision>

Reads the repository only through `git show <rev>:<path>` and
`git show <default branch>:wiki/standing.md` (filtered to two rows). Standard
library only; deterministic for a fixed default branch. Exit 0 iff every
check passes. Runtime about 2 s.
"""

import argparse
import hashlib
from datetime import datetime, timezone
import json
import os
import re
import subprocess
import sys

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--l329", required=True)
parser.add_argument("--repo", required=True)
parser.add_argument("--rev", required=True)
args = parser.parse_args()
# placeholder for the default branch's remote ref the check read at commission time
DEFAULT_BRANCH = "<default branch>"

FAILURES = []


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


def git_show(spec):
    """Bytes of `git show <spec>` (spec is <rev>:<path>)."""
    return subprocess.run(
        ["git", "-C", args.repo, "show", spec], capture_output=True, check=True
    ).stdout


def blob_id(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


root = os.path.abspath(args.l329)
review = os.path.join(root, "review")
subject = os.path.join(root, "subject")

# --- A. filing ---------------------------------------------------------
TITLE = "# Refutation review of L329 (in-block dwell rigidity)"
with open(os.path.join(review, "reviewer_return.json"), encoding="utf-8") as handle:
    returned = json.load(handle)
with open(os.path.join(review, "report.md"), encoding="utf-8") as handle:
    report = handle.read()
summary = returned["summary"]
check("returned text holds the report title exactly once", summary.count(TITLE) == 1)
embedded = summary[summary.find(TITLE):]
check("report.md == returned report text + one final newline (byte-exact)",
      report == embedded + "\n" and not embedded.endswith("\n"))
check("returned verdict field is 'refutation-failed'",
      returned["verdict"] == "refutation-failed")
verdict_section = report.split("\n## Verdict\n", 1)[-1]
check("report verdict section carries 'refutation-failed' in full",
      "**refutation-failed**" in verdict_section
      and "refuted-as-stated" not in verdict_section)
print(f"     returned text before the title: {summary.find(TITLE)} characters "
      f"(the reviewer's short summary and filing request)")

# --- B. report hygiene ----------------------------------------------------
with open(os.path.join(subject, "MANIFEST.tsv"), encoding="utf-8") as handle:
    manifest = [line.rstrip("\n").split("\t") for line in handle][1:]
ids = {row[1] for row in manifest} | {row[2] for row in manifest}
check("report.md has no 40/64-hex identifier",
      not re.search(r"\b[0-9a-f]{40}\b|\b[0-9a-f]{64}\b", report))
check("report.md quotes no manifest id or id prefix (>= 7 hex)",
      not any(i[:7] in report for i in ids))
for path in sorted({row[0] for row in manifest}):
    check(f"report names subject path {path}", path in report)
check("report names freeze date and UTC time 2026-11-11 00:27:37Z",
      "2026-11-11 at 00:27:37Z" in report)
check("report names the UTC date of examination",
      "**Date of examination.** 2026-11-11 (UTC)" in report)

# --- C. contract sections -----------------------------------------------
for heading in ("## Subject", "## Independence", "## (a) Restatement",
                "## (b) Checklist verdicts", "## (c) Weakest steps, re-derived",
                "## (d) Strongest attack", "## (e) Dependencies", "## Verdict"):
    check(f"report section present: {heading}", f"\n{heading}\n" in report)
part_b = report.split("## (b) Checklist verdicts", 1)[1].split("## (c)", 1)[0]
ITEMS = [
    '"Almost all"', "Induction that presupposes termination",
    "Probabilistic or averaging heuristics", "Circular use",
    "Exceptional sets dropped", "Finite verification cited",
    "A relaxed or averaged system", "2-adic conjugacy misuse",
    "Model-class transport", "Uniformity from finitely many instances",
    "Extremal claims", "Consequence sentences are claim surfaces",
    "Carry hypotheses actually used", "A composition inherits",
    "Reproducibility notes are claims", "Verifier quotations are claims",
    "Verdict words spelled in full", "Certified-bracket functions fail loudly",
    "A harness leg with no failing input is decoration",
    "A gate that reads caches",
]
missing = [item for item in ITEMS if f"- **{item}" not in part_b]
check(f"part (b) has a verdict line for all {len(ITEMS)} items", not missing)
if missing:
    print(f"     missing: {missing}")
check("part (b) reports both neighboring disciplines",
      "**Correlated samples.**" in part_b and "**Evidence matched to its coverage.**" in part_b)

# --- D. assignment quotations ---------------------------------------------
with open(os.path.join(root, "assignment.md"), encoding="utf-8") as handle:
    assignment = handle.read()
blocks = re.findall(r"````(?:markdown)\n(.*?)````", assignment, flags=re.S)


def doc_lines(path, *ranges):
    lines = git_show(f"{args.rev}:{path}").decode("utf-8").split("\n")
    parts = ["\n".join(lines[a - 1:b]) for a, b in ranges]
    return "\n\n".join(parts) + "\n"


EXPECTED = [
    ("report contract", "docs/verification.md", [(425, 490)]),
    ("audit checklist", "docs/verification.md", [(586, 681)]),
    ("Collatz checklist item", "docs/verification.md", [(878, 884)]),
    ("correlated samples", "docs/approach_vetting.md", [(164, 169)]),
    ("evidence contract", "docs/anatomy.md", [(253, 332)]),
    ("verdict words", "docs/verification.md", [(559, 563), (582, 584)]),
    ("subject naming and durable record", "docs/verification.md", [(174, 196), (405, 423)]),
    ("exclusions", "docs/verification.md", [(146, 170)]),
]
check(f"assignment quotes {len(EXPECTED)} verbatim blocks", len(blocks) == len(EXPECTED))
for block, (label, path, ranges) in zip(blocks, EXPECTED):
    check(f"assignment block '{label}' == {path} lines {ranges} at the pinned revision",
          block == doc_lines(path, *ranges))

# --- E. extraction ------------------------------------------------------------
for path, rev, blob, size, ext_size, kind, kept, *_ in manifest:
    pinned = git_show(f"{rev}:{path}")
    with open(os.path.join(subject, path), "rb") as handle:
        local = handle.read()
    ok_id = blob_id(pinned) == blob and len(pinned) == int(size)
    if kind == "verbatim":
        ok = ok_id and local == pinned and blob_id(local) == blob
        check(f"verbatim {path}: blob id and bytes match the pinned revision", ok)
    else:
        lines = pinned.decode("utf-8").split("\n")
        keep = []
        for part in kept.split(","):
            a, _, b = part.partition("-")
            keep.extend(range(int(a), int(b or a) + 1))
        rebuilt = "\n".join(lines[i - 1] for i in keep) + "\n"
        ok = ok_id and rebuilt.encode("utf-8") == local and len(local) == int(ext_size)
        check(f"excerpt {path}: equals kept lines {kept} of the pinned file "
              f"({len(keep)} of {len(lines) - 1} lines)", ok)

# --- F. live standing rows ---------------------------------------------------------
subprocess.run(["git", "-C", args.repo, "fetch", "-q", "origin"], check=True)
live = git_show(f"{DEFAULT_BRANCH}:wiki/standing.md").decode("utf-8").split("\n")
print(f"     live rows read at {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')} (UTC)")
rows = [line for line in live if re.match(r"^\| L(320|325) \|", line)]
for row in rows:
    print(f"     live: {row}")
check(f"live standing rows of L320 and L325 found on {DEFAULT_BRANCH}", len(rows) == 2)

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
