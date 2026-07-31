#!/usr/bin/env python3
"""Mechanical completeness check for the verifier report and result artifacts."""

from __future__ import annotations

import json
from pathlib import Path


def main() -> int:
    harness = Path(__file__).resolve().parent
    report = harness.parent / "verify_report.md"
    record = harness.parent.parent / "RECORD.md"
    text = report.read_text()
    headings = ["## Header block", "## Independence", "## Verdicts"]
    for n in range(1, 9):
        headings += [
            f"## C{n} (a) restatement", f"## C{n} (b) checklist verdicts",
            f"## C{n} (c) weakest steps", f"## C{n} (d) strongest attack",
            f"## C{n} (e) dependency check",
        ]
    assert all(h in text for h in headings)
    for n in range(1, 9):
        chunk = text.split(f"## C{n} (b) checklist verdicts", 1)[1].split(
            f"## C{n} (c) weakest steps", 1)[0]
        rows = [line for line in chunk.splitlines()
                if line.startswith("| ") and not line.startswith("|---")]
        assert len(rows) - 1 == 16, (n, len(rows) - 1)
        verdict_chunk = text.split("## Verdicts", 1)[1]
        lines = [line for line in verdict_chunk.splitlines() if line.startswith(f"- **C{n} —")]
        assert len(lines) == 1
        assert ("refutation-failed" in lines[0]) ^ ("refuted-as-stated" in lines[0])
    assert "report/verify_report.md" in record.read_text()
    l315 = json.loads((harness / "l315_result.json").read_text())
    l568 = json.loads((harness / "l568_result.json").read_text())
    mutations = json.loads((harness / "mutation_result.json").read_text())
    assert l315["status"] == l568["status"] == "PASS"
    assert l315["nonsingleton_stopping_counterexample"]["E_J"] == [0, 1]
    assert mutations["all_killed"] is True
    print("REPORT AND HARNESS CONTRACT: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
