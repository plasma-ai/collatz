"""Assignment fidelity check for the L610 refutation review (grader leg).

Checks, against the collatz repository read with `git show` only:
  1. every '--- begin verbatim text: <path>, lines <ranges> ---' block in
     assignment.md equals those lines of <path> at the pinned revision;
  2. the claim statement reproduced in assignment.md section 2.1 equals lines
     2-292 of the extracted L610 card, and the extracted card equals repository
     lines 14-305 of the card at the pinned revision;
  3. every extracted subject file equals the repository lines MANIFEST.tsv
     says were kept (so the extraction is the frozen text of those paths);
  4. the two evidence-index ranges the extraction omits are the
     evidence/verify/ entry and a paragraph recounting an earlier verify/
     record, and the kept lines name no verify/ record (tested structurally;
     the omitted text is not printed);
  5. the card's front matter outside the cut (lines 1-13, inspected by key
     name only) and the line after the statement field are outside the
     extraction, so the extraction carries no status, tier or standing text.

Audited paths (grader examination 2026-11-11 UTC): assignment.md, subject/**.
Rerun from the L610 folder:  nice -n 10 python3 -I grade/assignment_check.py
Expected runtime: a few seconds (git show calls). Exits 1 on any failure.
The pinned revision is passed on the command line as argv[1] so that this
leg itself records no commit id; default reads it from assignment.md.
"""

import csv
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
REPO = "<a checkout of the repository>"

failures = 0


def check(name, ok, detail=""):
    """Print a PASS/FAIL line and count failures."""
    global failures
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok:
        failures += 1


def show(rev, path):
    """Return the bytes of <rev>:<path> from the repository."""
    return subprocess.run(["git", "-C", REPO, "show", "%s:%s" % (rev, path)],
                          check=True, capture_output=True).stdout


def lines_of(data, ranges):
    """Select 1-indexed inclusive line ranges ('all' or 'a-b,c,...')."""
    ls = data.decode("utf-8").split("\n")
    if data.endswith(b"\n"):
        ls = ls[:-1]
    if ranges == "all":
        return ls
    out = []
    for part in ranges.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            out.extend(ls[int(a) - 1:int(b)])
        else:
            out.append(ls[int(part) - 1])
    return out


with open(os.path.join(ROOT, "assignment.md"), encoding="utf-8") as fh:
    assignment = fh.read()

if len(sys.argv) > 1:
    rev = sys.argv[1]
else:
    rev = re.search(r"\*\*Pinned revision:\*\* `([0-9a-f]{40})`", assignment).group(1)

# 1. Verbatim blocks
pat = re.compile(r"`--- begin verbatim text: ([^,]+), lines ([0-9 ,and-]+) ---`\n\n(.*?)\n`--- end verbatim text ---`",
                 re.S)
blocks = pat.findall(assignment)
check("found verbatim blocks", len(blocks) >= 6, "%d blocks" % len(blocks))
for path, ranges, body in blocks:
    data = show(rev, path)
    # Non-contiguous ranges ("a-b and c-d") are quoted with one blank line between pieces
    pieces = [lines_of(data, p.strip()) for p in ranges.split(" and ")]
    src = pieces[0]
    for piece in pieces[1:]:
        src = src + [""] + piece
    quoted = body.rstrip("\n").split("\n")
    check("verbatim %s lines %s" % (path, ranges), src == quoted,
          "%d quoted lines, %d source lines" % (len(quoted), len(src)))

# 2. Statement reproduction
m = re.search(r"````text\n(.*?)\n````", assignment, re.S)
stmt = m.group(1).split("\n")
card_x = open(os.path.join(ROOT, "subject/wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index.md"),
              encoding="utf-8").read().split("\n")
if card_x and card_x[-1] == "":
    card_x = card_x[:-1]
check("card extract line 1 is id: L610", card_x[0] == "id: L610", card_x[0])
check("assignment 2.1 == extract lines 2-292", stmt == card_x[1:292],
      "stmt %d lines, extract %d lines" % (len(stmt), len(card_x) - 1))
check("extract has exactly 292 lines", len(card_x) == 292, str(len(card_x)))

# 3. Manifest: every extracted file equals the kept repository lines
with open(os.path.join(ROOT, "subject/MANIFEST.tsv"), encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh, delimiter="\t"))
for row in rows:
    repo_bytes = show(rev, row["repo_path"])
    check("repo size %s" % row["repo_path"], len(repo_bytes) == int(row["repo_bytes"]))
    want = lines_of(repo_bytes, row["repo_lines_kept"])
    got_bytes = open(os.path.join(ROOT, "subject", row["subject_path"]), "rb").read()
    check("extract size %s" % row["subject_path"], len(got_bytes) == int(row["extract_bytes"]))
    got = got_bytes.decode("utf-8").split("\n")
    if got_bytes.endswith(b"\n"):
        got = got[:-1]
    check("extract == kept lines %s" % row["subject_path"], got == want)

# 4. Evidence-index omissions, tested structurally without printing their text
# (the omitted lines recount earlier review records, which this grade does not read)
idx = show(rev, "wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/_index.md").decode().split("\n")
omit_a = "\n".join(idx[25:32])
omit_b = "\n".join(idx[77:84])
check("omitted lines 26-32 are the evidence/verify/ entry",
      "evidence/verify/_index|verify/]]" in omit_a)
check("omitted lines 78-84 recount an earlier verify/ record",
      "verify/refutation_review/" in omit_b)
kept = "\n".join(lines_of(show(rev, "wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/_index.md"),
                          "1-25,33-77,85-88"))
check("kept evidence-index lines name no verify/ record", "verify/" not in kept)

# 5. Card cut: lines 1-13 are front matter; lines 14-305 are id + statement;
# only key names are inspected, never values
card = show(rev, "wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index.md").decode().split("\n")
keys = [l.split(":")[0] for l in card[:13] if re.match(r"^[a-z_]+:", l)]
print("card front-matter keys in omitted lines 1-13:", keys)
check("repo card line 14 is id: L610", card[13] == "id: L610", card[13])
nxt_key = card[305].split(":")[0] if len(card) > 305 else ""
check("line 306 starts a new front-matter key (statement field ends at 305)",
      bool(re.match(r"^[a-z_]+$", nxt_key)), nxt_key)

print("%d failure(s)" % failures)
sys.exit(1 if failures else 0)
