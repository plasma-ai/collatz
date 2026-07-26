#!/usr/bin/env python3
"""Exact arithmetic checks for the proposed L544 filing.

L544 is principally a quotation of source registry row L400.  A machine leg
cannot define or verify the registry-only objects p_w, y*, lambda, or the
unlisted constraints (R1)--(R5).  This program checks only arithmetic asserted
in the filing's own voice:

1. the source label 1.7095 for 1/(log_2(3)-1) is a four-decimal floor, not a
   literal equality:

       1.7095 < 1/(log_2(3)-1) < 1.7096,

   reduced exactly to 3^17095 < 2^27095 and
   3^17096 > 2^27096;
2. for every integer depth a>=2,

       3/(5a^3) < 1/(a+1),

   by the exact polynomial inequality 5a^3>3a+3.  A scan through 100,000
   checks the displayed comparison, while the card gives the all-a proof
   5a^3>=20a>3a+3;
3. the quoted tax-gap arithmetic 123=3*41 at the +1 arrival sign-site.

All verdict paths use integers and ``Fraction`` only.  Runtime is below one
second.  Exit 0 means these arithmetic checks pass; it adds no warrant to the
quoted source-registry constraints or closures.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction

from tools import Checker, evidence_parser


def main() -> None:
    evidence_parser(
        "Verify L544's own arithmetic: the exact 1.7095/1.7096 "
        "bracket for 1/(log2(3)-1), the depth-density comparison, "
        "and the 123=3*41 arrival-premium identity.",
    ).parse_args()
    checker = Checker()
    started = time.monotonic()

    checker.check(
        "1.7095 < 1/(log2(3)-1): 3^17095 < 2^27095",
        3**17095 < 2**27095,
    )
    checker.check(
        "1/(log2(3)-1) < 1.7096: 3^17096 > 2^27096",
        3**17096 > 2**27096,
    )

    scan_ok = all(
        Fraction(3, 5 * a**3) < Fraction(1, a + 1)
        for a in range(2, 100_001)
    )
    # These are finite shadows of the card's all-a domination:
    # for a>=2, a^2>=4, hence 5a^3>=20a, while 20a>3a+3.
    domination_samples = all(
        5 * a**3 >= 20 * a > 3 * a + 3 for a in range(2, 100_001)
    )
    checker.check(
        "3/(5a^3) < 1/(a+1), integer depths 2<=a<=100000",
        scan_ok and domination_samples,
    )
    checker.check(
        "density comparison boundary is nontrivial: it reverses at a=1",
        Fraction(3, 5) > Fraction(1, 2),
    )
    checker.check("+1 arrival tax gap: 123 = 3*41", 123 == 3 * 41)

    elapsed = time.monotonic() - started
    print("Quoted registry objects (R1)--(R5), p_w, y*, lambda: not machine-checked.")
    print(f"L544 arithmetic checks completed in {elapsed:.3f}s")
    sys.exit(checker.finish())


if __name__ == "__main__":
    main()
