#!/usr/bin/env python3
"""Exhibit the frozen checker's unwatched exact-discrepancy clause."""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from pathlib import Path


RELATIVE_CHECKER = Path(
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse/evidence/depth_free/"
    "s1_size_lemma_check.py"
)
WEAK_GATE = "if not (-1.0 < mn and mx < 1.0):"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument("--control", choices=["exact_gate"])
    args = parser.parse_args()
    source_path = Path(args.frozen_root) / RELATIVE_CHECKER
    source = source_path.read_text()
    carrier_found = WEAK_GATE in source

    # An exact rational discrepancy accepted by the frozen gate but forbidden
    # by the page's claimed upper edge d < alpha-1.  Since 3^5 < 2^8,
    # alpha=log_2(3)<8/5, so alpha-1<3/5<9/10.
    d = Fraction(9, 10)
    weak_accepts = Fraction(-1) < d < Fraction(1)
    exact_rejects = pow(3, 5) < (1 << 8) and d > Fraction(3, 5)
    implemented_gate_accepts = weak_accepts
    if args.control == "exact_gate":
        # Planted repair: if the gate were the exact claimed predicate, the
        # exhibited unwatched-clause defect would disappear.
        implemented_gate_accepts = not exact_rejects
    defect_detected = (
        carrier_found and implemented_gate_accepts and exact_rejects
    )

    print(
        f"[{'PASS' if carrier_found else 'FAIL'}] frozen weak-gate carrier "
        f"found at {RELATIVE_CHECKER}"
    )
    print(
        f"[{'PASS' if implemented_gate_accepts else 'FAIL'}] "
        f"{'simulated exact' if args.control else 'weak'} gate accepts d=9/10"
    )
    print(
        f"[{'PASS' if exact_rejects else 'FAIL'}] exact claimed upper edge "
        "rejects d=9/10, because alpha-1<3/5"
    )
    print(
        f"[{'PASS' if defect_detected else 'FAIL'}] evidence-clause gap "
        "is exhibited"
    )
    print(
        "ARITHMETIC MODEL: source-byte carrier check plus exact rational and "
        "integer-power comparisons; no floats."
    )
    return 0 if defect_detected else 1


if __name__ == "__main__":
    sys.exit(main())
