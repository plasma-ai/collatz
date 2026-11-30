#!/usr/bin/env python3
"""Exact checks for L13505 (every nontrivial cycle has an odd point above 5z/2).

Notation: T sends an odd x to (3x + 1)/2 and an even x to x/2. A cycle has
least element z, K odd points and period n; alpha = log2 3 and
Lambda = n ln 2 - K ln 3. On the odd points 2^(e_i) x_(i+1) = 3 x_i + 1.
The integrand of the proof is R_m = f^m / v with v = x (70 - x),
s = (x - 35)^2 and f = s (s - 25)(s - 49) / v^2; J_1 and J_2 are its
integrals over [35, 40] and [40, 42], r is its residue at 0,
theta_1 = ln(4/3), theta_2 = ln(9/8) and d_h = lcm(1, ..., h). A normalized
point is y = t x in [2z, 4z) with the toll t = 2 for x < 2z and t = 1
otherwise; ranks order the normalized points by size.

What is checked (section numbers are those of the proof page):

 1. Section 3, the integrals. For m = 1, 3, 5, 7 the residue r and the
    rational parts of J_1 and J_2 are computed exactly from the expansion
    of R_m in powers of v, and C = 70 * 2^m * d_(2m) clears all three. The
    cleared triple at m = 1 is pinned. The closed forms agree with a
    rigorous numerical integration at m = 1 and 3, and J_1 > 0 > J_2.
 2. Section 4, the three size bounds. Every even h from 4000 to 2^18 has
    64 * bitlength(d_h) <= 93 h, the largest ratio is pinned, and
    2^125 < 15^32; the comparison used above 2^18. On the circle of radius
    25, |f| at 200 rational points is at most f(-25) = 73122192/9025, which
    is below 8192. On each of the 4900 cells of 0 <= s <= 49, |f| < 1/251;
    on each of the 65 cells of 10.24 <= s <= 10.89, f > 1/253.
 3. Section 5, the integer comparisons of the one-sided bound.
 4. Section 6, the continued fraction of alpha. Two enclosures, one by
    integer series and one by ball arithmetic, give the same partial
    quotients through the first denominator above 2^8192 and above 2^48.
    The counts, the largest quotients and the bit lengths are pinned. The
    lemma of section 6 is tested on every fraction with denominator up to
    2000, and clause (b) on every upper convergent in the range.
 5. Sections 7 and 8, the rank rotation. For several triples (K, s, M) and
    clocks k the cells are intervals, there are at most 3k + 1 of them,
    their ending ranks are consecutive, and the available positions
    average k M / K. The integer comparisons of the first count hold.
 6. Section 9, the finite range. The two comparisons hold at h = 48 and
    h = 24 and onward. The tree of minima below 2^53 has its first empty
    level at depth 41; the widest level and the number of rows are pinned.
    Below 2^12 the tree agrees with direct iteration at every depth.
 7. Sections 10 to 12, the tail. The integer comparisons hold. On three
    convex lists the triples of section 11 are distinct. On the cube
    {0, 1}^3 every law with masses in eighths has collision probability
    at least (3/8)^3. The exponent sigma is enclosed, and the factor at
    which the second count stops meeting clause (b) lies between 2.505
    and 2.506.
 8. Controls. The bound on d_h fails at h = 2866. The bound 251 of check 2
    cannot be 252. Clause (b) fails with exponent 1 and constant 1/1000.
    For an arithmetic progression the triples of section 11 repeat. The
    first count alone does not cross
    the one-sided bound, and the second count does not cross the weaker
    exponent 53/10. For 3x - 1 the cycle 5, 7 has spread 7/5. The rational
    cycle 23/5, 37/5, 29/5 lies in one octave. A rational cycle of 17
    points satisfies every step of section 12 except the passage from a
    congruence to an equality: two starting ranks in one cell have the
    same tolls and different endpoints.

With --quick, check 2 stops the least common multiples at 2^14, check 4
stops at 2^48, and check 6 runs the tree below 2^45.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13505_cycle_spread_five_halves/evidence/main.py

Dependencies: the repository environment (python-flint). The program reads
no input and writes no file. Exit status 0 means every check passed.

Checks 2, 4 and 6 contain the four finite computations that the proof
uses: the least common multiples and the bounds on cells, the continued
fraction, and the tree. The proof is wrong if one of them fails. The other
checks confirm identities and constants; they accompany the proof and do
not replace it.
"""

from __future__ import annotations

import sys
from collections.abc import Callable
from fractions import Fraction
from itertools import pairwise, product
from math import comb, gcd

from flint import acb, arb, ctx

from tools import Checker, evidence_parser

QUADRATIC_CONSTANTS = (1176, 1200, 1225)
CLEARED_ORDERS = (1, 3, 5, 7)
# m = 1: (C r, C (J_1 - r theta_1), C (J_2 - r theta_2))
CLEARED_TRIPLE = (9076, -2611, -1069)
LCM_START = 4000
LCM_END = 2**18
QUICK_LCM_END = 2**14
LCM_LARGEST_RATIO = Fraction(9263, 6380)
LCM_LAST_FAILURE = 2866
CIRCLE_MAXIMUM = Fraction(73122192, 9025)
JUNCTION = 2**8192
SMALL_CAP = 2**48
# cap -> (number of partial quotients, largest, bit lengths of the last
# denominator at most the cap and of the first one above it)
CONTINUED_FRACTION = {JUNCTION: (4748, 8228, 8191, 8201), SMALL_CAP: (30, 55, 46, 49)}
SERIES_BITS = 16700
LEMMA_DENOMINATORS = 2000
ROTATIONS = ((101, 59, 33, 7), (64, 37, 21, 9), (257, 150, 83, 12), (17, 10, 6, 6))
TREE_BOUND = 2**53
QUICK_TREE_BOUND = 2**45
# bound -> (first empty depth, widest level, rows including the root)
TREE = {TREE_BOUND: (41, 2048, 9651), QUICK_TREE_BOUND: (35, 512, 3207)}
SMALL_TREE_BOUND = 2**12
CONTROL_WORD = (1, 1, 2, 2, 1, 2, 1, 2, 2, 1, 2, 2, 1, 1, 2, 2, 2)
# the control: denominator, least numerator, greatest numerator, clock,
# the two starting ranks, their ending ranks, (difference of endpoints) q / 3^6
CONTROL = (1015513, 98055727, 231036761, 6, (14, 15), (6, 7), 14108)


def lcm_upto(h: int) -> int:
    """Return lcm(1, ..., h)."""
    value = 1
    for i in range(2, h + 1):
        value = value * i // gcd(value, i)
    return value


def poly_mul(left: list, right: list) -> list:
    """Multiply two polynomials given by their coefficient lists."""
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return out


def laurent(m: int) -> list[int]:
    """Return g_0, ..., g_3m with R_m = sum of g_i v^(i - 2m - 1)."""
    poly = [1]
    for constant in QUADRATIC_CONSTANTS:
        for _ in range(m):
            poly = poly_mul(poly, [constant, -1])
    return poly


def closed_form(m: int, upper: int) -> tuple[Fraction, Fraction]:
    """Return (r, Q) with the integral of R_m over [35, upper] = r ln(upper / (70 - upper)) + Q."""
    g = laurent(m)
    order = 2 * m + 1
    residue = Fraction(0)
    total = Fraction(0)
    for pole in range(1, order + 1):
        coefficient = g[order - pole]
        residue += coefficient * Fraction(
            comb(2 * pole - 2, pole - 1), 70 ** (2 * pole - 1)
        )
        for j in range(2, pole + 1):
            weight = Fraction(comb(2 * pole - j - 1, pole - 1), 70 ** (2 * pole - j))
            primitive = Fraction(1, (70 - upper) ** (j - 1)) - Fraction(
                1, upper ** (j - 1)
            )
            total += coefficient * weight * primitive / (j - 1)
    power = [1]
    for i in range(order, len(g)):
        for degree, c in enumerate(power):
            total += (
                g[i]
                * c
                * Fraction(upper ** (degree + 1) - 35 ** (degree + 1), degree + 1)
            )
        power = poly_mul(power, [0, 70, -1])
    return residue, total


def integrand(m: int) -> Callable[[acb, bool], acb]:
    """Return R_m as a function for the ball integrator."""

    def value(x: acb, _analytic: bool) -> acb:
        s = (x - 35) * (x - 35)
        v = 1225 - s
        f = s * (s - 25) * (s - 49) / (v * v)
        return f**m / v

    return value


def check_integrals(checker: Checker) -> None:
    """Check 1: the closed forms of J_1 and J_2 and their clearing."""
    theta_1 = (arb(4) / 3).log()
    theta_2 = (arb(9) / 8).log()
    cleared = True
    signs = True
    for m in CLEARED_ORDERS:
        residue, first = closed_form(m, 40)
        residue_again, both = closed_form(m, 42)
        second = both - first
        clearing = 70 * 2**m * lcm_upto(2 * m)
        triple = tuple(clearing * x for x in (residue, first, second))
        cleared = (
            cleared
            and residue == residue_again
            and all(x.denominator == 1 for x in triple)
        )
        if m == 1:
            checker.check(
                'the cleared triple at m = 1 is the pinned one',
                triple == CLEARED_TRIPLE,
                str(triple),
            )
        j_1 = (
            arb(residue.numerator) / residue.denominator * theta_1
            + arb(first.numerator) / first.denominator
        )
        j_2 = (
            arb(residue.numerator) / residue.denominator * theta_2
            + arb(second.numerator) / second.denominator
        )
        signs = signs and bool(j_1 > 0) and bool(j_2 < 0)
        if m in (1, 3):
            numeric_1 = acb.integral(integrand(m), 35, 40).real
            numeric_2 = acb.integral(integrand(m), 40, 42).real
            checker.check(
                f'the closed forms agree with numerical integration at m = {m}',
                j_1.overlaps(numeric_1) and j_2.overlaps(numeric_2),
            )
    checker.check(
        'C = 70 * 2^m * d_(2m) clears r and both rational parts for m = 1, 3, 5, 7',
        cleared,
    )
    checker.check('J_1 > 0 > J_2 for m = 1, 3, 5, 7', signs)
    checker.check(
        '1176, 1200 and 1225 divide 70 * 840 and 840^2, and their product is (70 * 840)^2 / 2',
        all(58800 % c == 0 and 840**2 % c == 0 for c in QUADRATIC_CONSTANTS)
        and 2 * 1176 * 1200 * 1225 == 58800**2,
    )
    checker.check(
        '28, 30, 40 and 42 divide 840', all(840 % x == 0 for x in (28, 30, 40, 42))
    )
    coefficients = all(
        (2 * (2 * n - 3 * k) + 3 * (2 * k - n), (2 * n - 3 * k) + 2 * (2 * k - n))
        == (n, k)
        for n in range(1, 40)
        for k in range(1, 40)
    )
    checker.check(
        'with a = 2n - 3K and b = 2K - n: 2a + 3b = n and a + 2b = K', coefficients
    )


def prime_power_bases(limit: int) -> list[int]:
    """Return p at each prime power p^e up to limit, and 0 elsewhere."""
    least = list(range(limit + 1))
    for p in range(2, int(limit**0.5) + 1):
        if least[p] == p:
            for multiple in range(p * p, limit + 1, p):
                if least[multiple] == multiple:
                    least[multiple] = p
    bases = [0] * (limit + 1)
    for h in range(2, limit + 1):
        p = least[h]
        rest = h
        while rest % p == 0:
            rest //= p
        if rest == 1:
            bases[h] = p
    return bases


def f_of_s(s: Fraction) -> Fraction:
    """Return f as a function of s = (x - 35)^2."""
    return s * (s - 25) * (s - 49) / (1225 - s) ** 2


def check_sizes(checker: Checker, quick: bool) -> None:
    """Check 2: the least common multiples, the circle and the cells."""
    end = QUICK_LCM_END if quick else LCM_END
    bases = prime_power_bases(end)
    value = 1
    holds = True
    largest = Fraction(0)
    last_failure = 0
    for h in range(2, end + 1):
        if bases[h]:
            value *= bases[h]
        if h % 2:
            continue
        if h >= LCM_START:
            bits = value.bit_length()
            holds = holds and 64 * bits <= 93 * h
            largest = max(largest, Fraction(bits, h))
        elif value**2 * 2**h > 15**h:
            last_failure = h
    checker.check(
        f'64 * bitlength(d_h) <= 93 h for every even h from {LCM_START} to {end}', holds
    )
    checker.check(
        'the largest bitlength(d_h) / h is 9263/6380',
        largest == LCM_LARGEST_RATIO,
        str(largest),
    )
    checker.check('2^125 < 15^32, so 2^(93 h / 64) < (15/2)^(h/2)', 2**125 < 15**32)
    checker.check(
        'control: d_h > (15/2)^(h/2) at h = 2866, the last even h below 4000 where the bound fails',
        last_failure == LCM_LAST_FAILURE,
        f'h = {last_failure}',
    )
    tail = Fraction(1000081, 10**6) * (1 + Fraction(1, 512) + Fraction(18, 4096))
    checker.check(
        '1.000081 (1 + 1/512 + 18/4096) < 1007/1000', tail < Fraction(1007, 1000)
    )
    checker.check(
        '1007/1000 < (1/2) ln(15/2)', bool(arb(1007) / 1000 < (arb(15) / 2).log() / 2)
    )
    checker.check(
        '1 + 1/36260 < 1.000081', 1 + Fraction(1, 36260) < Fraction(1000081, 10**6)
    )
    at_minus_25 = Fraction(53 * 67 * 55 * 65 * 60 * 60, 625 * 95 * 95)
    checker.check(
        'f(-25) = 73122192/9025 < 8192',
        at_minus_25 == CIRCLE_MAXIMUM and at_minus_25 < 8192,
    )
    on_circle = True
    for i in range(-100, 101):
        t = Fraction(i, 20)
        real = 25 * (1 - t * t) / (1 + t * t)
        imaginary = 25 * 2 * t / (1 + t * t)
        square = Fraction(1)
        for root in (28, 42, 30, 40, 35, 35):
            square *= (real - root) ** 2 + imaginary**2
        square /= (625 * ((70 - real) ** 2 + imaginary**2)) ** 2
        on_circle = on_circle and square <= at_minus_25**2
    checker.check(
        '|f| <= f(-25) at 201 rational points of the circle of radius 25', on_circle
    )
    upper = True
    for i in range(4900):
        low, high = Fraction(i, 100), Fraction(i + 1, 100)
        bound = (
            high
            * max(abs(low - 25), abs(high - 25))
            * max(abs(low - 49), abs(high - 49))
        )
        upper = upper and 251 * bound < (1225 - high) ** 2
    checker.check('|f| < 1/251 on each of the 4900 cells of 0 <= s <= 49', upper)
    lower = True
    for i in range(1024, 1089):
        low, high = Fraction(i, 100), Fraction(i + 1, 100)
        lower = lower and 253 * low * (25 - high) * (49 - high) > (1225 - low) ** 2
    checker.check('f > 1/253 on each of the 65 cells of 10.24 <= s <= 10.89', lower)
    checker.check(
        'control: f > 1/252 at s = 21/2, so 251 cannot be 252',
        f_of_s(Fraction(21, 2)) > Fraction(1, 252),
    )


def check_bound_arithmetic(checker: Checker) -> None:
    """Check 3: the integer comparisons of section 5."""
    checker.check('3^12 > 2^19, so alpha > 19/12', 3**12 > 2**19)
    checker.check(
        '251^2000 < 2^8192 * 15^2000, so m > 2000', 251**2000 < 2**8192 * 15**2000
    )
    checker.check('70 * 7 / 1176 = 5/12', Fraction(70 * 7, 1176) == Fraction(5, 12))
    checker.check(
        '45/140 > 1/4 and 45/(6 * 12250) > 2^(-11)',
        Fraction(45, 140) > Fraction(1, 4)
        and Fraction(45, 6 * 12250) > Fraction(1, 2**11),
    )
    checker.check('(15 * 8192)^6 * 15^25 < 251^25', (15 * 8192) ** 6 * 15**25 < 251**25)
    checker.check(
        '(8192 * 253)^6 * 15^31 < 251^31', (8192 * 253) ** 6 * 15**31 < 251**31
    )
    checker.check(
        '(15 * 8192)^2 < 2^34 and (8192 * 253)^2 < 2^42',
        (15 * 8192) ** 2 < 2**34 and (8192 * 253) ** 2 < 2**42,
    )


def series_enclosure(base: int, bits: int) -> tuple[int, int]:
    """Enclose 2^bits * 2 atanh(1/base) between two integers."""
    scale = 2**bits
    lower = 0
    terms = 0
    power = base
    while power <= 4 * scale:
        lower += 2 * scale // ((2 * terms + 1) * power)
        power *= base * base
        terms += 1
    return lower, lower + terms + 1


def quotients(low: Fraction, high: Fraction, cap: int) -> tuple[list[int], list[int]]:
    """Return the common partial quotients of two fractions and the denominators, through the first above cap."""
    digits = []
    denominators = []
    before, current = 0, 1
    a, b = low.numerator, low.denominator
    c, d = high.numerator, high.denominator
    while True:
        if b == 0 or d == 0 or a // b != c // d:
            raise ValueError('the enclosure is too wide for this cap')
        digit = a // b
        digits.append(digit)
        if len(digits) > 1:
            before, current = current, digit * current + before
        denominators.append(current)
        if current > cap:
            return digits, denominators
        a, b = b, a - digit * b
        c, d = d, c - digit * d


def ball_endpoints(value: arb) -> tuple[Fraction, Fraction]:
    """Return exact rational endpoints of a ball."""
    mantissa, exponent = value.mid().man_exp()
    radius_mantissa, radius_exponent = value.rad().man_exp()
    middle = Fraction(int(mantissa)) * Fraction(2) ** int(exponent)
    radius = Fraction(int(radius_mantissa)) * Fraction(2) ** int(radius_exponent)
    return middle - radius, middle + radius


def check_continued_fraction(checker: Checker, quick: bool) -> None:
    """Check 4: the partial quotients of alpha, the lemma and clause (b)."""
    ln2 = series_enclosure(3, SERIES_BITS)
    ln3 = series_enclosure(2, SERIES_BITS)
    by_series = (Fraction(ln3[0], ln2[1]), Fraction(ln3[1], ln2[0]))
    ctx.prec = SERIES_BITS
    alpha_wide = arb(3).log() / arb(2).log()
    by_balls = ball_endpoints(alpha_wide)
    ctx.prec = 256
    alpha = arb(3).log() / arb(2).log()
    caps = (SMALL_CAP,) if quick else (SMALL_CAP, JUNCTION)
    for cap in caps:
        digits, denominators = quotients(*by_series, cap)
        digits_again, _ = quotients(*by_balls, cap)
        name = '2^48' if cap == SMALL_CAP else '2^8192'
        checker.check(
            f'both enclosures give the same partial quotients through {name}',
            digits == digits_again,
        )
        found = (
            len(digits),
            max(digits[1:]),
            denominators[-2].bit_length(),
            denominators[-1].bit_length(),
        )
        checker.check(
            f'through {name}: the count, the largest quotient and the bit lengths are the pinned ones',
            found == CONTINUED_FRACTION[cap],
            str(found),
        )
    checker.check(
        '8230 / (3 ln 2) < 2^13 and 57 / (3 ln 2) < 32',
        bool(8230 / (3 * arb(2).log()) < 2**13) and bool(57 / (3 * arb(2).log()) < 32),
    )
    checker.check('ln 2 / 8230 > 2^(-53)', bool(arb(2).log() / 8230 > arb(2) ** (-53)))
    digits, denominators = quotients(*by_series, LEMMA_DENOMINATORS)
    largest = max(digits[1:])
    lemma = True
    for k in range(1, LEMMA_DENOMINATORS + 1):
        below = int((alpha * k).floor().unique_fmpz())
        for n in (below, below + 1):
            lemma = lemma and bool(abs(alpha - arb(n) / k) * (largest + 2) * k * k > 1)
    checker.check(
        f'|alpha - n/K| > 1/((B + 2) K^2) for every K up to {LEMMA_DENOMINATORS}, with B = {largest}',
        lemma,
    )
    cap = SMALL_CAP if quick else JUNCTION
    digits, denominators = quotients(*by_series, cap)
    ctx.prec = SERIES_BITS + 64
    log2, log3 = arb(2).log(), arb(3).log()
    numerators = []
    before, current = 1, digits[0]
    numerators.append(current)
    for digit in digits[1:]:
        before, current = current, digit * current + before
        numerators.append(current)
    clause = True
    weak = True
    count = 0
    for n, k in zip(numerators, denominators):
        form = n * log2 - k * log3
        if not bool(form > 0):
            continue
        count += 1
        clause = clause and bool(form**6 * arb(2) ** 318 * arb(k) ** 25 > 1)
        weak = weak and bool(form * 1000 * k > 1)
    ctx.prec = 256
    checker.check(
        f'Lambda > 2^(-53) K^(-25/6) at each of the {count} upper convergents in the range',
        clause,
    )
    if not quick:
        checker.check(
            'control: Lambda > 1/(1000 K) fails at an upper convergent', not weak
        )


def cells(count: int, shift: int, available: int, clock: int) -> dict[tuple, list[int]]:
    """Group the starting ranks by their floors and availability tests."""
    groups: dict[tuple, list[int]] = {}
    for j in range(count):
        floors = tuple((j + i * shift) // count for i in range(1, clock + 1))
        tests = tuple((j + i * shift) % count < available for i in range(clock))
        groups.setdefault((floors, tests), []).append(j)
    return groups


def check_rotation(checker: Checker) -> None:
    """Check 5: the cells of the rank rotation and the first count."""
    intervals = True
    few = True
    consecutive = True
    average = True
    for count, shift, available, clock in ROTATIONS:
        groups = cells(count, shift, available, clock)
        few = few and len(groups) <= 3 * clock + 1
        total = 0
        for (_floors, tests), ranks in groups.items():
            intervals = intervals and ranks == list(
                range(ranks[0], ranks[0] + len(ranks))
            )
            ends = [(j + clock * shift) % count for j in ranks]
            consecutive = consecutive and ends == list(
                range(ends[0], ends[0] + len(ends))
            )
            total += len(ranks) * sum(tests)
        average = average and total == clock * available
    checker.check('every cell is an interval of starting ranks', intervals)
    checker.check('there are at most 3k + 1 cells', few)
    checker.check(
        'the ending ranks of a cell are consecutive, with no wrap', consecutive
    )
    checker.check('the available positions of the cells sum to k M', average)
    values = [Fraction(3 * k * (k + 1) * 2**k, 3**k) for k in range(1, 200)]
    checker.check(
        '3 k (k + 1) (2/3)^k is largest at k = 4 and 5, where it is below 12',
        max(values) == values[3] == values[4] and values[3] < 12,
    )
    checker.check(
        '3 k (k + 1) (2/3)^k < 1 at k = 26 and decreases from k = 5 on',
        values[25] < 1 and all(values[i + 1] < values[i] for i in range(4, 198)),
    )
    checker.check('2 / ln 2 < 3', bool(2 / arb(2).log() < 3))
    checker.check('5^64 < 4^64 * 3^13, so log3(5/4) < 13/64', 5**64 < 4**64 * 3**13)
    checker.check(
        '13/64 < 21/100 and 6^21 < 2^100',
        Fraction(13, 64) < Fraction(21, 100) and 6**21 < 2**100,
    )
    checker.check(
        '3^26 > 2^41 > 3^25, so z >= 2^40 gives a clock of at least 26',
        3**26 > 2**41 > 3**25,
    )


def tree(bound: int, keep: bool = False) -> tuple[list[int], list[set[int]]]:
    """Walk the tree of minima 3 <= z < bound whose path stays in [z, 5z/2]."""
    rows = [(1, 0, 1, 1, 3, bound - 1)]
    level_sizes = [1]
    members = []
    while rows:
        if keep:
            found = set()
            for _three, _c, two, residue, low, high in rows:
                step = 2 * two
                first = low + (residue - low) % step
                found.update(range(first, high + 1, step))
            members.append(found)
        following = []
        for three, c, two, _residue, low, high in rows:
            for e in (1, 2):
                three_next = 3 * three
                c_next = 3 * c + two
                two_next = two << e
                step = 2 * two_next
                residue = (two_next - c_next) * pow(three_next, -1, step) % step
                low_next, high_next = low, high
                if two_next > three_next:
                    high_next = min(high_next, c_next // (two_next - three_next))
                slope = 5 * two_next - 2 * three_next
                if slope <= 0:
                    continue
                low_next = max(low_next, -(-2 * c_next // slope))
                first = low_next + (residue - low_next) % step
                if first <= high_next:
                    following.append(
                        (three_next, c_next, two_next, residue, low_next, high_next)
                    )
        rows = following
        level_sizes.append(len(rows))
    return level_sizes, members


def confined_depth(z: int) -> int:
    """Return the number of odd steps from z that stay in [z, 5z/2]."""
    x = z
    depth = 0
    while True:
        x = 3 * x + 1
        while x % 2 == 0:
            x //= 2
        if x < z or 2 * x > 5 * z:
            return depth
        depth += 1
        if x == z:
            raise ValueError('a confined cycle')


def check_finite_range(checker: Checker, quick: bool) -> None:
    """Check 6: the comparisons of section 9 and the tree of minima."""
    checker.check(
        '2^(29 h / 50) >= 2^19 (16 + 2h) at h = 48, and from there on',
        2 ** (29 * 48) >= (2**19 * 112) ** 50
        and Fraction(29 * 2, 50 * 3) > Fraction(2, 16 + 2 * 48),
    )
    checker.check(
        '2^(29 h / 50) >= 2^7 (8 + 2h) at h = 24, and from there on',
        2 ** (29 * 24) >= (2**7 * 56) ** 50
        and Fraction(29 * 2, 50 * 3) > Fraction(2, 8 + 2 * 24),
    )
    bound = QUICK_TREE_BOUND if quick else TREE_BOUND
    sizes, _ = tree(bound)
    found = (len(sizes) - 1, max(sizes), sum(sizes))
    name = '2^45' if quick else '2^53'
    checker.check(
        f'the tree of minima below {name}: first empty depth, widest level and rows are the pinned ones',
        found == TREE[bound],
        str(found),
    )
    _, members = tree(SMALL_TREE_BOUND, keep=True)
    depths = {z: confined_depth(z) for z in range(3, SMALL_TREE_BOUND, 2)}
    agree = (
        all(
            found == {z for z, depth in depths.items() if depth >= level}
            for level, found in enumerate(members)
        )
        and max(depths.values()) == len(members) - 1
    )
    checker.check(
        'below 2^12 the tree agrees with direct iteration at every depth', agree
    )


def pair_triples(values: list[int]) -> tuple[int, int]:
    """Return the number of triples (i, d, e) of section 11 and of distinct ones."""
    index = {value: i for i, value in enumerate(values)}
    sums: dict[int, list[tuple[int, int]]] = {}
    for i, x in enumerate(values):
        for y in values:
            sums.setdefault(x + y, []).append((i, index[y]))
    triples = []
    for pairs in sums.values():
        pairs.sort()
        for (i, j), (i_next, j_next) in pairwise(pairs):
            triples.append((i, i_next - i, j - j_next))
    return len(triples), len(set(triples))


def check_tail(checker: Checker) -> None:
    """Check 7: the comparisons of sections 10 to 12 and the two lemmas of section 11."""
    checker.check(
        '2^(3 h / 16) >= 2^16 (3 + 4h) at h = 8192, and from there on',
        2**1536 >= 2**16 * (3 + 4 * 8192)
        and bool(3 * arb(2).log() / 16 > arb(4) / (3 + 4 * 8192)),
    )
    checker.check(
        '(ln 2)^2 > 1/4 and ln 2 > 2/3',
        bool(arb(2).log() ** 2 > arb(1) / 4) and bool(arb(2).log() > arb(2) / 3),
    )
    lists = (
        [j * (j + 1) // 2 for j in range(120)],
        [j * j * j + 5 * j for j in range(90)],
        [1000 * 3**j // 2**j for j in range(60)],
    )
    distinct = True
    for values in lists:
        gaps = [y - x for x, y in pairwise(values)]
        convex = all(g < h for g, h in pairwise(gaps)) and gaps[0] > 0
        total, different = pair_triples(values)
        distinct = distinct and convex and total == different
    checker.check('on three convex lists the triples (i, d, e) are distinct', distinct)
    total, different = pair_triples(list(range(30)))
    checker.check(
        'control: on an arithmetic progression the triples (i, d, e) repeat',
        different < total,
    )
    cube = list(product((0, 1), repeat=3))
    least = None
    count = 0
    uniform_only = True

    def laws(parts: int, left: int):
        if parts == 1:
            yield (left,)
            return
        for first in range(left + 1):
            for rest in laws(parts - 1, left - first):
                yield (first, *rest)

    for masses in laws(8, 8):
        count += 1
        pair_law: dict[tuple, int] = {}
        for (u, p), (v, q) in product(zip(cube, masses), repeat=2):
            key = tuple(x + y for x, y in zip(u, v))
            pair_law[key] = pair_law.get(key, 0) + p * q
        collision = sum(x * x for x in pair_law.values())
        if least is None or collision < least:
            least = collision
            uniform_only = masses == (1,) * 8
        elif collision == least:
            uniform_only = False
    checker.check(
        'on the cube {0, 1}^3 each of the 6435 laws with masses in eighths has collision probability at least (3/8)^3, with equality at the uniform law only',
        count == 6435 and Fraction(least, 8**4) == Fraction(3, 8) ** 3 and uniform_only,
    )
    checker.check(
        '221 * 125 < 1152 * 24, so (17/18)(13/64) < 24/125', 221 * 125 < 1152 * 24
    )
    checker.check('12^24 < 2^125, so 12^(24/125) < 2', 12**24 < 2**125)
    checker.check('9 + 53 * 24/125 < 20', 9 * 125 + 53 * 24 < 20 * 125)
    checker.check(
        '2^(h/125) >= 2^20 (57 + 6h) at h = 8192, and from there on',
        2**8192 >= (2**20 * (57 + 6 * 8192)) ** 125
        and Fraction(2, 3 * 125) > Fraction(6, 57 + 6 * 8192),
    )
    alpha = arb(3).log() / arb(2).log()
    sigma = (2 - 2 * alpha / 3) * (arb(5) / 4).log() / arb(3).log()
    checker.check(
        '0.191609 < sigma < 0.191610',
        bool(arb('0.191609') < sigma) and bool(sigma < arb('0.191610')),
    )
    checker.check('(31/6) sigma < 124/125', bool(31 * sigma / 6 < arb(124) / 125))
    wider = [
        31 * (2 - 2 * alpha / 3) * (arb(width) / 2000).log() / (6 * arb(3).log())
        for width in (2505, 2506)
    ]
    checker.check(
        'the exponent of the second count times 31/6 passes 1 between the factors 2.505 and 2.506',
        bool(wider[0] < 1) and bool(wider[1] > 1),
    )
    checker.check(
        'control: (31/6) log3(5/4) > 1, so the first count alone does not cross',
        bool(31 * (arb(5) / 4).log() / (6 * arb(3).log()) > 1),
    )
    checker.check(
        'control: (53/10) sigma > 1, so the exponent 43/10 would not do',
        bool(53 * sigma / 10 > 1),
    )


def word_cycle(word: tuple[int, ...]) -> list[Fraction]:
    """Return the rational odd points x_i with 2^(e_i) x_(i+1) = 3 x_i + 1 for an exponent word."""
    count = len(word)
    denominator = 2 ** sum(word) - 3**count
    points = []
    for start in range(count):
        rotated = word[start:] + word[:start]
        numerator = 0
        prefix = 0
        for i, e in enumerate(rotated):
            numerator += 3 ** (count - 1 - i) * 2**prefix
            prefix += e
        points.append(Fraction(numerator, denominator))
    return points


def check_controls(checker: Checker) -> None:
    """Check 8: other maps and rational cycles."""
    checker.check(
        '3x - 1: 5 -> 7 -> 5, with spread 7/5 < 5/2',
        (3 * 5 - 1) // 2 == 7 and (3 * 7 - 1) // 4 == 5,
    )
    small = word_cycle((1, 2, 2))
    checker.check(
        'the rational cycle 23/5, 37/5, 29/5 has exponents 1, 2, 2 and lies in one octave',
        small == [Fraction(23, 5), Fraction(37, 5), Fraction(29, 5)]
        and max(small) < 2 * min(small),
    )
    denominator, least, greatest, clock, starts, ends, quotient = CONTROL
    points = word_cycle(CONTROL_WORD)
    count = len(points)
    period = sum(CONTROL_WORD)
    closes = all(
        (3 * x + 1) / 2**e == points[(i + 1) % count]
        for i, (x, e) in enumerate(zip(points, CONTROL_WORD))
    )
    z = min(points)
    checker.check(
        'the control cycle closes, with the pinned denominator, least point and greatest point below 5z/2',
        closes
        and z == Fraction(least, denominator)
        and max(points) == Fraction(greatest, denominator)
        and 2 * max(points) < 5 * z,
    )
    tolls = [2 if x < 2 * z else 1 for x in points]
    normalized = [t * x for t, x in zip(tolls, points)]
    order = sorted(range(count), key=lambda i: normalized[i])
    rank = {i: r for r, i in enumerate(order)}
    shift = period - count
    rotates = all(
        (rank[(i + 1) % count] - rank[i]) % count == shift for i in range(count)
    )
    listed = [normalized[i] for i in order]
    gaps = [y - x for x, y in pairwise(listed)]
    checker.check(
        'in the control the ranks advance by n - K and the normalized list is strictly convex',
        rotates and all(g < h for g, h in pairwise(gaps)),
    )
    toll_at = [tolls[i] for i in order]
    available = sum(1 for y in listed if 2 * y <= 5 * z)
    checker.check(
        'in the control 3^5 < 4z <= 3^6, and three of the six available ranks have toll 1',
        3**5 < 4 * z <= 3**6
        and available == 6
        and toll_at[:6].count(1) == 3
        and set(toll_at[6:]) == {2},
    )
    identity = True
    for j in range(count):
        advance = [i + (j + i * shift) // count for i in range(clock + 1)]
        right = 3**clock * listed[j] + sum(
            3 ** (clock - 1 - i) * 2 ** advance[i] * toll_at[(j + i * shift) % count]
            for i in range(clock)
        )
        end = (j + clock * shift) % count
        identity = identity and 2 ** advance[clock] * listed[end] == right
    checker.check(
        'in the control the endpoint identity holds from every starting rank', identity
    )
    groups = cells(count, shift, available, clock)
    together = any(set(starts) <= set(ranks) for ranks in groups.values())
    words = [
        tuple(toll_at[(j + i * shift) % count] for i in range(clock)) for j in starts
    ]
    finish = tuple((j + clock * shift) % count for j in starts)
    difference = listed[finish[1]] - listed[finish[0]]
    checker.check(
        'control: two starting ranks in one cell have the same tolls and endpoints that differ by 3^6 * 14108 / q',
        together
        and words[0] == words[1]
        and finish == ends
        and difference == Fraction(3**clock * quotient, denominator)
        and denominator % 3 != 0,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    check_integrals(checker)
    check_sizes(checker, args.quick)
    check_bound_arithmetic(checker)
    check_continued_fraction(checker, args.quick)
    check_rotation(checker)
    check_finite_range(checker, args.quick)
    check_tail(checker)
    check_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
