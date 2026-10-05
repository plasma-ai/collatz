#!/usr/bin/env python3
"""Evidence for L230 (Corollary 7: the closing floor price).

What this checks
----------------
1. The survivor's margin width: W = Lambda(q') - wsum(q', 91)
   reproduces the print 5.80263190e-23 (certified enclosure).
2. The closing price: X* = ceil(1/W) = 17233559145553948757361 with
   the ceil-enclosure EXACT (both endpoints of the enclosure of 1/W
   give the same ceiling integer).
3. The transition, certified both ways in exact arithmetic: at floor
   X* the width test kills the survivor (1/X* <= W), and at floor
   X* - 1 it stalls (1/(X* - 1) > W) -- X* is exactly the
   width-equals-margin transition integer, the closed form behind the
   independent-implementation agreement on the 23-digit price.
4. The premise: the Theorem-21' m2 = 91 premise is certified at floor
   X* itself, so invoking the test at the closing floor is legitimate.
5. The price in context: X* = 2^73.8676 (certified log2 enclosure)
   and X* = 7.30x the verified floor 2^71 (exact rational print).

Together with L227/L228/L229 these facts give Corollary 7: raising
the verified no-cycle floor to X* closes m = 92 outright.

Exact arithmetic only (integers and Fractions; the interval endpoints
are outward-rounded dyadics).  Deterministic.  Order predicates raise
on straddle rather than guess.  Exit 0 iff all checks pass.

Runtime: ~0.3 s at the default BITS = 500 (--quick is accepted for
harness uniformity and changes nothing; pass --bits 700 for the
stability rerun, ~0.6 s: every check must hold at both precisions).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.exactlog import log2_enclosure

sys.path.insert(0, f'{__file__.rsplit("/", 1)[0]}/util')

from w92_core import (
    IV,
    Q43,
    W92,
    iv_ceil,
    matches_print,
)

#: the closing floor price of record (re-derived below, never assumed)
X_STAR = 17233559145553948757361

#: the verified floor of record enters as the power 2^71 (7.30x print)
FLOOR_POW = 2**71


def log2_iv(n, bits):
    """Certified enclosure of log2(n) for a positive integer n."""
    lo, hi = log2_enclosure(n, bits)
    return IV(lo, hi, bits)


def premise_lhs(context, xbar, m2, bits):
    """Enclosure of S(m2) log2((162/97) xbar) at integer floor xbar."""
    s_m2 = (context.delta**m2 - 1) / (context.delta - 1)
    lg = log2_iv(162 * xbar, bits) - log2_iv(97, bits)
    return s_m2 * lg


def main():
    parser = evidence_parser(
        'Verify L230: the closing floor price X* = ceil(1/(Lambda(q\') - '
        'wsum(q\'))) = 17233559145553948757361 = 2^73.8676, ceil-enclosure '
        'exact, transition certified both ways.'
    )
    parser.add_argument(
        '--bits',
        type=int,
        default=500,
        help='working precision in fractional bits (stability rerun: 700)',
    )
    arguments = parser.parse_args()
    bits = arguments.bits
    checker = Checker()
    context = W92(bits=bits)
    lam = context.lam(Q43)

    # 1. the survivor's margin width
    width = lam - context.wsum(Q43, 91)
    checker.check(
        "W = Lambda(q') - wsum(q', 91) reproduces 5.80263190e-23",
        matches_print(width, '5.80263190e-23'),
    )
    checker.check(
        'W is certified positive (the survivor has real margin to price)',
        width.gt(0),
    )

    # 2. the closing price, ceil-enclosure exact
    x_star = iv_ceil(IV.exact(1, bits) / width)
    checker.check(
        'X* = ceil(1/W) = 17233559145553948757361, ceil-enclosure exact',
        x_star == X_STAR,
    )

    # 3. the transition, certified both ways in exact arithmetic
    checker.check(
        'floor X* kills: 1/X* <= W (certified)',
        width.ge(Fraction(1, X_STAR)),
    )
    checker.check(
        'floor X* - 1 stalls: 1/(X* - 1) > W (certified) -- X* is exactly '
        'the width-equals-margin transition integer',
        width.lt(Fraction(1, X_STAR - 1)),
    )

    # 4. the m2 = 91 premise at floor X* itself
    checker.check(
        'the m2 = 91 premise holds at floor X* itself (certified)',
        premise_lhs(context, X_STAR, 91, bits).lt(
            IV.exact(Fraction(91 * Q43, 92), bits)
        ),
    )

    # 5. the price in context
    checker.check(
        'X* reproduces 2^73.8676 (certified log2 enclosure)',
        matches_print(log2_iv(X_STAR, bits), '73.8676'),
    )
    checker.check(
        'X* reproduces 7.30x the verified floor 2^71',
        matches_print(IV.exact(Fraction(X_STAR, FLOOR_POW), bits), '7.30'),
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
