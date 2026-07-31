#!/usr/bin/env python3
"""Audit frozen reproducibility claims against outputs produced in this pass.

Inputs are explicit so the harness remains runnable after re-extracting the
pinned trees and rerunning their documented commands.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def require(pattern: str, text: str, label: str) -> re.Match[str]:
    match = re.search(pattern, text)
    if not match:
        raise AssertionError(f"missing {label}: pattern={pattern!r}")
    return match


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lot1-evidence-index", type=Path, required=True)
    parser.add_argument("--lot1-mantissa-stdout", type=Path, required=True)
    parser.add_argument("--lot1-mantissa-json", type=Path, required=True)
    parser.add_argument("--lot2-evidence-index", type=Path, required=True)
    parser.add_argument("--lot2-lead", type=Path, required=True)
    parser.add_argument("--lot2-report-json", type=Path, required=True)
    args = parser.parse_args()

    lot1_index = args.lot1_evidence_index.read_text()
    lot1_stdout = args.lot1_mantissa_stdout.read_text()
    lot1_payload = json.loads(args.lot1_mantissa_json.read_text())
    lot2_index = args.lot2_evidence_index.read_text()
    lot2_lead = args.lot2_lead.read_text()
    lot2_report_text = args.lot2_report_json.read_text()

    # Pinned prose advertises these exact default-command counts.
    for advertised in ("8,000 hops", "270 words", "231,672 odd seeds"):
        if advertised not in lot1_index:
            raise AssertionError(f"pinned Lot 1 index no longer has {advertised!r}")
    actual_hops = int(
        require(r"A  orbit hops re-derived: ([0-9]+)", lot1_stdout, "Lot 1 hops")
        .group(1)
    )
    words_match = require(
        r"B  words exhausted by ORBIT walk: ([0-9]+)  odd seeds: ([0-9]+)",
        lot1_stdout,
        "Lot 1 word/seed counts",
    )
    actual_words, actual_seeds = map(int, words_match.groups())
    lot1_mismatch = {
        "hops": {"advertised": 8000, "actual": actual_hops},
        "words": {"advertised": 270, "actual": actual_words},
        "odd_seeds": {"advertised": 231672, "actual": actual_seeds},
    }
    assert all(row["advertised"] != row["actual"] for row in lot1_mismatch.values())

    # The output self-label says "no floats", but its verdict report contains a
    # binary float at I_seed_counting.bound.
    arithmetic_label = lot1_payload["arithmetic"]
    bound_value = lot1_payload["I_seed_counting"]["bound"]
    assert arithmetic_label == "exact int/Fraction, no floats"
    assert isinstance(bound_value, float)

    # The pinned Lot 2 index says every number on the lead is printed or
    # written.  Confirm the lead contains the numbers, then exhibit several
    # that are absent from the only report JSON produced by its sole driver.
    claim_sentence = "Every number the lead states is printed or written"
    assert claim_sentence in lot2_index
    expected_tokens = (
        "2995",
        "16326",
        "16324",
        "1.49",
        "3.49",
        "49.4%",
        "25.2%",
        "13.1%",
        "12.4%",
        "2^{-13.58}",
    )
    for token in expected_tokens:
        assert token in lot2_lead, f"pinned lead missing measurement token {token}"
    absent = [token for token in expected_tokens if token not in lot2_report_text]
    assert absent == list(expected_tokens)

    print("REPRODUCIBILITY CLAIM AUDIT")
    print(
        "LOT 1 MISMATCH: advertised/actual hops="
        f"8000/{actual_hops}, words=270/{actual_words}, "
        f"odd seeds=231672/{actual_seeds}"
    )
    print(
        "LOT 1 ARITHMETIC-LABEL MISMATCH: label='"
        f"{arithmetic_label}', JSON bound has Python type float and value "
        f"{bound_value!r}"
    )
    print(
        "LOT 2 MISSING OUTPUT TOKENS: "
        + ", ".join(absent)
        + "; evidence/_index.md claims every lead number is emitted"
    )
    print("ALL THREE REPRODUCIBILITY DEFECTS EXHIBITED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
