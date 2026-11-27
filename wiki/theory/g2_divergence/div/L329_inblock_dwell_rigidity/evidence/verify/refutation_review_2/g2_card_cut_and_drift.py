#!/usr/bin/env python3
"""Grade check g2 -- the extraction cut of the L329 card, and later drift.

What this checks
----------------
A. Cut: in the L329 card at the pinned revision, the `statement:` field is
   exactly the excerpt's statement, the card carries no separate
   Conventions or Scope paragraph that the cut dropped (no cut line opens
   with a bold "Convention"/"Scope" label), and the scope paragraph "What
   this claim does NOT assert." is the one that traveled. Only front-matter
   key names, the `depends_on` value and markdown heading lines are
   printed; no body text of the card is printed (its standing text is
   outside the grader's read set).
B. Consumed-row cross-check: the card's declared `depends_on` list,
   compared with the rows the assignment lists (L320, L325), and the claim
   ids cited anywhere in the frozen statement, proof and evidence files.
C. Drift: whether the statement field, _proof.md, evidence/main.py and the
   three tools modules on the default branch still equal the frozen bytes, with
   the unified diff of the statement field and of _proof.md where they
   differ (statement and proof text only; no other card text is printed).

Which input would make it fail
------------------------------
A statement field at the pinned revision that differs from the excerpt;
a bold Conventions or Scope label among the cut lines; a cited claim id in
the frozen files that the assignment does not list.

Rerun
-----
    python3 g2_card_cut_and_drift.py --l329 <L329 workspace folder> \
        --repo <clone> --rev <pinned revision>

Reads the repository only through `git show <rev>:<path>`. Standard
library only. Exit 0 iff every check in A and B passes (C is reported).
Runtime under 1 s.
"""

import argparse
import difflib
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
CARD = "wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/"


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


def git_show(spec):
    return subprocess.run(["git", "-C", args.repo, "show", spec],
                          capture_output=True, check=True).stdout.decode("utf-8")


def statement_field(text):
    """The `statement: |` block of a card's front matter."""
    lines = text.split("\n")
    start = next(i for i, line in enumerate(lines) if line.startswith("statement:"))
    end = start + 1
    while end < len(lines) and (lines[end].startswith("  ") or lines[end] == ""):
        end += 1
    return "\n".join(lines[start:end])


subject = os.path.join(os.path.abspath(args.l329), "subject")
pinned_card = git_show(f"{args.rev}:{CARD}_index.md")
with open(os.path.join(subject, CARD, "_index.md"), encoding="utf-8") as handle:
    excerpt = handle.read()

# --- A. cut ------------------------------------------------------------------
check("statement field at the pinned revision == the excerpt's statement field",
      statement_field(pinned_card) == statement_field(excerpt))
lines = pinned_card.split("\n")
front_end = lines.index("---", 1)
keys = [re.match(r"^([A-Za-z_]+):", line).group(1)
        for line in lines[1:front_end] if re.match(r"^[A-Za-z_]+:", line)]
print(f"     front-matter keys: {keys}")
depends = [line for line in lines[1:front_end] if line.startswith("depends_on")]
dep_index = lines.index(depends[0]) if depends else None
dep_value = depends[0] if depends else "(none)"
if depends and dep_value.strip() == "depends_on:":
    items = []
    for line in lines[dep_index + 1:front_end]:
        if not line.startswith("  -") and not line.startswith("- "):
            break
        items.append(line.strip())
    dep_value = f"depends_on: {items}"
print(f"     {dep_value}")
body = lines[front_end + 1:]
headings = [line[:80] for line in body if line.startswith("#")]
print(f"     body headings: {headings}")
bold_labels = [line for line in body
               if re.match(r"^\*\*(Conventions?|Scope)\b", line)]
check("no bold Conventions/Scope paragraph label in the card body",
      not bold_labels)
check("the scope paragraph that traveled opens 'What this claim does NOT assert.'",
      sum(1 for line in body if line.startswith("**What this claim does NOT assert.**")) == 1
      and "**What this claim does NOT assert.**" in excerpt)

# --- B. consumed rows ---------------------------------------------------------
cited = set()
for name in ("_proof.md", "evidence/main.py"):
    with open(os.path.join(subject, CARD, name), encoding="utf-8") as handle:
        cited |= set(re.findall(r"\bL(\d{2,4})\b", handle.read()))
with open(os.path.join(subject, CARD, "evidence/_index.md"), encoding="utf-8") as handle:
    cited |= set(re.findall(r"\bL(\d{2,4})\b", handle.read()))
cited |= set(re.findall(r"\bL(\d{2,4})\b", excerpt))
cited.discard("329")
print(f"     claim ids cited in the frozen L329 files (other than L329): "
      f"{sorted('L' + c for c in cited)}")
check("cited rows are exactly those the assignment lists (L320, L325)",
      cited == {"320", "325"})
declared = set(re.findall(r"L?(\d{2,4})", dep_value.split(":", 1)[1])) if depends else set()
print(f"     declared depends_on ids: {sorted('L' + d for d in declared)}")

# --- C. drift (reported only) -------------------------------------------------
live_card = git_show(f"{DEFAULT_BRANCH}:{CARD}_index.md")
print(f"     {DEFAULT_BRANCH} statement field == frozen: "
      f"{statement_field(live_card) == statement_field(pinned_card)}")
print(f"     statement field diff, frozen -> {DEFAULT_BRANCH}:")
for line in difflib.unified_diff(statement_field(pinned_card).split("\n"),
                                 statement_field(live_card).split("\n"), lineterm="", n=0):
    print(f"       {line}")
print(f"     _proof.md diff, frozen -> {DEFAULT_BRANCH}:")
for line in difflib.unified_diff(git_show(f"{args.rev}:{CARD}_proof.md").split("\n"),
                                 git_show(f"{DEFAULT_BRANCH}:{CARD}_proof.md").split("\n"),
                                 lineterm="", n=0):
    print(f"       {line}")
for path in (CARD + "_proof.md", CARD + "evidence/main.py", "tools/core/harness.py",
             "tools/core/maps.py", "tools/core/dyadic.py"):
    try:
        same = git_show(f"{DEFAULT_BRANCH}:{path}") == git_show(f"{args.rev}:{path}")
    except subprocess.CalledProcessError:
        same = f"absent on {DEFAULT_BRANCH}"
    print(f"     {DEFAULT_BRANCH} {path} == frozen: {same}")

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
