#!/usr/bin/env python3
"""Mechanical checks for the wave-5 verifier report contract."""

from __future__ import annotations

import argparse
from pathlib import Path


EXPECTED_H2 = [
    "## Header block",
    "## Independence",
    "## Lot A claim KAPPA — (a)–(e)",
    "## Lot A — disjoint reproduction leg",
    "## Lot A — verdicts",
    "## Lot B claim WELDMIN — (a)–(e)",
    "## Lot B — disjoint reproduction leg",
    "## Lot B — verdicts",
    "## Lot C claim FIFTH — (a)–(e)",
    "## Lot C — disjoint reproduction leg",
    "## Lot C — verdicts",
    "## Lot D claim DICHOTOMY — (a)–(e)",
    "## Lot D — disjoint reproduction leg",
    "## Lot D — verdicts",
    "## Attacks that failed",
    "## Verdict summary",
]

AUDIT_MODES = [
    "“almost all” quietly upgraded to “all”",
    "induction that presupposes termination",
    "probabilistic or averaging heuristics presented as proofs",
    "circular use of a statement equivalent to Collatz",
    "exceptional sets dropped from density arguments",
    "2-adic conjugacy misuse",
    "finite verification cited beyond base-case coverage",
    "relaxed/averaged convergence substituted for the actual orbit",
    "Model-class transport instead of entailment",
    "Uniformity over an infinite family from finitely many instances",
    "Consequence sentences are claim surfaces",
    "Sequence quantifiers carry inventory bounds",
    "Reproducibility notes are claims",
    "Verdict words spelled in full",
    "Certified-bracket functions fail loudly",
    "A harness leg with no failing input is decoration",
]

EXPECTED_VERDICTS = {
    "A": "refuted-as-stated",
    "B": "refutation-failed",
    "C": "refutation-failed",
    "D": "refuted-as-stated",
}


def section(text: str, start: str, end: str | None) -> str:
    left = text.index(start)
    right = text.index(end, left) if end is not None else len(text)
    return text[left:right]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    text = args.report.read_text(encoding="utf-8")

    h2 = [line for line in text.splitlines() if line.startswith("## ")]
    assert h2 == EXPECTED_H2, (h2, EXPECTED_H2)
    assert "078a0492eb6911dc3263b4f392ff34aa1f0e526e" in text
    assert "**Inbox-arrival UUIDs:\nnone.**" in text
    assert "subscription table was empty" in text

    for lot, verdict in EXPECTED_VERDICTS.items():
        claim_h2 = next(h for h in EXPECTED_H2 if h.startswith(f"## Lot {lot} claim "))
        disjoint_h2 = f"## Lot {lot} — disjoint reproduction leg"
        claim = section(text, claim_h2, disjoint_h2)
        for label in "(a)", "(b)", "(c)", "(d)", "(e)":
            assert claim.count(f"### {label}") == 1, (lot, label)
        rows = [
            line.split("|")[1].strip()
            for line in claim.splitlines()
            if line.startswith("|") and "**" in line and not line.startswith("|---")
        ]
        assert rows == AUDIT_MODES, (lot, rows)

        verdict_h2 = f"## Lot {lot} — verdicts"
        next_h2_index = EXPECTED_H2.index(verdict_h2) + 1
        next_h2 = (
            EXPECTED_H2[next_h2_index]
            if next_h2_index < len(EXPECTED_H2)
            else None
        )
        verdict_section = section(text, verdict_h2, next_h2)
        assert verdict in verdict_section, (lot, verdict)

    assert "RF" not in text
    print("REPORT_CONTRACT_PASS")


if __name__ == "__main__":
    main()
