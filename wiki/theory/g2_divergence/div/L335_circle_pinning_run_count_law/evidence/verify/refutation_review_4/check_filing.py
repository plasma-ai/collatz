#!/usr/bin/env python3
"""Grade check: the filing of the L335 review's report.md.

Grader's check for the refutation review of
wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/ (statement
field, _proof.md, evidence/main.py), as frozen at 2026-11-11T00:28:46Z; graded
2026-11-11 (UTC) by a fresh-context grader.

The reviewer returned its report as text because the environment refused its
file write; the commissioner filed report.md from that text. This check shows:

  F1. report.md is byte-identical to the text between the BEGIN and END marker
      lines in the `problems` field of reviewer_return.json, with the marker
      lines' own line breaks removed (the text starts after the BEGIN line and
      ends with the line break before the END line);
  F2. each marker occurs exactly once, and nothing follows the END marker;
  F3. the returned `verdict` field and the report's Verdict section both carry
      the verdict words "refutation-failed" in full, and neither carries
      "refuted-as-stated" or "proof defective" as its verdict;
  F4. every file the return lists (other than the scratch folder) exists;
  F5. report.md and the three legs carry no 40- or 64-hex string (no commit,
      blob or digest), as the identity rule requires of filed files.

Run:  python3 -I -B check_filing.py <review_folder>
Exit 1 on any failure.
"""

import json
import re
import sys
from pathlib import Path

review = Path(sys.argv[1])
failures = []


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        failures.append(name)


returned = json.loads((review / "reviewer_return.json").read_text(encoding="utf-8"))
problems = returned["problems"]
begin = "===== BEGIN review/report.md ====="
end = "===== END review/report.md ====="

check("F2. BEGIN and END markers each occur once",
      problems.count(begin) == 1 and problems.count(end) == 1)
start = problems.index(begin) + len(begin)
stop = problems.index(end)
check("F2. nothing follows the END marker", problems[stop + len(end):] == "")
body = problems[start:stop]
check("F1. the returned text starts with the BEGIN line's line break",
      body.startswith("\n"))
filed = (review / "report.md").read_bytes()
check("F1. report.md == returned text between the markers (byte-exact)",
      body[1:].encode("utf-8") == filed)
print(f"     report.md: {len(filed)} bytes; returned text: "
      f"{len(body[1:].encode('utf-8'))} bytes")

report = filed.decode("utf-8")
verdict_section = report[report.index("## Verdict"):]
first_line = [line for line in verdict_section.splitlines()[1:] if line.strip()][0]
check("F3. report Verdict section opens with refutation-failed in full",
      first_line.startswith("**refutation-failed.**"))
check("F3. returned verdict field opens with refutation-failed in full",
      returned["verdict"].startswith("refutation-failed."))
check("F3. neither verdict surface claims refuted-as-stated or proof defective",
      "refuted-as-stated" not in first_line
      and "proof defective" not in first_line
      and "refuted-as-stated" not in returned["verdict"]
      and "proof defective" not in returned["verdict"])

listed = [Path(item.split(" ")[0]) for item in returned["files"]]
missing = [str(p) for p in listed if not p.name == "tmp" and not p.exists()
           and not str(p).endswith("/tmp/")]
check("F4. every listed file exists", not missing)
for p in missing:
    print(f"     missing: {p}")

hex_pattern = re.compile(r"\b[0-9a-f]{40}\b|\b[0-9a-f]{64}\b")
for name in ("report.md", "leg1_circle_complexity.py",
             "leg2_block_census.py", "leg3_counts_certificates.py"):
    text = (review / name).read_text(encoding="utf-8")
    check(f"F5. no 40/64-hex identity string in {name}",
          not hex_pattern.search(text))

print("FAILURES: " + ", ".join(failures) if failures else "ALL CHECKS PASS")
sys.exit(1 if failures else 0)
