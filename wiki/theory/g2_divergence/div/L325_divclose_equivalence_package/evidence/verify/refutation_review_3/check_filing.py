#!/usr/bin/env python3
"""Grader check: is review/report.md the reviewer's returned report, verbatim?

The filing note says report.md was filed from the `summary` field of
reviewer_return.json, "from the report's title line '# L325 Refutation
Review' to the field's end, adding only a final newline". This program
checks exactly that claim, byte for byte, and also checks that every file
the reviewer's return lists exists in the folder.

Usage: python3 -I check_filing.py <review_folder>
Exit 0 iff report.md == summary[title:] + "\n" and every listed file exists.
"""

import json
import os
import sys

review = sys.argv[1]
failures = []

with open(os.path.join(review, "reviewer_return.json"), encoding="utf-8") as handle:
    record = json.load(handle)
with open(os.path.join(review, "report.md"), "rb") as handle:
    filed = handle.read()

summary = record["summary"]
title = "# L325 Refutation Review"
start = summary.find(title)
print(f"title occurrences in summary: {summary.count(title)}; offset {start}")
if summary.count(title) != 1:
    failures.append("title line is not unique in the returned summary")

expected = (summary[start:] + "\n").encode("utf-8")
print(f"report.md bytes: {len(filed)}; expected bytes: {len(expected)}")
if filed == expected:
    print("report.md == summary[title:] + newline: byte-identical")
else:
    failures.append("report.md differs from the returned text")
    for index, (a, b) in enumerate(zip(filed, expected)):
        if a != b:
            print(f"first difference at byte {index}")
            break

preamble = summary[:start]
print(f"preamble before title: {len(preamble)} characters (not filed; "
      "a summary plus the separator line)")

for path in record["files"]:
    name = os.path.relpath(path, record["folder"])
    present = os.path.isfile(os.path.join(review, name))
    print(f"listed file {name}: {'present' if present else 'MISSING'}")
    if not present:
        failures.append(f"listed file missing: {name}")

extra = sorted(
    os.path.relpath(os.path.join(root, name), review)
    for root, _, names in os.walk(review)
    for name in names
)
print("folder contents:", ", ".join(extra))

if failures:
    print("FAIL:", "; ".join(failures))
    sys.exit(1)
print("PASS: filing is verbatim")
