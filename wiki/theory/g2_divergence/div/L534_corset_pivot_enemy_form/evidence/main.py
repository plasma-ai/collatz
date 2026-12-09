#!/usr/bin/env python3
"""Fresh finite checks for the L534 corset-pivot enemy-form claim.

The analytic implication in L534 is proved on the accompanying proof page.
This deterministic program uses the shared ``tools`` evidence harness and
checks exact arithmetic around its fragile boundaries:

* the a=3/4 empty-band crossover, both by the j=30..400 scan and by
  the cross-multiplied all-j>=32 inequality;
* the exact 2/3-rate non-hover cap and its <=j consequence;
* dyadic-block comparison certificates for the closing logarithmic cap at
  sample epsilons 1 and 2;
* the j/18 capacity-envelope display obtained from L330(b)'s constants at
  slope a=1/3.

Expected runtime: below one second.  Exit 0 means these finite arithmetic
checks passed; it is not an independent verification of the theorem.
"""

from __future__ import annotations

import sys
import time
from collections.abc import Callable
from fractions import Fraction

from tools import Checker, evidence_parser


def ceil_fraction(x: Fraction) -> int:
    """Compute ceil fraction."""
    return -(-x.numerator // x.denominator)


def l_star(j: int) -> int:
    """Compute l star."""
    if not (j >= 2):
        raise AssertionError('check failed: j >= 2')
    return ceil_fraction(Fraction(2 * (j + 1), 3)) + 1


def L0(j: int, a: Fraction) -> int:
    """Compute L0."""
    return max(2, ceil_fraction(a * j))


def check_empty_band_crossover() -> None:
    """Check empty band crossover."""
    a = Fraction(3, 4)
    for j in range(30, 401):
        if not (L0(j, a) >= l_star(j)):
            raise AssertionError((j, L0(j, a), l_star(j)))

    # L*(j) <= 2(j+1)/3 + 2 <= 3j/4 <= ceil(3j/4).
    # The cross-multiplied middle inequality has difference exactly j-32;
    # this is the analytic all-j certificate, not an extrapolation from scan.
    for j in range(32, 10001):
        if not (9 * j - (8 * (j + 1) + 24) == j - 32):
            raise AssertionError('check failed: 9 * j - (8 * (j + 1) + 24) == j - 32')
        if not (8 * (j + 1) + 24 <= 9 * j):
            raise AssertionError('check failed: 8 * (j + 1) + 24 <= 9 * j')
        if not (Fraction(l_star(j)) <= Fraction(2 * (j + 1), 3) + 2):
            raise AssertionError(
                'check failed: Fraction(l_star(j)) <= Fraction(2 * (j + 1), 3) + 2'
            )
        if not (Fraction(2 * (j + 1), 3) + 2 <= Fraction(3 * j, 4)):
            raise AssertionError(
                'check failed: Fraction(2 * (j + 1), 3) + 2 <= Fraction(3 * j, 4)'
            )
        if not (Fraction(3 * j, 4) <= L0(j, a)):
            raise AssertionError('check failed: Fraction(3 * j, 4) <= L0(j, a)')


def check_nonhover_cap() -> None:
    """Check nonhover cap."""
    for j in range(2, 10001):
        cap = l_star(j) - 1
        if not (cap == ceil_fraction(Fraction(2 * (j + 1), 3))):
            raise AssertionError(
                'check failed: cap == ceil_fraction(Fraction(2 * (j + 1), 3))'
            )
        if not (Fraction(cap) <= Fraction(2 * (j + 1), 3) + 1):
            raise AssertionError(
                'check failed: Fraction(cap) <= Fraction(2 * (j + 1), 3) + 1'
            )
        if not (cap <= j):
            raise AssertionError('check failed: cap <= j')


def check_logarithmic_closing_comparison() -> None:
    """Check logarithmic closing comparison."""
    # On 2^k <= j < 2^(k+1), log_2(j)>=k and
    # sum_{j in block} 1/j <= 1.  Thus the closing comparison is
    # bounded by sum_k 1/k^(1+eps).  For eps=1,2, certify rational
    # partial sums and the integral tail <= 1/((p-1)K^(p-1)).
    K = 200
    for eps in (1, 2):
        p = 1 + eps
        partial = sum((Fraction(1, k**p) for k in range(1, K + 1)), Fraction())
        tail = Fraction(1, (p - 1) * K ** (p - 1))
        if not (partial + tail < 2):
            raise AssertionError('check failed: partial + tail < 2')
        print(
            f'eps={eps}: dyadic p-series comparison upper '
            f'through/tail certificate < {float(partial + tail):.12f}'
        )


def check_capacity_honesty_display() -> None:
    """Check capacity honesty display."""
    # L330(b): U_j <= 2^(j-1)/3 + 4.  Normalized by 2^j this is
    # 1/6 + 4/2^j.  At a=1/3 the envelope coefficient is j/3+2.
    # Its count-only majorant has leading term j/18, so that majorant
    # is divergent and cannot establish summability.
    for j in range(2, 1001):
        normalized_cap = Fraction(1, 6) + Fraction(4, 1 << j)
        envelope = (Fraction(j, 3) + 2) * normalized_cap
        expanded = (
            Fraction(j, 18)
            + Fraction(1, 3)
            + Fraction(4 * j, 3 * (1 << j))
            + Fraction(8, 1 << j)
        )
        if not (envelope == expanded):
            raise AssertionError('check failed: envelope == expanded')
        if not (envelope >= Fraction(j, 18)):
            raise AssertionError('check failed: envelope >= Fraction(j, 18)')

    j = 1000
    envelope = (Fraction(j, 3) + 2) * (Fraction(1, 6) + Fraction(4, 1 << j))
    print(
        'a=1/3 up-entry count ceiling at j=1000: '
        f'{float(envelope):.12f}; leading j/18={j / 18:.12f}'
    )


def record(checker: Checker, name: str, fn: Callable[[], None]) -> None:
    """Run one assertion-based check and report it through the corpus harness."""
    try:
        fn()
    except AssertionError as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)


def main() -> None:
    """Run the evidence verification suite."""
    evidence_parser(
        'Verify L534: the empty-band crossover, exact non-hover cap, '
        'logarithmic closing comparison, and j/18 capacity display.',
    ).parse_args()
    checker = Checker()

    started = time.monotonic()
    record(
        checker,
        'a=3/4 crossover: scan plus analytic all-large-j certificate',
        check_empty_band_crossover,
    )
    record(checker, 'exact 2/3-rate non-hover cap', check_nonhover_cap)
    record(
        checker,
        'logarithmic closing-cap dyadic comparisons',
        check_logarithmic_closing_comparison,
    )
    record(
        checker,
        'L330(b) capacity ceiling gives the exact j/18 display',
        check_capacity_honesty_display,
    )
    elapsed = time.monotonic() - started
    print(f'L534 finite checks completed in {elapsed:.3f}s')
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
