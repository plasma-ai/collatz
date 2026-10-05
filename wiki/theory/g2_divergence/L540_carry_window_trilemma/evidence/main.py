#!/usr/bin/env python3
"""Exact finite checks for L540's CARRY-window displays.

What this checks
----------------
1. ``log2(3)-3/2 > 0`` by 3^2 > 2^3.
2. Its seven-place truncation
   0.0849625 <= log2(3)-3/2 < 0.0849626 by the same exact
   big-integer certificates used to state the comparison:
   3^80000 >= 2^126797 and 3^5000000 < 2^7924813.
3. For t(x)=v_2(x+1), t(2^k-1)=k on k=1..256.  This is the
   explicit 2-adic ramp toward the pole x=-1.
4. The positive T-cycle is 1 -> 2 -> 1, its odd point has t(1)=1,
   and hence belongs to every depth ceiling W_B={odd x:t(x)<=B},
   checked for B=1..256 (the all-B implication is immediate).

``h_inf=1.5056439`` and the existence of the entropy construction are named
registry data, not re-derived.  Every verdict path is exact integer
arithmetic.  Deterministic; expected runtime about two seconds.  Exit 0 means
these finite displays passed, not that registry row L395 was proved.
"""

import sys

from tools import Checker, evidence_parser


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def terras_T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def main() -> None:
    evidence_parser(
        "Check L540's exact crossover deficit, the v2(x+1) pole ramp, "
        "and the trivial cycle's bounded-depth-window membership."
    ).parse_args()
    checker = Checker()

    checker.check("deficit sign: log2(3)-3/2 > 0 (9 > 8)", 3**2 > 2**3)
    checker.check(
        "display floor: log2(3)-3/2 >= 0.0849625",
        3**80000 >= 2**126797,
    )
    checker.check(
        "display ceiling: log2(3)-3/2 < 0.0849626",
        3**5000000 < 2**7924813,
    )

    pole_ramp = all(v2((2**k - 1) + 1) == k for k in range(1, 257))
    checker.check("pole ramp t(2^k-1)=k for k=1..256", pole_ramp)

    checker.check(
        "trivial positive T-cycle is 1 -> 2 -> 1",
        terras_T(1) == 2 and terras_T(2) == 1,
    )
    checker.check("odd cycle point has depth t(1)=1", v2(1 + 1) == 1)
    checker.check(
        "odd cycle point lies in W_B for B=1..256",
        all(v2(2) <= B for B in range(1, 257)),
    )

    # The decimal itself is exact registry notation; this merely catches a
    # transcription that would cease to be positive/nonzero entropy.
    checker.check(
        "named entropy display is positive and exceeds 3/2",
        15056439 > 0 and 15056439 > 15000000,
    )

    print(
        "L540: exact deficit interval [0.0849625, 0.0849626); "
        "pole ramp checked through k=256; t(1)=1"
    )
    sys.exit(checker.finish())


if __name__ == "__main__":
    main()
