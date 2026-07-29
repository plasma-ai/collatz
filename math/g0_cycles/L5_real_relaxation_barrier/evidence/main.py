#!/usr/bin/env python3
"""Evidence for L5 (real-relaxation barrier).

What this checks
----------------
1. Upper-convergent enumeration: continued-fraction convergents of
   log_2 3 are extracted from the shared certified enclosure (digits
   taken only while both interval endpoints agree); each convergent
   p/q is classified upper/lower against the certified enclosure
   (p/q > hi or p/q < lo -- the enclosure is far tighter than any
   convergent's distance to log_2 3), sides alternate, and upper
   convergents keep appearing (the infinitude proxy: at least 12
   uppers among the first 30 convergents).
2. Certified-vs-exact side agreement: on every convergent with
   n <= 600 the enclosure classification agrees with the exact
   integer power comparison of 2^n and 3^k (the certified path is
   relied on for the astronomically large later convergents).
3. Exact witness inequality at B = 1: a real solution with all x_j
   equal and x* >= 1 exists at (n, k) iff (4/3)^k >= 2^n / 3^k, i.e.
   n <= 2k; verified for every upper convergent found.
4. Exact witness inequality at B = 10 for every upper convergent
   with 60 <= k <= 400: (1 + 1/30)^k >= 2^n / 3^k as exact Fractions
   (Step 4's sufficient condition k >= 6B, checked against the exact
   boundary form).
5. Certified witness at the 2^71 floor: the first upper convergent
   with k >= 6 * 2^71 is found from a high-precision enclosure, and
   Step 4's condition is certified for it: k >= 6B and the certified
   margin bound delta_2 = n - k log_2 3 in (0, 1).
6. Floor control (the floor genuinely binds): at (n, k) = (2, 1) and
   B = 10, the boundary inequality FAILS -- (31/30)^1 < 2^2 / 3^1 --
   so small convergents do not carry witnesses above large floors.
7. Sign control (nothing is excluded, consistently with cousins):
   lower convergents have 2^n < 3^k, where the positive-elements
   product (each factor > 1) can never reach 2^n/3^k < 1 -- no
   positive real solution exists there; and the cousin fixture
   (n, k) = (11, 7) of the 3x-1 side satisfies 2^11 < 3^7.
8. Integrality contrast (what the relaxation drops): at
   (n, k) = (2, 1) the only INTEGER x with 1 + 1/(3x) = 4/3 is
   x = 1, the trivial cycle's odd element -- the reals admit any
   floor at large convergents, the integers pin to the trivial
   cycle at the first one.

Exact integer and Fraction arithmetic only; enclosures are certified
rationals (no floats). Deterministic. Exit 0 iff all checks pass.

Runtime: ~1 s (--quick reduces the 2^71-floor enclosure precision).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, log2_enclosure


def convergents_from_enclosure(lo, hi, limit):
    """Continued-fraction convergents of the real in [lo, hi], taking
    digits only while both endpoints agree; at most ``limit``."""
    digits = []
    while len(digits) < limit:
        floor_lo = lo.numerator // lo.denominator
        floor_hi = hi.numerator // hi.denominator
        if floor_lo != floor_hi:
            break
        digits.append(floor_lo)
        lo, hi = 1 / (hi - floor_lo), 1 / (lo - floor_lo)
    convergents = []
    h_prev, h = 1, digits[0]
    k_prev, k = 0, 1
    convergents.append((h, k))
    for a in digits[1:]:
        h, h_prev = a * h + h_prev, h
        k, k_prev = a * k + k_prev, k
        convergents.append((h, k))
    return convergents


def certified_side(n, k, lo, hi):
    """+1 if n/k > log_2 3, -1 if below, certified by the enclosure."""
    value = Fraction(n, k)
    if value > hi:
        return 1
    if value < lo:
        return -1
    raise ValueError(f'enclosure too wide to classify {n}/{k}')


def check_upper_convergents(checker, convergents, lo, hi):
    sides = [certified_side(n, k, lo, hi) for n, k in convergents]
    uppers = [(n, k) for (n, k), s in zip(convergents, sides) if s == 1]
    checker.check(
        'convergent sides alternate around log_2 3 (certified '
        'enclosure classification)',
        all(a == -b for a, b in zip(sides, sides[1:])))
    checker.check(
        f'infinitude proxy: {len(uppers)} upper convergents among the '
        f'first {len(convergents)} (>= 12 expected)',
        len(uppers) >= 12)
    small = [((n, k), s) for (n, k), s in zip(convergents, sides)
             if n <= 600]
    checker.check(
        f'certified-vs-exact side agreement on the {len(small)} '
        f'convergents with n <= 600 (upper iff 2^n > 3^k)',
        all((2 ** n > 3 ** k) == (s == 1) for (n, k), s in small))
    return uppers


def check_witness_floor_one(checker, uppers):
    checker.check(
        'exact witness inequality at B = 1 on every upper convergent: '
        '(4/3)^k >= 2^n / 3^k, i.e. n <= 2k',
        all(n <= 2 * k for n, k in uppers))


def check_witness_floor_ten(checker, uppers):
    eligible = [(n, k) for n, k in uppers if 60 <= k <= 400]
    checker.check(
        f'exact witness inequality at B = 10 on the {len(eligible)} '
        f'upper convergents with 60 <= k <= 400: (31/30)^k >= 2^n/3^k',
        bool(eligible) and all(
            Fraction(31, 30) ** k >= Fraction(2 ** n, 3 ** k)
            for n, k in eligible))


def check_witness_verification_floor(checker, precision):
    floor = 2 ** 71
    lo, hi = log2_enclosure(3, precision)
    convergents = convergents_from_enclosure(lo, hi, 200)
    witness = next(
        ((n, k) for n, k in convergents
         if k >= 6 * floor and certified_side(n, k, lo, hi) == 1),
        None)
    checker.check(
        'a certified witness convergent exists at the 2^71 floor '
        '(first upper convergent with k >= 6 * 2^71)',
        witness is not None,
        detail=f'witness (n, k) = {witness}' if witness else
        'no upper convergent with k >= 6 * 2^71 resolved')
    if witness is None:
        return
    n, k = witness
    delta_2_hi = n - k * lo
    checker.check(
        'Step 4 certified at the witness: k >= 6B and the margin '
        'bound delta_2 = n - k log_2 3 in (0, 1)',
        k >= 6 * floor and 0 < delta_2_hi < 1)


def check_floor_binds(checker):
    checker.check(
        'floor control at (n, k) = (2, 1), B = 10: the boundary '
        'inequality fails, (31/30)^1 < 2^2 / 3^1',
        Fraction(31, 30) < Fraction(4, 3))


def check_sign_control(checker, convergents, lo, hi):
    lowers = [(n, k) for n, k in convergents
              if n <= 600 and certified_side(n, k, lo, hi) == -1]
    checker.check(
        'sign control: every lower convergent (n <= 600) has '
        '2^n < 3^k, where no positive real solution exists (each '
        'factor exceeds 1)',
        bool(lowers) and all(2 ** n < 3 ** k for n, k in lowers))
    checker.check(
        'cousin fixture: the 3x-1 side 17-cycle pair (11, 7) has '
        '2^11 < 3^7 (the barrier excludes nothing there)',
        2 ** 11 < 3 ** 7)


def check_integrality_contrast(checker):
    solutions = [x for x in range(1, 100)
                 if 1 + Fraction(1, 3 * x) == Fraction(4, 3)]
    checker.check(
        'integrality contrast at (2, 1): the only integer solution of '
        '1 + 1/(3x) = 4/3 is x = 1 (the trivial cycle)',
        solutions == [1])


def main():
    args = evidence_parser(
        'Verify L5 (real-relaxation barrier): certified '
        'upper-convergent enumeration, exact witness inequalities at '
        'small floors, certified witness at the 2^71 floor, floor and '
        'sign controls.').parse_args()
    checker = Checker()
    lo, hi = log2_enclosure(3, 120)
    convergents = convergents_from_enclosure(lo, hi, 30)
    uppers = check_upper_convergents(checker, convergents, lo, hi)
    check_witness_floor_one(checker, uppers)
    check_witness_floor_ten(checker, uppers)
    check_witness_verification_floor(
        checker, precision=300 if args.quick else 600)
    check_floor_binds(checker)
    check_sign_control(checker, convergents, lo, hi)
    check_integrality_contrast(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
