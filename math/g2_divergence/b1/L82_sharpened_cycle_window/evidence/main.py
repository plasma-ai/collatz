#!/usr/bin/env python3
"""Evidence for L82 (sharpened cycle-pinning window).

What this checks
----------------
The claim is exact algebra over two filed inputs (the L10 identity
and window over the L9 floor); every load-bearing reduction is
exercised here, in exact integer/rational arithmetic:

1. THE CROSSING IDENTITY as an identity of rational functions: with
   formal symbols a = log2, b = log6, c = eps, the claim's displayed
   identity a/(b+c) - (a/b - c/(2b)) = (c/b)(1/2 - a/(b+c)) has, on
   clearing the common denominator 2b(b+c), both sides equal to the
   polynomial bc + c^2 - 2ac. The difference of the two sides is a
   rational function whose numerator has degree <= 2 in each of the
   three variables; vanishing on a 4 x 4 x 4 rational grid avoiding
   the denominator zeros forces the zero polynomial. Checked on the
   grid with exact Fractions.
2. THE POSITIVITY CERTIFICATE: the bracket 1/2 - a/(b+c) is
   positive iff b + c > 2a; at the true values this follows from
   the INTEGER inequality 4 < 6 (2 log2 = log4 < log6 = b <= b + c
   since c = eps > 0). Checked: 4 < 6, and eps = 1/(3 * 2^68) > 0
   as an exact Fraction.
3. CERTIFIED RATIONAL BRACKETS on the edges: log2 = 2 atanh(1/3)
   and log3 = 2 atanh(1/2) are bracketed by the partial sums of the
   atanh series with the explicit geometric tail bound
   0 < atanh(x) - S_N(x) <= x^(2N+3) / ((2N+3)(1 - x^2)); the
   brackets propagate through interval arithmetic to
   X = log2/(log6 + eps), Y = log2/log6 - eps/(2 log6), and the
   shared upper edge U = log2/log6. Certified: Y < X < U with
   X - Y > 2^-74 and U - X > 2^-72 (window nonempty, strictly
   narrower, gap and width of the proved orders ~2^-73.6 and
   ~2^-71.8).
4. SIGN-SPECIFICITY CONTROLS: on the 3n-1 map (halve evens,
   n -> 3n - 1 on odds) the orbits of 5 and 17 are verified to be
   cycles; each satisfies the EXACT minus-sign identity
   2^e * prod(3v) = 3^a * prod(3v - 1) over its odd values v, and
   its density sits strictly ABOVE the shared edge by the integer
   certificate 6^a > 2^p (36 > 32 and 6^7 > 2^18). The trivial 3n+1
   cycle (1, 4, 2) is verified as a cycle with the plus-sign
   identity 2^e * prod(3v) = 3^a * prod(3v + 1), density BELOW the
   window by 6^1 < 2^3, and all values <= V -- consistent with the
   window's V-floor hypothesis, which it does not meet.

Exact integer/rational arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: < 1 s (--quick and full; full uses a denser grid and
longer series).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

V = 2**68
EPS = Fraction(1, 3 * V)


def lhs_minus_rhs(a, b, c):
    """The crossing identity's LHS - RHS at exact rational (a, b, c)."""
    lhs = a / (b + c) - (a / b - c / (2 * b))
    rhs = (c / b) * (Fraction(1, 2) - a / (b + c))
    return lhs - rhs


def check_identity_grid(checker, size):
    """Leg 1: the crossing identity on a rational grid.

    The difference is a rational function with denominator
    2b(b+c); its numerator is a polynomial of degree <= 2 in each
    variable, so vanishing at `size` >= 3 distinct values per
    variable (grid points chosen with b > 0, b + c > 0) forces the
    zero polynomial.
    """
    pts = [Fraction(i, 7) for i in range(1, size + 1)]
    bad = []
    for a in pts:
        for b in pts:
            for c in pts:
                if lhs_minus_rhs(a, b, c) != 0:
                    bad.append((a, b, c))
    checker.check(
        f'crossing identity vanishes on the {size}^3 grid',
        not bad,
        f'nonzero at {bad[:3]}',
    )


def check_positivity_certificate(checker):
    """Leg 2: the integer certificate behind the bracket's sign."""
    checker.check('integer certificate 4 < 6', 4 < 6)
    checker.check('eps = 1/(3 * 2^68) > 0 exactly', EPS > 0)


def atanh_bracket(x, terms):
    """Exact bracket [lo, hi] on atanh(x) for rational 0 < x < 1.

    Partial sum of sum_{k>=0} x^(2k+1)/(2k+1) plus the geometric
    tail bound x^(2N+3)/((2N+3)(1 - x^2)).
    """
    s = Fraction(0)
    for k in range(terms):
        s += x ** (2 * k + 1) / (2 * k + 1)
    tail = x ** (2 * terms + 1) / ((2 * terms + 1) * (1 - x * x))
    return s, s + tail


def check_edge_brackets(checker, terms):
    """Leg 3: certified rational brackets give Y < X < U."""
    l2_lo, l2_hi = atanh_bracket(Fraction(1, 3), terms)
    l2_lo, l2_hi = 2 * l2_lo, 2 * l2_hi
    l3_lo, l3_hi = atanh_bracket(Fraction(1, 2), terms)
    l3_lo, l3_hi = 2 * l3_lo, 2 * l3_hi
    l6_lo, l6_hi = l2_lo + l3_lo, l2_hi + l3_hi

    # interval arithmetic: X = log2/(log6 + eps), Y = log2/log6
    # - eps/(2 log6), U = log2/log6 (all positive quantities)
    x_lo, x_hi = l2_lo / (l6_hi + EPS), l2_hi / (l6_lo + EPS)
    u_lo, u_hi = l2_lo / l6_hi, l2_hi / l6_lo
    y_lo = l2_lo / l6_hi - EPS / (2 * l6_lo)
    y_hi = l2_hi / l6_lo - EPS / (2 * l6_hi)

    checker.check(
        'bracket widths below 2^-100 (brackets sharp enough)',
        max(x_hi - x_lo, y_hi - y_lo, u_hi - u_lo) < Fraction(1, 2**100),
    )
    checker.check('X > Y certified (strict narrowing)', x_lo > y_hi)
    checker.check(
        'gap X - Y > 2^-74 (the proved order)',
        x_lo - y_hi > Fraction(1, 2**74),
    )
    checker.check('X < U certified (window nonempty)', x_hi < u_lo)
    checker.check(
        'width U - X > 2^-72 (window has the proved width order)',
        u_lo - x_hi > Fraction(1, 2**72),
    )
    checker.check(
        'shared edge: log6 > 2 log2 certified numerically too',
        l6_lo > 2 * l2_hi,
    )


def cycle_of(start, step_odd):
    """Iterate n -> n/2 (even) / step_odd(n) (odd) until revisit.

    Returns the cycle value list if `start` recurs, else None.
    """
    seen = []
    n = start
    while n not in seen:
        seen.append(n)
        n = n // 2 if n % 2 == 0 else step_odd(n)
    if n != start:
        return None
    return seen


def check_sign_controls(checker):
    """Leg 4: known 3n-1 cycles above the edge; trivial cycle below."""
    for start, expect_p in ((5, 5), (17, 18)):
        cyc = cycle_of(start, lambda n: 3 * n - 1)
        if cyc is None or len(cyc) != expect_p:
            checker.check(f'3n-1 orbit of {start} is a {expect_p}-cycle', False)
            continue
        checker.check(f'3n-1 orbit of {start} is a {expect_p}-cycle', True)
        odd = [v for v in cyc if v % 2]
        a, p = len(odd), len(cyc)
        e = p - a
        lhs = 2**e
        rhs = Fraction(3**a)
        for v in odd:
            rhs *= Fraction(3 * v - 1, 3 * v)
        checker.check(
            f'exact minus-sign identity on the {start}-cycle',
            lhs == rhs,
            f'2^{e} = {lhs} vs {rhs}',
        )
        checker.check(
            f'{start}-cycle density {a}/{p} ABOVE the edge: 6^{a} > 2^{p}',
            6**a > 2**p,
        )
    cyc = cycle_of(1, lambda n: 3 * n + 1)
    if cyc is None or len(cyc) != 3:
        checker.check('3n+1 orbit of 1 is the trivial 3-cycle', False)
    else:
        checker.check('3n+1 orbit of 1 is the trivial 3-cycle', True)
        odd = [v for v in cyc if v % 2]
        a, p = len(odd), len(cyc)
        rhs = Fraction(3**a)
        for v in odd:
            rhs *= Fraction(3 * v + 1, 3 * v)
        checker.check(
            'exact plus-sign identity on the trivial cycle',
            2 ** (p - a) == rhs,
        )
        checker.check(
            'trivial-cycle density BELOW the window: 6^1 < 2^3',
            6**a < 2**p,
        )
        checker.check(
            'trivial cycle sits under the V-floor (hypothesis unmet)',
            max(cyc) <= V,
        )


def main():
    parser = evidence_parser('Evidence for L82 (sharpened cycle-pinning window).')
    args = parser.parse_args()
    quick = args.quick

    checker = Checker()

    grid = 4 if quick else 6
    terms = 60 if quick else 80

    check_identity_grid(checker, grid)
    check_positivity_certificate(checker)
    check_edge_brackets(checker, terms)
    check_sign_controls(checker)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
