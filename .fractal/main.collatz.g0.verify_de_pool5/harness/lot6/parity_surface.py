#!/usr/bin/env python3
"""Exhibit the false perfect-matching/parity sentence in the addendum."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


REL = Path(
    "math/g0_cycles/L618_depth_m_collapse_identity/size_law_addendum.md"
)
OFFENDING = (
    "unique perfect matching (m odd) is the unique odd term -- `v_2 = 0` "
    "and `v_3 = 0`"
)
REPAIR = (
    "unique all-unmatched term is the unique odd term, while at odd m the "
    "unique perfect matching is separately the unique v_3-minimal term"
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument("--control", choices=["repair_matching_sentence"])
    args = parser.parse_args()
    page = (Path(args.frozen_root).resolve() / REL).read_text()
    normalized = " ".join(page.split())
    if args.control:
        normalized = normalized.replace(OFFENDING, REPAIR)
    if OFFENDING not in normalized:
        print(
            "PARITY-SURFACE VERDICT: FAIL — the false perfect-matching "
            "sentence is absent (the planted repair flipped the detector)"
        )
        return 1

    # The smallest nontrivial odd depth m=3 has path vertices {2,3}.
    # From the page's definitions for log2(3)'s digits:
    # A2=3, A3=3*(3^2+2^3)=51, B3=2^(2*3)=64.
    a2 = 3
    a3 = 3 * (3**2 + 2**3)
    b3 = 2 ** (2 * 3)
    all_unmatched = a3 * a2
    perfect_matching = b3
    k03 = all_unmatched + perfect_matching
    if not (
        all_unmatched == 153
        and all_unmatched % 2 == 1
        and perfect_matching == 64
        and perfect_matching % 2 == 0
        and k03 == 217
        and k03 % 2 == 1
        and perfect_matching % 3 != 0
        and all_unmatched % 3 == 0
    ):
        print("PARITY-SURFACE VERDICT: FAIL — internal witness arithmetic")
        return 1
    print(
        "PARITY-SURFACE FINDING: at (r,j,m)=(0,3,3), the perfect-matching "
        "term is B3=64 (even), while the unique odd term is the all-unmatched "
        "term A3*A2=51*3=153; K=217. The page's quoted sentence is false, "
        "although its v2 and v3 conclusions follow from two different terms."
    )
    print("PARITY-SURFACE VERDICT: PASS (finding exhibited)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
