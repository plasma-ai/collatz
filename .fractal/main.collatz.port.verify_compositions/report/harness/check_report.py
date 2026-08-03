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
    assert "nonsingleton_stopping_counterexample" not in l315
    assert l315["theorem6_both_continuations"]["tested_sizes"] == [3, 4, 5, 6]
    tight = l315["k2_dropper_census"]["tight_boundary_counterexample"]
    assert tight["E_J"] == [5, 6]
    assert tight["keeper_readings"] == 0
    assert tight["singleton_readings"] == 4
    assert tight["all_extensions_singleton"] is True
    assert "**C4 — refuted-as-stated" in text.split("## Verdicts", 1)[1]
    assert not any(word in text.split("## Verdicts", 1)[1]
                   for word in ("verdict withheld", "re-pose pending"))
    assert mutations["all_killed"] is True
    print("REPORT AND HARNESS CONTRACT: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
