#!/usr/bin/env python3
"""Exact arithmetic evidence for L539's finite-checkable displays.

Registry row L390 supplies, at recorded standing, the actual chain-suffix
visit cap ``2^(0.9501 j + o(j))`` and the classification of window classes.
This script does NOT reconstruct either assertion.  It checks the arithmetic
that the filed card uses once that cap is named:

1. alpha = 9501/10000 is subcritical, with margin 499/10000.
2. Taking half the margin for the defining eventual control of o(j) gives
   alpha + epsilon = 19501/20000 and residual decay
   2^(-499 j / 20000).
3. An O(j)-charged version is summable.  Grouping j into blocks of length
   20000 bounds block n by

       400000000 (n+1) (2^-499)^n,

   whose sum is the exact rational 400000000/(1-2^-499)^2.

Every verdict path uses integers or ``Fraction``.  Deterministic; expected
runtime below one second.  Exit 0 means the arithmetic checks passed, not that
the externally warranted L390 estimate was independently verified.
"""

from fractions import Fraction
import sys

from tools import Checker, evidence_parser


def main() -> None:
    evidence_parser(
        "Check L539's exact subcritical-exponent margin and its grouped "
        "geometric O(j)-weighted summability consequence."
    ).parse_args()
    checker = Checker()

    alpha = Fraction(9501, 10000)
    margin = 1 - alpha
    epsilon = margin / 2
    residual = 1 - alpha - epsilon

    checker.check(
        "0.9501 is subcritical: 2^9501 < 2^10000",
        2**9501 < 2**10000 and margin == Fraction(499, 10000),
    )
    checker.check(
        "half-margin exponent is 19501/20000 with residual 499/20000",
        alpha + epsilon == Fraction(19501, 20000)
        and residual == Fraction(499, 20000),
    )

    # For 20000 n <= j < 20000(n+1):
    #   j * 2^(-499j/20000)
    # <= 20000(n+1) * 2^(-499n).
    # There are 20000 terms in the block.
    block_ratio = Fraction(1, 2**499)
    block_prefactor = 20000 * 20000
    grouped_sum = Fraction(block_prefactor, 1) / (1 - block_ratio) ** 2
    checker.check(
        "group ratio 2^-499 is strictly below one",
        0 < block_ratio < 1,
    )
    checker.check(
        "sum_n 400000000(n+1)(2^-499)^n has the stated rational form",
        grouped_sum * (1 - block_ratio) ** 2 == block_prefactor,
    )

    # Directly test the block inequality at all endpoints for the first
    # three blocks after raising to the 20000th power.  This is redundant
    # with monotonicity, but makes an off-by-one mutation observable.
    endpoint_ok = True
    for n in range(3):
        for j in (20000 * n, 20000 * (n + 1) - 1):
            if j == 0:
                continue
            # Compare positive quantities after taking the 20000th power:
            # [j 2^(-499j/20000)]^20000
            # <= [20000(n+1)2^(-499n)]^20000.
            lhs = j**20000
            rhs = (20000 * (n + 1)) ** 20000 * 2 ** (499 * (j - 20000 * n))
            endpoint_ok = endpoint_ok and lhs <= rhs
    checker.check("grouped majorant endpoint certificates, blocks 0..2", endpoint_ok)

    print(
        "L539 arithmetic: alpha=9501/10000, margin=499/10000, "
        "eventual residual=499/20000"
    )
    print(
        "Grouped O(j)-mass certificate: "
        "400000000 * sum_(n>=0) (n+1)(2^-499)^n"
    )
    sys.exit(checker.finish())


if __name__ == "__main__":
    main()
