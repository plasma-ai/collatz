#!/usr/bin/env python3
"""Grade check: the L335 extraction and the assignment's quoted contract text.

Grader's check for the refutation review of
wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/ (statement
field, _proof.md, evidence/main.py), as frozen at 2026-11-11T00:28:46Z; graded
2026-11-11 (UTC) by a fresh-context grader.

It reads the pinned revision only through `git show <rev>:<path>` and prints
booleans, counts and front-matter key names. It never prints card text outside
the statement field, so the cards' standing text and tier are processed but
not displayed.

Checks (exit 1 on any failure):
  X1. subject/ holds exactly the files the manifest lists, and no others.
  X2. every whole-file extraction equals the pinned bytes, and its git blob id
      equals the manifest's (computed here; not printed).
  X3. every card excerpt equals the whole `statement:` field of the pinned card
      (the program prints the name of the key that follows the field).
  X4. the evidence-page excerpt is the pinned page with exactly two deletions
      and no insertion; the first deletion holds the verify/ link.
  X5. the standing excerpt equals the pinned header and the L325, L327, L329
      and L330 rows (other rows are not read into the output).
  X6. every subject file still has the blob id the reviewer recorded at the
      start of its review (review/tmp/initial_hashes.txt), so the subject did
      not change during the review or since.
  X7. each `<!-- verbatim: ... -->` block of the assignment: every paragraph
      occurs verbatim in the named pinned document; the program also reports
      whether the block is one contiguous span.
  X8. the inline quotations of items 1, 2 and 6 occur in the pinned
      docs/verification.md (whitespace-normalized, since they are reflowed).
  X9. section 2.1's fenced statement equals the subject's statement excerpt.
  X10. claim ids cited in the L335 subject files (reported as data; the check
       is that every cited id other than L335 itself is in the assignment's
       list, apart from the GUARD's "L3" token).

Run:  python3 -I -B check_assignment.py <clone> <rev> <commission_folder>
"""

import difflib
import hashlib
import re
import subprocess
import sys
from pathlib import Path

clone, rev, folder = sys.argv[1], sys.argv[2], Path(sys.argv[3])
subject = folder / "subject"
failures = []


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        failures.append(name)


def show(path):
    return subprocess.run(["git", "-C", clone, "show", f"{rev}:{path}"],
                          check=True, capture_output=True).stdout


def blob_id(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def statement_field(text):
    """The `statement: |` block of a card's front matter, and the next key."""
    lines = text.splitlines(keepends=True)
    start = next(i for i, line in enumerate(lines) if line.startswith("statement: |"))
    stop = start + 1
    while stop < len(lines) and (lines[stop].startswith("  ") or lines[stop].strip() == ""):
        stop += 1
    next_key = lines[stop].split(":")[0] if stop < len(lines) else "<eof>"
    return "".join(lines[start:stop]), next_key


manifest = [line.rstrip("\n").split("\t")
            for line in (subject / "MANIFEST.tsv").read_text().splitlines()
            if line and not line.startswith("#") and not line.startswith("path\t")]
listed = {row[0] for row in manifest}
present = {str(p.relative_to(subject)) for p in subject.rglob("*")
           if p.is_file() and p.name != "MANIFEST.tsv"}
check("X1. subject/ holds exactly the manifest's files", listed == present)

for path, blob, repo_bytes, subject_bytes, kept in manifest:
    local = (subject / path).read_bytes()
    source = show(path)
    if kept.startswith("whole file"):
        check(f"X2. whole file equals pinned bytes and manifest blob: {path}",
              local == source and blob_id(source) == blob
              and len(source) == int(repo_bytes) == len(local))
    elif path.endswith("_index.md") and "/evidence/" not in path:
        field, next_key = statement_field(source.decode("utf-8"))
        check(f"X3. excerpt == whole statement field (next key '{next_key}'): {path}",
              local.decode("utf-8") == field and blob_id(source) == blob
              and len(source) == int(repo_bytes))
    elif path.endswith("evidence/_index.md"):
        a, b = source.decode("utf-8"), local.decode("utf-8")
        ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
        changes = [op for op in ops if op[0] != "equal"]
        # a cut that spans a line break shows as two deletions around the one
        # matched line break; merge deletions separated only by whitespace
        pieces = []
        for tag, i1, i2, _, _ in changes:
            if tag != "delete":
                pieces.append(None)
            elif pieces and pieces[-1] and a[pieces[-1][1]:i1].strip() == "":
                pieces[-1] = (pieces[-1][0], i2)
            else:
                pieces.append((i1, i2))
        print(f"     evidence page: {len(changes)} raw change(s); merged deletion "
              f"sizes {[p[1] - p[0] for p in pieces if p]} characters")
        check("X4. evidence page excerpt = pinned page less two cuts, no insertion",
              len(pieces) == 2 and all(pieces) and blob_id(source) == blob)
        check("X4. the first cut holds the verify/ link; the second ends the page",
              "verify/" in a[pieces[0][0]:pieces[0][1]]
              and a[pieces[1][1]:].strip() == "")
    elif path == "wiki/standing.md":
        rows = [line for line in source.decode("utf-8").splitlines()
                if line.startswith("| id |") or line.startswith("| --- |")
                or re.match(r"^\| L(325|327|329|330) \|", line)]
        check("X5. standing excerpt == pinned header and L325/L327/L329/L330 rows",
              local.decode("utf-8").splitlines() == rows and blob_id(source) == blob)
    else:
        check(f"X?. unrecognized manifest row: {path}", False)

recorded = {}
for line in (folder / "review" / "tmp" / "initial_hashes.txt").read_text().splitlines():
    blob, path = line.split(" ", 1)
    recorded[path] = blob
check("X6. every subject file has the blob id the reviewer recorded at its start",
      set(recorded) == listed
      and all(blob_id((subject / p).read_bytes()) == b for p, b in recorded.items()))

assignment = (folder / "assignment.md").read_text(encoding="utf-8")
docs = {name: show(name).decode("utf-8") for name in
        ("docs/verification.md", "docs/anatomy.md", "docs/approach_vetting.md")}
blocks = re.findall(r"<!-- verbatim: (\S+) ([^\n]*?) -->\n(.*?)<!-- end verbatim -->",
                    assignment, flags=re.S)
check("X7. the assignment carries nine verbatim blocks", len(blocks) == 9)


def normalize(text):
    return " ".join(text.split())


for doc, where, text in blocks:
    source = docs[doc]
    paragraphs = [p.strip("\n") for p in re.split(r"\n\s*\n", text) if p.strip()]
    exact = [p in source for p in paragraphs]
    reflowed = [normalize(p) in normalize(source) for p in paragraphs]
    contiguous = text.strip("\n") in source
    check(f"X7. {doc} {where[:60]}...: {sum(exact)}/{len(paragraphs)} paragraph(s) "
          f"byte-verbatim, {sum(reflowed)}/{len(paragraphs)} verbatim up to line "
          f"breaks; one contiguous span: {contiguous}", all(reflowed))

verification_flat = normalize(docs["docs/verification.md"])
for label, quote in (
        ("item 1", "A refutation charge: find a real error, a counterexample, an "
                   "unproved load-bearing step, or a failure from the audit "
                   "checklist. Agreement is not the goal. A surviving claim needs "
                   "a report that exhibits serious attacks."),
        ("item 2", "Each exact claim statement, its convention, and the full list "
                   "of ledger rows consumed by the frozen statement and proof. "
                   "Derive this list from the frozen bytes, including consequence "
                   "and schedule sentences; an author's summary is insufficient. "
                   "An omitted consumed row is an assignment defect that the "
                   "reviewer must disclose and the grader must resolve."),
        ("item 6", "How to check dependency standing at verdict filing. If a "
                   "dependency's grade is pending, either hold the verdict or "
                   "report both current and prospective readings so the grader "
                   "can apply the one warranted at integration.")):
    check(f"X8. {label} quotation occurs in the assignment and in verification.md",
          normalize(quote) in normalize(assignment) and normalize(quote) in verification_flat)

fenced = re.search(r"### 2.1 Exact statement.*?```text\n(.*?)```", assignment, flags=re.S)
l335_card = ("wiki/theory/g2_divergence/div/"
             "L335_circle_pinning_run_count_law/_index.md")
check("X9. section 2.1's fenced statement == the subject's statement excerpt",
      fenced is not None
      and fenced.group(1) == (subject / l335_card).read_text(encoding="utf-8"))

l335_dir = subject / "wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law"
cited = set()
for path in sorted(p for p in l335_dir.rglob("*") if p.is_file()):
    ids = set(re.findall(r"\bL\d+\b", path.read_text(encoding="utf-8")))
    cited |= ids
    print(f"     ids in {path.relative_to(subject)}: {sorted(ids, key=lambda s: int(s[1:]))}")
assigned = {"L325", "L327", "L329", "L330"}
check("X10. every id cited by the L335 files is L335, L3 (GUARD token) or listed",
      cited - {"L335", "L3"} <= assigned)

print("FAILURES: " + ", ".join(failures) if failures else "ALL CHECKS PASS")
sys.exit(1 if failures else 0)
