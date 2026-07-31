#!/usr/bin/env python3
"""Exhibit the two frozen checker-coverage mismatches in lot 2."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REL = Path(
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse"
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument(
        "--control", choices=("none", "repaired"), default="none"
    )
    args = parser.parse_args()
    root = Path(args.frozen_root)
    page = (root / REL / "selector_reduction.md").read_text()
    reduction = (
        root / REL / "evidence/depth_free/selector_reduction.py"
    ).read_text()
    theorem = (root / REL / "selector_theorem.md").read_text()
    selector = (
        root / REL / "evidence/depth_free/selector_certify.py"
    ).read_text()

    assert (
        "exact `bit_length` for **every** `0 <= r < j <= 13`" in page
    )
    assert "costs three\nbits, not the two" in page
    assert (
        "The exact direct tables have zero\nletter-valid hits in both conventions."
        in theorem
    )

    decimal_type = "Dec" + "imal"
    validation = reduction[
        reduction.index(f"worst = {decimal_type}(0)") : reduction.index(
            f"worstD = {decimal_type}(0)"
        )
    ]
    match = re.search(
        r"for j in range\((\d+),\s*(\d+)\):\s*"
        r"for r in range\((\d+),\s*j - 1\):",
        validation,
    )
    assert match, "could not locate frozen validation loops"
    j_lo, j_hi, r_lo = map(int, match.groups())
    actual = {
        (r, j)
        for j in range(j_lo, j_hi)
        for r in range(r_lo, j - 1)
    }
    # The prose literally says 0 <= r < j <= 13.  Even under the more
    # charitable size-lemma domain r <= j-2, its loop is still incomplete.
    expected_literal = {
        (r, j)
        for j in range(1, 14)
        for r in range(0, j)
    }
    expected_size_domain = {
        (r, j)
        for j in range(2, 14)
        for r in range(0, j - 1)
    }
    missing_literal = sorted(expected_literal - actual)
    missing_size_domain = sorted(expected_size_domain - actual)
    coverage_gap = bool(missing_size_domain)
    stale_plus_two = (
        "E_A > log2 K_{r,j} + b + 2 - log2|D_j|" in reduction
        and f"{decimal_type}(b + 2)" in reduction
    )
    census_gate_gap = (
        "zero letter-valid hits in both conventions" not in selector
        and '"5_census_conventions"' in selector
    )

    if args.control == "repaired":
        # Planted repair: model precisely the three missing gates.  A finding
        # leg must turn nonzero when its target defects are absent.
        missing_literal = []
        missing_size_domain = []
        coverage_gap = False
        stale_plus_two = False
        census_gate_gap = False

    print(
        "VALIDATION_COVERAGE:",
        f"literal_claimed_pairs={len(expected_literal)}",
        f"charitable_size_domain_pairs={len(expected_size_domain)}",
        f"executed_pairs={len(actual)}",
        f"literal_missing={missing_literal}",
        f"size_domain_missing={missing_size_domain}",
    )
    print(
        "EXACT_WITNESS:",
        "(r,j)=(0,2) is claimed but the frozen loops start at j=4,r=1",
    )
    print("STALE_PLUS_TWO_IN_DRIVER:", stale_plus_two)
    print("ZERO_HIT_CLAUSE_HAS_EXIT_GATE:", not census_gate_gap)

    findings = coverage_gap and stale_plus_two and census_gate_gap
    if findings:
        print(
            "EVIDENCE COVERAGE FINDING EXHIBITED: the runnable notes overstate "
            "coverage, retain +2, and leave the zero-hit clause ungated."
        )
        return 0
    print("NO EVIDENCE COVERAGE FINDING: planted repair removed the defects.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
