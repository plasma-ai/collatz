#!/usr/bin/env python3
"""Mechanical contract check for the two-claim verification report.

This checks report structure and verdict vocabulary, not mathematical truth.
All checks are explicit and active under ``python -O``.  The output directory
is caller-controlled and defaults beside this script.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
DEFAULT_REPORT = HERE / "component_report.md"


class Failure(RuntimeError):
    pass


def require(condition: bool, label: str, passed: list[str]) -> None:
    if not condition:
        raise Failure(label)
    passed.append(label)


def claim_section(text: str, lot: int, claim: str) -> str:
    marker = f"## Subject {lot} claim {claim} — (a)–(e)"
    start = text.find(marker)
    if start < 0:
        raise Failure(f"missing section {marker}")
    next_heading = text.find("\n## ", start + len(marker))
    return text[start : len(text) if next_heading < 0 else next_heading]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument(
        "--output-dir", type=Path, default=HERE / "grading_output"
    )
    args = parser.parse_args(argv)
    text = args.report.read_text()
    passed: list[str] = []
    expected = {
        (1, "1a"): "refutation-failed",
        (1, "1b"): "refutation-failed",
        (1, "1c"): "refutation-failed",
        (1, "1d"): "refutation-failed",
        (1, "1e"): "refutation-failed",
        (1, "1f"): "refuted-as-stated",
        (2, "2a"): "refutation-failed",
        (2, "2b"): "refutation-failed",
        (2, "2c"): "refutation-failed",
        (2, "2d"): "refutation-failed",
    }

    try:
        require("## Header block" in text, "header block present", passed)
        require("## Independence" in text, "independence section present", passed)
        independence = text.split("## Independence", 1)[1].split("\n## ", 1)[0]
        for number in range(1, 5):
            require(
                re.search(rf"(?m)^{number}\. ", independence) is not None,
                f"independence fact {number} present",
                passed,
            )
        require(
            "pre-adjudication term" in independence,
            "moved merge-base disposition recorded",
            passed,
        )
        require(
            "without consuming author communications or other agents' output"
            in independence
            and re.search(r"without\s+delegating the audit", independence)
            is not None,
            "communication isolation and independent execution recorded",
            passed,
        )

        part_markers = (
            "**(a) Restatement.**",
            "**(b) Checklist verdicts.**",
            "**(c) Weakest steps re-derived.**",
            "**(d) Strongest attack",
            "**(e) Dependency check.**",
        )
        for (lot, claim), verdict in expected.items():
            section = claim_section(text, lot, claim)
            for marker in part_markers:
                require(
                    marker in section,
                    f"{claim}: contract part {marker} present",
                    passed,
                )
            require(
                f"**Claim verdict: {verdict}.**" in section,
                f"{claim}: full verdict word is {verdict}",
                passed,
            )
            require(
                "Consequence sentences are claim surfaces" in section,
                f"{claim}: consequence-surface checklist answered",
                passed,
            )
            require(
                "Sequence quantifiers carry inventory bounds" in section,
                f"{claim}: inventory-bound checklist answered",
                passed,
            )
            require(
                "Reproducibility notes are claims" in section,
                f"{claim}: reproducibility checklist answered",
                passed,
            )
            require(
                "A harness leg with no failing input is decoration" in section,
                f"{claim}: mutation-sensitivity checklist answered",
                passed,
            )

        require(
            "## Subject 1 — disjoint reproduction leg" in text
            and "integer_orbits_independent.py" in text,
            "subject 1 disjoint route named",
            passed,
        )
        require(
            "## Subject 2 — disjoint reproduction leg" in text
            and "disjoint_verifier.py" in text,
            "subject 2 disjoint route named",
            passed,
        )
        require(
            "## Subject 1 — verdicts" in text and "## Subject 2 — verdicts" in text,
            "both verdict tables present",
            passed,
        )
        require(
            "## Attacks that failed" in text,
            "failed attacks recorded",
            passed,
        )
        require(
            "No claim has been promoted" in text,
            "tier honesty sentence present",
            passed,
        )
        require(
            text.count("**Claim verdict: refutation-failed.**") == 9,
            "exactly nine refutation-failed claim verdicts",
            passed,
        )
        require(
            text.count("**Claim verdict: refuted-as-stated.**") == 1,
            "exactly one refuted-as-stated claim verdict",
            passed,
        )
    except Failure as exc:
        print(f"GRADING CONTRACT FAILED: {exc}", file=sys.stderr)
        return 1

    args.output_dir.mkdir(parents=True, exist_ok=True)
    result = args.output_dir / "results.json"
    result.write_text(
        json.dumps(
            {
                "report": str(args.report),
                "claims_checked": len(expected),
                "contract_checks": len(passed),
                "expected_verdicts": {
                    claim: verdict
                    for (_, claim), verdict in expected.items()
                },
                "passed_checks": passed,
                "verdict": "pass",
            },
            indent=2,
        )
        + "\n"
    )
    print(
        f"REPORT CONTRACT: PASS ({len(expected)} claims, "
        f"{len(passed)} structural checks)"
    )
    print("VERDICT INVENTORY: 9 refutation-failed; 1 refuted-as-stated")
    print(f"wrote {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
