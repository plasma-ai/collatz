#!/usr/bin/env python3
"""Mechanical checks for the pooled report skeleton and filed verdict slots."""

from __future__ import annotations

import re
from pathlib import Path


NODE = Path(__file__).resolve().parents[1]
REPORT = NODE / "report.md"
IDS = (
    "goc_T1_coset_clause_and_bridge",
    "goc_period32_boundary",
    "goc_T7_phase_cover_P1",
    "L647",
    "L582_record",
    "L643_L646",
)
PARTS = (
    "restatement",
    "checklist",
    "weakest steps",
    "strongest attack",
    "dependency check",
    "verdict",
)
VERDICTS = ("refutation-failed", "refuted-as-stated")
FILED_LOTS = 4


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    expected_headings = [
        f"## Lot {number} ({lot_id}) — {part}"
        for number, lot_id in enumerate(IDS, 1)
        for part in PARTS
    ] + ["## Independence", "## Harness index"]
    actual_headings = [line for line in text.splitlines() if line.startswith("## ")]
    assert actual_headings == expected_headings, "mandated H2 skeleton mismatch"

    for number, lot_id in enumerate(IDS, 1):
        start = text.index(f"## Lot {number} ({lot_id}) — restatement")
        end = (
            text.index(f"## Lot {number + 1} ({IDS[number]}) — restatement", start)
            if number < len(IDS)
            else text.index("## Independence", start)
        )
        body = text[start:end]
        count = sum(body.count(word) for word in VERDICTS)
        assert count == (1 if number <= FILED_LOTS else 0), (
            number,
            "wrong verdict-token count",
            count,
        )
        if number <= FILED_LOTS:
            checklist_start = body.index(
                f"## Lot {number} ({lot_id}) — checklist"
            )
            checklist_end = body.index(
                f"## Lot {number} ({lot_id}) — weakest steps",
                checklist_start,
            )
            checklist = body[checklist_start:checklist_end]
            numbering = [
                int(value)
                for value in re.findall(r"^\s*(\d+)\. \*\*", checklist, re.M)
            ]
            assert numbering == list(range(1, 17)), (
                number,
                "checklist numbering mismatch",
                numbering,
            )

    # Backtick-delimited harness file references without spaces must resolve.
    references = re.findall(r"`(harness/[^`\n]+)`", text)
    missing = [
        reference
        for reference in references
        if " " not in reference and not (NODE / reference).exists()
    ]
    assert not missing, ("missing harness paths", missing)
    indexed = {reference for reference in references if " " not in reference}
    actual = {
        str(path.relative_to(NODE))
        for path in (NODE / "harness").rglob("*")
        if path.is_file()
    }
    assert actual <= indexed, ("unindexed harness files", sorted(actual - indexed))

    print("PASS report skeleton: 38 exact H2 headings")
    print("PASS filed verdict tokens: lots 1-4 exactly one; lots 5-6 zero")
    print("PASS checklist numbering: 1..16 for lots 1-4")
    print("PASS every harness file is indexed and every indexed path exists")


if __name__ == "__main__":
    main()
