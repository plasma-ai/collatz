#!/usr/bin/env python3
"""Exact arithmetic checks for the proposed L545 quotation filing.

The kernel, Weyl statistic, counting function N_tau, and pointwise-gap
closures are source-registry objects not defined in this corpus.  This
program therefore checks only the numerical display made in the filing's own
voice:

    0.6309 < log_3(2) < 0.631.

The lower and upper comparisons are exactly equivalent to

    2^10000 > 3^6309,       2^1000 < 3^631,

respectively.  No floating point is used.  A coarse boundary control
0<log_3(2)<1 is checked as 1<2<3.

Runtime is below one second.  Exit 0 means these integer certificates pass;
it supplies no verification of THEOREM K-MOM, the counting law, or the
registry's quantitative-closure assertions.
"""

from __future__ import annotations

import sys
import time

from tools import Checker, evidence_parser


def main() -> None:
    evidence_parser(
        "Verify L545's own numerical display: the exact "
        "0.6309/log_3(2)/0.631 bracket by integer powers.",
    ).parse_args()
    checker = Checker()
    started = time.monotonic()

    checker.check(
        "0.6309 < log_3(2): 3^6309 < 2^10000",
        3**6309 < 2**10000,
    )
    checker.check(
        "log_3(2) < 0.631: 2^1000 < 3^631",
        2**1000 < 3**631,
    )
    checker.check("coarse boundary 0 < log_3(2) < 1: 1 < 2 < 3", 1 < 2 < 3)

    elapsed = time.monotonic() - started
    print("Quoted kernel/Weyl/counting/closure objects: not machine-checked.")
    print(f"L545 arithmetic checks completed in {elapsed:.3f}s")
    sys.exit(checker.finish())


if __name__ == "__main__":
    main()
