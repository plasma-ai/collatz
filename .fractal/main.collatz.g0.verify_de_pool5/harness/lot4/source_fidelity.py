#!/usr/bin/env python3
"""Pin the H4 checker-description mismatch and obstruction scope gap."""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from pathlib import Path


DOOR = Path(
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse"
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument(
        "--control", choices=("repair_h4_description", "qualify_obstruction")
    )
    args = parser.parse_args()
    root = Path(args.frozen_root)

    h4_page = (root / DOOR / "h4_level_free.md").read_text()
    h4_checker = (
        root / DOOR / "evidence/depth_free/h4_level_free_check.py"
    ).read_text()
    if args.control == "repair_h4_description":
        # A planted page repair through the real source-comparison path:
        # replace the false attribution by the checker's actual scope rather
        # than merely adding detector tokens to the checker.
        old = (
            "Independently confirmed on the live ladder: the congruence and "
            "both valuations\n"
            "hold exactly at (6,8), (6,9), (8,10), (8,11), (8,12), (8,13) "
            "(v_2(X) = 84,\n"
            "v_2(Y) = 168 at r = 6; 1054 and 2108 at r = 8); the two shape "
            "inventories are\n"
            "the unique global solutions by exhaustive enumeration over all "
            "seams; and the\n"
            "exception is real on log_2 3 at **(r,j) = (13,15)** with "
            "**A = 190555** exactly,\n"
            "tie active, 3A <= q_j − 2, floor = **−p_13 = −301994**, and "
            "(W), (G) both\n"
            "holding. The low-slice claim was tested level-free: of 498 "
            "formal u_1 = u_2 rows\n"
            "in a 1200-seam window of the level-9 word, all 498 are the "
            "adjacent (+1,−1)\n"
            "pattern and all 498 are letter-invalid."
        )
        new = (
            "The cited checker confirms the congruence and both valuations "
            "at (6,8),\n"
            "(8,11), (8,12), and (13,16), the shape rows at (6,8) and "
            "(8,10), and\n"
            "the live exception at (13,15). Its separate synthetic "
            "low-slice census has\n"
            "40 formal ties among 51 seams, all letter-invalid."
        )
        if old not in h4_page:
            raise RuntimeError("frozen H4 attribution paragraph not found")
        h4_page = h4_page.replace(old, new, 1)
    normalized_checker = h4_checker.replace(" ", "")
    six_pairs = (
        "(6,8)",
        "(6,9)",
        "(8,10)",
        "(8,11)",
        "(8,12)",
        "(8,13)",
    )
    page_claims_six = all(pair in h4_page for pair in six_pairs)
    checker_carries_six = all(
        pair in normalized_checker for pair in six_pairs
    )
    page_claims_census = (
        "498 formal" in h4_page and "1200-seam" in h4_page
    )
    checker_carries_census = (
        "498" in h4_checker and "1200" in h4_checker
    )
    h4_mismatch = (
        page_claims_six
        and page_claims_census
        and (not checker_carries_six or not checker_carries_census)
    )
    print(
        "H4 attribution: "
        f"page_six={page_claims_six}, checker_six={checker_carries_six}, "
        f"page_498/1200={page_claims_census}, "
        f"checker_498/1200={checker_carries_census}"
    )

    obstruction = (
        root / DOOR / "selector_l328_obstruction.md"
    ).read_text()
    if args.control == "qualify_obstruction":
        obstruction = obstruction.replace(
            "Then **no argument whose\n"
            "Diophantine input is the L328 measure together with a finite "
            "prefix",
            "Then **for a prefix whose digits are all at most 358, no "
            "argument whose\n"
            "Diophantine input is the L328 measure together with that "
            "finite prefix",
            1,
        )
    broad = (
        "Then **no argument whose\n"
        "Diophantine input is the L328 measure together with a finite prefix"
        in obstruction
    )
    qualified_only = (
        "Precisely, for every n whose prefix digits are all at most 358"
        in obstruction
    )
    proof_chain = (
        "A+2) q^2) >= 1/(360 q^(14.3))" in obstruction
        and "A = max(prefix, 2)" in obstruction
    )
    # Outside the precise A<=358 range, the displayed uniform implication
    # already fails at A=359,q=1.
    arithmetic_witness = Fraction(1, 361) < Fraction(1, 360)
    obstruction_gap = (
        broad and qualified_only and proof_chain and arithmetic_witness
    )
    print(
        "obstruction scope: "
        f"unqualified_statement={broad}, "
        f"proof_has_358_qualifier={qualified_only}, "
        f"uniform_chain_present={proof_chain}, "
        f"A=359,q=1 gives 1/361<1/360={arithmetic_witness}"
    )

    finding = h4_mismatch and obstruction_gap
    if finding:
        print(
            "SOURCE-FIDELITY FINDINGS: the H4 page attributes six valuation "
            "pairs and a 498/1200 census to a checker that carries neither "
            "surface, and the obstruction's unqualified finite-prefix "
            "sentence is proved only under the stated <=358 digit bound."
        )
        return 0
    print("SOURCE-FIDELITY FINDING SET ABSENT AFTER PLANTED SOURCE REPAIR")
    return 1


if __name__ == "__main__":
    sys.exit(main())
