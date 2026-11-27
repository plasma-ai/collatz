"""Filing-fidelity check for the L610 refutation review (grader leg).

Checks that review/report.md is byte-identical to the text between the lines
'===== BEGIN report.md =====' and '===== END report.md =====' in the
`problems` field of review/reviewer_return.json, apart from the one final
newline the filing note says the commissioner added. Also checks that every
file the reviewer's return lists exists in review/, and that review/ holds
nothing beyond those files, report.md, reviewer_return.json and filing_note.md.

Audited paths (grader examination 2026-11-11 UTC):
  review/report.md, review/reviewer_return.json, review/filing_note.md

Rerun from the L610 folder:  nice -n 10 python3 -I grade/filing_check.py
Expected runtime: under one second. Exits 1 on any failure.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REVIEW = os.path.join(HERE, "..", "review")
BEGIN = "===== BEGIN report.md ====="
END = "===== END report.md ====="

failures = 0


def check(name, ok, detail=""):
    """Print a PASS/FAIL line and count failures."""
    global failures
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok:
        failures += 1


with open(os.path.join(REVIEW, "reviewer_return.json"), "rb") as fh:
    ret = json.loads(fh.read().decode("utf-8"))
with open(os.path.join(REVIEW, "report.md"), "rb") as fh:
    filed = fh.read()

problems = ret["problems"]
check("one BEGIN marker", problems.count(BEGIN) == 1)
check("one END marker", problems.count(END) == 1)
i = problems.index(BEGIN) + len(BEGIN)
j = problems.index(END)
body = problems[i:j]
# The returned text puts a newline after BEGIN and before END
body_stripped = body[1:] if body.startswith("\n") else body
body_stripped = body_stripped[:-1] if body_stripped.endswith("\n") else body_stripped
expected = (body_stripped + "\n").encode("utf-8")
check("report.md == returned text + final newline", filed == expected,
      "filed %d bytes, expected %d bytes" % (len(filed), len(expected)))
check("report.md ends with exactly one newline",
      filed.endswith(b"\n") and not filed.endswith(b"\n\n"))
check("text after END marker is empty", problems[j + len(END):].strip() == "")

listed = sorted(os.path.basename(p) for p in ret["files"])
for name in listed:
    check("listed file present: " + name, os.path.isfile(os.path.join(REVIEW, name)))
allowed = set(listed) | {"report.md", "reviewer_return.json", "filing_note.md"}
present = sorted(os.listdir(REVIEW))
extra = [p for p in present if p not in allowed]
check("no unlisted files in review/", not extra, ", ".join(extra))
check("return folder field names review/",
      os.path.realpath(ret["folder"]) == os.path.realpath(REVIEW))

# The verdict field and the report's Verdict section carry the same verdict words
check("verdict field opens with 'refutation-failed.'",
      ret["verdict"].startswith("refutation-failed."))
check("report Verdict section carries 'refutation-failed.'",
      b"## Verdict\n\n**refutation-failed.**" in filed)
check("report never abbreviates the verdict", b" RF " not in filed and b"(RF)" not in filed)

print("%d failure(s)" % failures)
sys.exit(1 if failures else 0)
