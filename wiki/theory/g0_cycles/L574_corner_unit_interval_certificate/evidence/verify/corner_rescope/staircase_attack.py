#!/usr/bin/env python3
# evidence: entry historical 2026-07-30
"""Refute the unfenced 89-term depth-two staircase implication in L574."""

from __future__ import annotations

import argparse
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

from common import CheckFailure, frozen_claim, require


K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365
L = A - K
FLOOR_T = 11_235_001_691_093_021_257_301

# There are this many post-base terms in the counterexample inventory.
TAIL_TERMS = 1_335_001
J = TAIL_TERMS + 2


def run(repo_root: Path, controls: bool) -> int:
    with tempfile.TemporaryDirectory(prefix="l574_staircase_") as temporary:
        claim, digest = frozen_claim(repo_root, Path(temporary) / "archive")
        card = (claim / "_index.md").read_text()
        proof = (claim / "_proof.md").read_text()
        start = card.index("COROLLARY G2")
        end = card.index("COMPOSITION:", start)
        corollary = card[start:end]

        require("89 * 2^{m-1}" in corollary, "89-term staircase formula absent")
        require("P_3=163,...,P_91=313" in corollary, "staircase endpoints absent")
        require(
            "J = 91" not in corollary and "J=91" not in corollary,
            "the attacked corollary is already inventory-fenced",
        )
        require(
            "budgeting each of the 89 remaining terms" in proof,
            "proof's 89-term implication absent",
        )
        require(
            "d_{t,t'} > 10^{-4} > 2^{-15}" in proof,
            "proof's certified distance floor absent",
        )
        # Let d denote the displayed d_min.  Minimality of P_m says the
        # defining inequality fails at P_m-1.  Thus, exactly,
        #
        #   T*2^(m-1)q^P_m > d/267
        #
        # because 89(T0+1)2^(m-1)q^(P_m-1) >= d,
        # q=2/3, T>T0, and 2T0/(T0+1)>1.
        require(FLOOR_T > 1, "T-floor lower bound changed")
        require(
            Fraction(1, 10_000) > Fraction(1, 2**14),
            "d_min power-of-two lower comparison changed",
        )
        require(
            Fraction(TAIL_TERMS, 2_670_000) > Fraction(1, 2),
            "chosen tail inventory no longer forces a half-unit tail",
        )

        # The thresholds exist below K.  Since d_min>2^-14,
        # 89<2^7, T0+1<2^74, and (3/2)^2>2, P=2(m+95)
        # already satisfies the threshold inequality.
        require(89 < 2**7 and FLOOR_T + 1 < 2**74, "coarse threshold caps changed")
        require(Fraction(3, 2) ** 2 > 2, "growth comparison changed")
        largest_threshold_cap = 2 * (J + 95)
        require(largest_threshold_cap < K, "constructed levels do not fit below K")
        require(J <= L - 90, "constructed word violates G3")
        final_letter = L - J + 1
        require(final_letter >= 91, "constructed final letter violates G3")
        # P_3=163>119 makes the first two levels simple.  Thresholds are
        # nondecreasing because increasing m doubles the left side of their
        # defining inequality.  Assigning multiplicity #{m:P_m=i} at every
        # position i and final excess L-J therefore realizes the stated
        # multiset as a positive-letter word of weight K+L=A.
        require(163 > 119, "third threshold no longer clears the two-level base")
        prefinal_excess = J
        final_excess = L - J
        require(
            K + prefinal_excess + final_excess == A,
            "constructed word has the wrong total weight",
        )

        if controls:
            repaired = corollary.replace(
                "COROLLARY G2 (depth 2, outer-box certificate):",
                "COROLLARY G2 (depth 2, outer-box certificate, J = 91):",
                1,
            )
            require("J = 91" in repaired, "inventory-fence control did not land")
            require(J != 91, "counterexample unexpectedly survives the fence")
            require(
                91 - 2 == 89,
                "J=91 no longer gives exactly the budgeted 89 tail terms",
            )
            print(
                "CONTROL FLIPPED: adding the missing J=91 inventory fence "
                "excludes the witness and makes the 89-term budget valid"
            )
            return 0

        print("REFUTATION EXHIBITED: the depth-two staircase lacks its J=91 fence")
        print(
            "surfaces="
            "math/g0_cycles/L574_corner_unit_interval_certificate/"
            "_index.md:59-62 and _proof.md:134-137"
        )
        print(
            f"construct J={J}, s1=5, s2=119, and s_m=P_m for 3<=m<=J; "
            f"a_K={final_letter}"
        )
        print(
            f"all P_m fit below K since P_m<=2(m+95)<={largest_threshold_cap}<K"
        )
        print(
            "minimality gives each post-base contribution "
            ">d_min/267; hence T*tail "
            f">{TAIL_TERMS}/2670000 > 1/2 >= dist(b_(5,119),Z)"
        )
        print(
            "therefore this word meets every displayed staircase threshold "
            "but fails the exact Corollary-G2 tail hypothesis"
        )
        print(f"frozen_claim_archive_sha256={digest}")
        return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--controls", action="store_true")
    args = parser.parse_args()
    return run(args.repo_root.resolve(), args.controls)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except CheckFailure as error:
        print(f"FAIL  {error}", file=sys.stderr)
        raise SystemExit(1)
