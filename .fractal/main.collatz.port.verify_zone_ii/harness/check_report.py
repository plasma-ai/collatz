#!/usr/bin/env python3
"""Mechanical report-contract precheck."""

from __future__ import annotations

import re
from pathlib import Path


NODE = Path(__file__).resolve().parent.parent
REPORT = NODE / "memory/report.md"


def main() -> int:
    text = REPORT.read_text()
    expected = ["## Header block", "## Independence"]
    labels = {
        "a": "restatement",
        "b": "checklist verdicts",
        "c": "weakest steps",
        "d": "strongest attack",
        "e": "dependency check",
    }
    for n in range(1, 8):
        for part in "abcde":
            expected.append(f"## C{n} ({part}) {labels[part]}")
    expected.append("## Verdicts")
    actual = [line for line in text.splitlines() if line.startswith("## ")]
    assert actual == expected, (actual, expected)

    for n in range(1, 8):
        start = text.index(f"## C{n} (b) checklist verdicts")
        end = text.index(f"## C{n} (c) weakest steps")
        bullets = [
            line for line in text[start:end].splitlines() if line.startswith("- **")
        ]
        assert len(bullets) == 16, (n, len(bullets))

    verdict_section = text[text.index("## Verdicts") :]
    verdicts = [
        line
        for line in verdict_section.splitlines()
        if re.match(r"\d+\. \*\*C\d+ — ", line)
    ]
    assert len(verdicts) == 7
    words = ("refutation-failed", "refuted-as-stated")
    assert all(sum(word in line for word in words) == 1 for line in verdicts)

    record = (NODE / "RECORD.md").read_text()
    assert ".fractal/main.collatz.port.verify_zone_ii/memory/report.md" in record
    required_harness = {
        "run_all.py",
        "bounded_run.py",
        "common.py",
        "c1_coordinate.py",
        "c2_s1.py",
        "c3_gap.py",
        "c4_s2.py",
        "c5_deep.py",
        "c6_census_pole.py",
        "c7_sibling.py",
        "author_gate_attack.py",
        "README.md",
    }
    present = {path.name for path in (NODE / "harness").iterdir() if path.is_file()}
    assert required_harness <= present
    assert (NODE / "harness/logs/independent_run.status").read_text() == (
        "exit_status=0\n"
    )
    print(
        "report-contract precheck: PASS "
        "(38 exact H2 headings, 112 checklist verdicts, 7 final verdicts)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
