#!/usr/bin/env python3
"""Evidence for L229 (Theorem 6, W92*: one exponent pair, one window).

What this checks
----------------
1. The corner cell's even-step count: L = p' - q' =
   120287136981023372109 (exact integer arithmetic).
2. The window lower end, certified BOTH ways (the strict-lower-bound
   rounding direction): 3.745000e21 < 1/(3 Lambda(q')) - 1 <
   3.745001e21, with the 8-digit value 3.74500056e21 and the floor
   lift 1.586x over X0 = 2^71 - 1 reproduced.  A strict lower bound
   must print rounded DOWN: the certified enclosure supports
   "x_min > 3.745000e21" and does not support the half-up print
   3.745001e21.
3. The window upper end: the kill threshold X* =
   ceil(1/(Lambda(q') - wsum(q', 91))) = 17233559145553948757361 with
   the ceil-enclosure exact (both endpoints give the same integer),
   X* < 1.723356e22 (exact integers), and the Theorem-21' premise
   at m2 = 91 certified at floor X* itself -- so if x_min - 1 >= X*,
   the m2 = 91 width test at floor X* contradicts the survivor's
   margin, forcing x_min <= X* (the boundary minimum x_min = X*
   is not excluded by this test).
4. The premise margin (single-window strengthening): the m2 = 91
   premise fails only above xbar_max(91) = (97/162) 2^{v_91(q')} =
   1.9326714e22, which exceeds X* by a certified 12.15 percent
   (enclosure inside (12.1458, 12.1459)).
5. The second-window closure: for floors in (X*, xbar_max(91)] the
   m2 = 91 test kills by definition of X*; for floors above
   xbar_max(91) the m2 = 90 branch (B1/3 = 267/(162 xbar)) has kill
   threshold X*(90) = (267/162)/(Lambda(q') - wsum(q', 90)) =
   1.8516947e22 < xbar_max(91) -- certified separation -- so every
   such floor already kills; and no hypothetical corner cycle escapes
   upward: the Cor-5 cap 92/Lambda(q') = 1.033620e24 sits certified
   below xbar_max(90) = (97/162) 2^{v_90(q')} = 1.15e35, with the
   m2 = 90 premise certified at an integer floor above the cap
   (10^25).  Hence the window is a SINGLE interval.

Together with L227 (the nine-candidate population) and L228 (the
width kill of candidates 2-9), these facts give Theorem 6: every
92-cycle has (K, K+L) = (q', p') and x_min in
(3.745000e21, 1.723356e22).

Exact arithmetic only (integers and Fractions; the interval endpoints
are outward-rounded dyadics).  Deterministic.  Order predicates raise
on straddle rather than guess.  Exit 0 iff all checks pass.

Runtime: ~0.5 s at the default BITS = 500 (--quick is accepted for
harness uniformity and changes nothing; pass --bits 700 for the
stability rerun, ~1 s: every check must hold at both precisions).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.exactlog import log2_enclosure

sys.path.insert(0, f'{__file__.rsplit("/", 1)[0]}/util')

from w92_core import (
    IV,
    P43,
    Q43,
    W92,
    X0,
    iv_ceil,
    matches_print,
    parse_dec,
)

#: the closing floor price (L230's integer; derived here independently)
X_STAR = 17233559145553948757361

#: the window upper end of record, an exact integer (1.723356e22)
UPPER_END = 17233560000000000000000


def log2_iv(n, bits):
    """Certified enclosure of log2(n) for a positive integer n."""
    lo, hi = log2_enclosure(n, bits)
    return IV(lo, hi, bits)


def premise_lhs(context, xbar_num, xbar_den, m2, bits):
    """Enclosure of S(m2) log2((162/97) xbar) at rational xbar."""
    s_m2 = (context.delta**m2 - 1) / (context.delta - 1)
    lg = log2_iv(162 * xbar_num, bits) - log2_iv(97 * xbar_den, bits)
    return s_m2 * lg


def main():
    parser = evidence_parser(
        'Verify L229: every 92-cycle sits at the corner cell with x_min '
        'in (3.745000e21, 1.723356e22) -- one pair, one window.'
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

    # 1. the corner cell's even-step count
    checker.check(
        "L = p' - q' = 120287136981023372109 exactly",
        P43 - Q43 == 120287136981023372109,
    )

    # 2. the window lower end, certified both ways
    lower = (IV.exact(1, bits) / (lam * 3)) - 1
    checker.check(
        'lower end certified > 3.745000e21',
        lower.gt(parse_dec('3.745000e21')),
    )
    checker.check(
        'lower end certified < 3.745001e21 (the half-up print is NOT a '
        'valid strict lower bound)',
        lower.lt(parse_dec('3.745001e21')),
    )
    checker.check(
        'lower end reproduces 3.74500056e21',
        matches_print(lower, '3.74500056e21'),
    )
    checker.check(
        'floor lift reproduces 1.586x over X0',
        matches_print(lower / X0, '1.586'),
    )

    # 3. the window upper end: X* and the premise at floor X* itself
    wsum_91 = context.wsum(Q43, 91)
    x_star = iv_ceil(IV.exact(1, bits) / (lam - wsum_91))
    checker.check(
        'kill threshold X* = 17233559145553948757361, ceil-enclosure '
        'exact',
        x_star == X_STAR,
    )
    checker.check(
        'window upper end: X* < 1.723356e22 (exact integers)',
        X_STAR < UPPER_END,
    )
    lhs_at_xstar = premise_lhs(context, X_STAR, 1, 91, bits)
    rhs = IV.exact(Fraction(91 * Q43, 92), bits)
    checker.check(
        'the m2 = 91 premise holds at floor X* itself (certified)',
        lhs_at_xstar.lt(rhs),
    )

    # 4. the premise margin above X*
    v_91 = context.v_l(Q43, 91)
    xbar_max_91 = context.pow2.at(v_91) * Fraction(97, 162)
    checker.check(
        'xbar_max(91) reproduces 1.9326714e22',
        matches_print(xbar_max_91, '1.9326714e22'),
    )
    margin_pct = (xbar_max_91 / X_STAR - 1) * 100
    checker.check(
        'premise margin reproduces 12.15 percent',
        matches_print(margin_pct, '12.15'),
    )
    checker.check(
        'premise margin enclosure inside (12.1458, 12.1459)',
        margin_pct.gt(parse_dec('12.1458'))
        and margin_pct.lt(parse_dec('12.1459')),
    )

    # 5. the second-window closure
    wsum_90 = context.wsum(Q43, 90)
    x_star_90 = (IV.exact(Fraction(267, 162), bits)) / (lam - wsum_90)
    checker.check(
        'X*(90) reproduces 1.8516947e22',
        matches_print(x_star_90, '1.8516947e22'),
    )
    checker.check(
        'X*(90) < xbar_max(91) (certified separation): floors above '
        'xbar_max(91) already kill on the m2 = 90 branch',
        x_star_90.lt(xbar_max_91),
    )
    cor5_cap = IV.exact(92, bits) / lam
    checker.check(
        'Cor-5 cap 92/Lambda reproduces 1.033620e24',
        matches_print(cor5_cap, '1.033620e24'),
    )
    v_90 = context.v_l(Q43, 90)
    xbar_max_90 = context.pow2.at(v_90) * Fraction(97, 162)
    checker.check(
        'xbar_max(90) reproduces 1.15e35',
        matches_print(xbar_max_90, '1.15e35'),
    )
    checker.check(
        'Cor-5 cap < xbar_max(90) (certified): the m2 = 90 branch covers '
        'every floor the cap allows',
        cor5_cap.lt(xbar_max_90),
    )
    checker.check(
        'the m2 = 90 premise holds at the integer floor 10^25 above the '
        'cap (certified)',
        cor5_cap.lt(10**25)
        and premise_lhs(context, 10**25, 1, 90, bits).lt(
            IV.exact(Fraction(90 * Q43, 92), bits)
        ),
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
