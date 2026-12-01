#!/usr/bin/env python3
"""Checks for L13531 (two windows of parities and the starts above half their bits).

T is the shortcut map: n/2 for even n and (3n + 1)/2 for odd n. The parity
word of n of length r is the list of the parities of T^0(n), ..., T^(r-1)(n).
For a word w with a ones, a_i of them among its first i letters,
C(w) = sum over the ones at positions i of 2^i 3^(a - a_(i+1)), and
D_z = 1 + 6 z^2 + z^4.

Checks:

1. Words. For every residue n modulo 2^10: 2^r T^r(n) = 3^a n + C(w); the map
   from residues to words is a bijection; and T^t(n + 2^t) = T^t(n) + 3^(a_t)
   for every t < 10. For 300 pseudo-random words of 60 letters cut into five
   pieces, C of the word is the sum over the pieces [s, t) of
   2^s 3^(a - a_t) C(piece).
2. The energy, exactly. Give the residue n modulo 2^r the weight
   prod of z_i over the ones of its word. The sum of the products of four
   weights over n_1 + n_2 = n_3 + n_4 (mod 2^r) is at most prod D_(z_i): for
   r = 12 and z = 1, 3/2, 8/5, 33/20, 17/10, with equality at z = 1; for
   r = 15 and z = 3/2, where the quotient is 0.9800905166...; and for r = 15
   with z = 3/2 on eight letters and 9/4 on the last seven, where it is
   0.8538956983...
3. Regular words. For every word of 12 letters and d = 11/1000, 28/1000 and
   70/1000: if 3^a <= 2^(t + d r) for every suffix of length t with a ones,
   then C(w) <= r 2^((1 + d) r).
4. The margins of the separation: (3/4) log2 3 and (7/10) log2 3 exceed
   1 + 70/1000 + 1/5000 by more than 1/30; log2 6 * (1 + 1.0702/9) < 4.
   A control at a small size, where the conclusion fails: with h = 90,
   r = 9, q = 100, M = 2^10, P = 2^91 and D = 3^9, the words of the residues
   3, 87, 2 and 289 modulo 2^9 have C = 269, 121, 350, 143 and bins 385, 694,
   444, 635; the bin sums 385 + 694 and 444 + 635 are equal while
   269 + 121 differs from 350 + 143.
5. The calculus of the rates. 9 (w + 6)^2 - 32 (6w + 4) = (3w - 14)^2 at
   twenty rational w; the derivative at 0 of (1/4) ln D_(z e^t) is
   (3 z^2 + z^4)/D_z, checked as a difference quotient in ball arithmetic;
   and for three pairs (e, k) the least value of (e t + k r)^2 / t over the
   integers 1 <= t <= r = 2000 is at least 4 e k r or (e + k)^2 r.
6. The elementary schedule: 43 tests at the tilts 3/2, 31/20, 8/5, 33/20,
   17/10 with sigma = 1241/50000. All quantities are fractions rounded up
   on a grid of 10^-12, with binary logarithms rounded outwards on a grid of
   10^-15. The height falls at each test, ends at 0.4998845034... < 1/2, and
   the clock ends at 15.9349213417... < 16.
7. The first schedule with two windows: 39 rows at (z, d) = (3/2, 11/1000),
   (8/5, 19/1000), (33/20, 28/1000) with sigma = 101/4000. Final height
   499462468363/10^12 < 1/2 and clock 15616284440138/10^12 < 16.
8. The second schedule with two windows: 39 rows (m, z, D*) with
   sigma = 261/10000. It has 1,238 inequalities for the long windows and 39
   for the short one, each checked at the two ends v = 1/2 and v = x. Final
   height 499780954249/10^12 < 1/2 and clock 15872135842069/10^12 < 16; the
   largest 1 + gamma is 5569/5000 and the largest A + 2B' is below 0.64008.
9. The exponents of clause (d), at z = 17/10, d = 28/1000, t = 6309/10000:
   t log2 3 < 0.99996; the exponent of the complementary class is below
   0.9493193 and that of the regular class below 0.948789; and
   H_2(1/log2 3) = 0.9499555...

What the run cannot show: clauses (b), (c) and (d) are asymptotic, and the
size from which clauses (c) and (d) hold is not effective. Check 4 shows by
an example that the separation is false at small sizes, so no computation
on small cylinders can test it. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13531_two_parity_windows_half_floor/evidence/main.py

Runtime: a few seconds. With --quick the energy is computed at 10 letters
only and the regular words have 10 letters.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction

from flint import arb, ctx, fmpq, fmpz_poly

from tools import Checker, evidence_parser

GRID = 10**15
ROUND = 10**12
SCHEDULE = (
    [(9, 1435, 15), (9, 1455, 17), (9, 1470, 19), (9, 1485, 22), (9, 1490, 23)]
    + [(9, 1495, 24), (9, 1490, 24)]
    + [(10, 1530, top) for top in (27, 27, 28, 29, 30, 31, 31, 32)]
    + [(11, 1555, top) for top in (32, 33, 34, 34, 34, 35)]
    + [(11, 1560, 35)]
    + [(12, 1575, top) for top in [35] + [36] * 5 + [37] * 11]
)


def shortcut(x: int) -> int:
    """Return the shortcut map at x."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def word_of(n: int, length: int) -> list[int]:
    """Return the parity word of n of the given length."""
    letters = []
    for _ in range(length):
        letters.append(n % 2)
        n = shortcut(n)
    return letters


def offset(letters: list[int]) -> int:
    """Return C(w)."""
    ones = sum(letters)
    total = seen = 0
    for i, letter in enumerate(letters):
        if letter:
            seen += 1
            total += (1 << i) * 3 ** (ones - seen)
    return total


def log2_bounds(value: Fraction) -> tuple[Fraction, Fraction]:
    """Return a lower and an upper bound of log2(value) on the grid 10^-15."""
    ball = arb(fmpq(value.numerator, value.denominator)).log() / arb(2).log() * GRID
    low = ball.floor().unique_fmpz()
    high = ball.ceil().unique_fmpz()
    if low is None or high is None:
        raise ValueError('a logarithm is too close to the grid')
    return Fraction(int(low), GRID), Fraction(int(high), GRID)


def up(value: Fraction) -> Fraction:
    """Round a fraction up to the grid 10^-12."""
    return Fraction(-((-value.numerator * ROUND) // value.denominator), ROUND)


def down(value: Fraction) -> Fraction:
    """Round a fraction down to the grid 10^-12."""
    return Fraction((value.numerator * ROUND) // value.denominator, ROUND)


def check_words(checker: Checker) -> None:
    """Check the offset identity, the bijection, the lift and the pieces."""
    length = 10
    good = True
    seen = set()
    for n in range(1 << length):
        letters = word_of(n, length)
        seen.add(tuple(letters))
        x = n
        for _ in range(length):
            x = shortcut(x)
        good = good and (1 << length) * x == 3 ** sum(letters) * n + offset(letters)
        y, lifted = n, n
        for t in range(length):
            lifted_now = n + (1 << t)
            for _ in range(t):
                lifted_now = shortcut(lifted_now)
            good = good and lifted_now == y + 3 ** sum(letters[:t])
            y = shortcut(y)
        del lifted
    checker.check(
        'for every residue modulo 2^10: the offset identity, the bijection with words,'
        ' and T^t(n + 2^t) = T^t(n) + 3^(a_t)',
        good and len(seen) == 1 << length,
    )
    source = random.Random(13531)
    pieces = True
    for _ in range(300):
        letters = [source.randrange(2) for _ in range(60)]
        cuts = [0, *sorted(source.sample(range(1, 60), 4)), 60]
        ones = sum(letters)
        total = 0
        for s, t in zip(cuts, cuts[1:]):
            total += (1 << s) * 3 ** (ones - sum(letters[:t])) * offset(letters[s:t])
        pieces = pieces and total == offset(letters)
    checker.check('C of a word is the sum of the shifted offsets of its pieces, 300 words', pieces)


def energy_ratio(tilts: list[Fraction]) -> Fraction:
    """Return the energy of the weighted cylinder divided by the product of the D_z."""
    length = len(tilts)
    weights = []
    for n in range(1 << length):
        value = 1
        for letter, z in zip(word_of(n, length), tilts):
            value *= z.numerator if letter else z.denominator
        weights.append(value)
    square = fmpz_poly(weights) * fmpz_poly(weights)
    size = 1 << length
    folded = [0] * size
    for index, coefficient in enumerate(square.coeffs()):
        folded[index % size] += int(coefficient)
    bound = 1
    for z in tilts:
        p, q = z.numerator, z.denominator
        bound *= q**4 + 6 * p**2 * q**2 + p**4
    return Fraction(sum(value * value for value in folded), bound)


def check_energy(checker: Checker, quick: bool) -> None:
    """Check the energy bound exactly on small cylinders."""
    length = 10 if quick else 12
    tilts = (Fraction(1), Fraction(3, 2), Fraction(8, 5), Fraction(33, 20), Fraction(17, 10))
    ratios = [energy_ratio([z] * length) for z in tilts]
    checker.check(
        f'r = {length}: the energy is at most D_z^r at z = 1, 3/2, 8/5, 33/20, 17/10,'
        ' with equality at z = 1',
        ratios[0] == 1 and all(ratio < 1 for ratio in ratios[1:]),
    )
    if quick:
        return
    plain = energy_ratio([Fraction(3, 2)] * 15)
    tilted = energy_ratio([Fraction(3, 2)] * 8 + [Fraction(9, 4)] * 7)
    checker.check(
        'r = 15: energy / bound = 0.9800905166... at z = 3/2, and 0.8538956983... with 9/4'
        ' on the last seven letters',
        Fraction(9800905166, 10**10) < plain < Fraction(9800905167, 10**10)
        and Fraction(8538956983, 10**10) < tilted < Fraction(8538956984, 10**10),
    )


def check_regular(checker: Checker, length: int) -> None:
    """Check the bound on C for the words whose suffixes are regular."""
    good = True
    regular = 0
    for thousandths in (11, 28, 70):
        for n in range(1 << length):
            letters = word_of(n, length)
            ones = 0
            passes = True
            for t in range(1, length + 1):
                ones += letters[length - t]
                if 3 ** (1000 * ones) > 2 ** (1000 * t + thousandths * length):
                    passes = False
                    break
            if passes:
                regular += 1
                good = good and offset(letters) ** 1000 <= length**1000 * 2 ** (
                    (1000 + thousandths) * length
                )
    checker.check(
        f'every regular word of {length} letters has C <= r 2^((1 + d) r), at three cutoffs'
        f' ({regular} regular words)',
        good and regular > 0,
    )


def check_separation(checker: Checker) -> None:
    """Check the margins of the separation and a small case where it fails."""
    ctx.prec = 200
    alpha = arb(3).log() / arb(2).log()
    need = arb(1) + arb(70) / 1000 + arb(1) / 5000
    checker.check(
        '(3/4) log2 3 and (7/10) log2 3 exceed 1 + 70/1000 + 1/5000 by more than 1/30;'
        ' log2 6 (1 + 1.0702/9) < 4',
        bool(arb(7) / 10 * alpha > need + arb(1) / 30)
        and bool(arb(3) / 4 * alpha > need + arb(1) / 30)
        and bool((1 + alpha) * (1 + arb('1.0702') / 9) < 4),
    )
    modulus, multiplier, bins = 1 << 91, 3**9, 1 << 10
    inverse = pow(multiplier, -1, modulus)
    data = []
    for n in (3, 87, 2, 289):
        letters = word_of(n, 9)
        constant = offset(letters)
        data.append((sum(letters), constant, (-inverse * constant % modulus) * bins // modulus))
    checker.check(
        'a small case where separation fails: C = 269, 121, 350, 143, bins 385, 694, 444, 635;'
        ' equal bin sums, unequal sums of C',
        data == [(4, 269, 385), (4, 121, 694), (4, 350, 444), (4, 143, 635)]
        and 385 + 694 == 444 + 635
        and 269 + 121 != 350 + 143,
    )


def check_rates(checker: Checker) -> None:
    """Check the three facts of calculus behind the rates."""
    identity = all(
        9 * (w + 6) ** 2 - 32 * (6 * w + 4) == (3 * w - 14) ** 2
        for w in (Fraction(k, 7) for k in range(14, 34))
    )
    ctx.prec = 300
    z = arb(3) / 2
    step = arb(2) ** (-60)

    def root_log(value: arb) -> arb:
        return (1 + 6 * value**2 + value**4).log() / 4

    quotient = (root_log(z * step.exp()) - root_log(z)) / step
    slope = (3 * z**2 + z**4) / (1 + 6 * z**2 + z**4)
    checker.check(
        '9 (w + 6)^2 - 32 (6w + 4) = (3w - 14)^2; the derivative of (1/4) ln D at z = 3/2'
        ' is (3 z^2 + z^4)/D_z',
        identity and bool(abs(quotient - slope) < arb(2) ** (-50)),
    )
    length = 2000
    good = True
    for e, k in (
        (Fraction(309, 10000), Fraction(11, 1585)),
        (Fraction(1, 800), Fraction(28, 1585)),
        (Fraction(1, 100), Fraction(1, 100)),
    ):
        least = min((e * t + k * length) ** 2 / t for t in range(1, length + 1))
        claimed = 4 * e * k * length if e >= k else (e + k) ** 2 * length
        good = good and least >= claimed
    checker.check(
        'the least value of (e t + k r)^2 / t over 1 <= t <= r is 4 e k r or (e + k)^2 r,'
        ' three pairs',
        good,
    )


def elementary(alpha_up: Fraction) -> tuple[bool, Fraction, Fraction]:
    """Run the 43 tests of the elementary bound."""
    sigma = Fraction(1241, 50000)
    x, clock = Fraction(1), Fraction(0)
    falls = True
    for z, count in (
        (Fraction(3, 2), 5),
        (Fraction(31, 20), 3),
        (Fraction(8, 5), 5),
        (Fraction(33, 20), 9),
        (Fraction(17, 10), 21),
    ):
        sum_up = log2_bounds(1 + z)[1]
        z_low = log2_bounds(z)[0]
        a = up((sum_up - 1) / z_low)
        b = up(sigma / z_low)
        for _ in range(count):
            u = up(a * x + b)
            falls = falls and alpha_up * u < x
            x = up(alpha_up * u)
            clock += u
    return falls, x, clock


def first_schedule(alpha_low: Fraction, alpha_up: Fraction) -> tuple[bool, Fraction, Fraction]:
    """Run the 39 rows of the first schedule with two windows."""
    sigma = Fraction(101, 4000)
    x, clock = Fraction(1), Fraction(0)
    good = True
    for z, d, count in (
        (Fraction(3, 2), Fraction(11, 1000), 10),
        (Fraction(8, 5), Fraction(19, 1000), 13),
        (Fraction(33, 20), Fraction(28, 1000), 16),
    ):
        p = z / (1 + z)
        gamma = (1 + d + Fraction(1, 5000)) / 14
        xi = 1 - log2_bounds(1 + (2 * p - 1) ** 4)[1]
        k = d / Fraction(1585, 1000)
        e = Fraction(6309, 10000) - p
        good = good and e > 0
        rate = Fraction(2000, 694) * (4 * k * e if e >= k else (k + e) ** 2)
        first = 9 * rate / 14
        second = (2 * p - Fraction(3, 4)) ** 2 / (14 * Fraction(694, 1000))
        sum_up = log2_bounds(1 + z)[1]
        z_low = log2_bounds(z)[0]
        for _ in range(count):
            third = (xi / 14 - gamma * (1 - sigma / x)) / (1 + gamma)
            g = down(min(first, second, third)) - Fraction(1, ROUND)
            a = up((sum_up - 1 - g) / z_low)
            b = up(sigma / z_low)
            u = up(a * x + b)
            good = (
                good and g > 0 and (1 + gamma) * alpha_low * a - gamma > 0 and alpha_up * u < x
            )
            x = up(alpha_up * u)
            clock += up((1 + gamma) * u)
    return good, x, clock


def rate_of(e: Fraction, k: Fraction, v: Fraction, log_two: Fraction) -> Fraction:
    """Return the rate R(e, k, v) of the second schedule."""
    inner = 4 * k * e if e >= k else max(Fraction(0), k + e) ** 2
    return inner / (2 * v * log_two)


def second_schedule(alpha_up: Fraction) -> tuple[bool, Fraction, Fraction, int, Fraction, Fraction]:
    """Run the 39 rows of the second schedule; return also the counts and two maxima."""
    sigma = Fraction(261, 10000)
    log_two = Fraction(693148, 10**6)
    alpha_plus = Fraction(1584963, 10**6)
    inverse_minus = Fraction(6309297, 10**7)
    x, clock = Fraction(1), Fraction(0)
    good = True
    long_count = 0
    largest_ab = largest_gamma = Fraction(0)
    for m, tilt, top in SCHEDULE:
        z = Fraction(tilt, 1000)
        p = z / (1 + z)
        low_count = 2 * (p - Fraction(35, 100)) ** 2 / log_two
        p_energy = (3 * z**2 + z**4) / (1 + 6 * z**2 + z**4)
        xi = 1 - log2_bounds(1 + (2 * p - 1) ** 4)[1]
        sum_up = log2_bounds(1 + z)[1]
        z_low = log2_bounds(z)[0]
        fails = [Fraction(0)] + [
            min(
                low_count,
                rate_of(inverse_minus - p, Fraction(i, 1000) / alpha_plus, p * (1 - p), log_two),
            )
            for i in range(1, top + 1)
        ]
        saves = [Fraction(0)] + [
            rate_of(
                inverse_minus - p_energy, Fraction(i, 1000) / alpha_plus, Fraction(9, 32), log_two
            )
            for i in range(1, top + 1)
        ]
        pairs = [(Fraction(0), min(low_count, (m - 4) * fails[top]) / m)]
        for i in range(1, top + 1):
            gamma = (1 + Fraction(i, 1000) + Fraction(1, 5000)) / m
            pairs.append(
                (gamma, (xi + (m - 8) * fails[i - 1] + 4 * min(fails[i - 1], saves[i - 1])) / m)
            )
            largest_gamma = max(largest_gamma, gamma)
        long_count += top
        ends = (Fraction(1, 2), x)
        values = [
            up(max((v * sum_up - (v * (1 + s) - sigma) / (1 + g)) / z_low for g, s in pairs))
            for v in ends
        ]
        slope = (values[1] - values[0]) / (ends[1] - ends[0])
        largest_ab = max(largest_ab, slope + 2 * (values[0] - slope * ends[0]))
        good = (
            good
            and m >= 9
            and top <= 70
            and all(
                (1 + g) * (v * sum_up - value * z_low) - s * v <= v - sigma
                for v, value in zip(ends, values)
                for g, s in pairs
            )
        )
        height = up(
            max((1 + g) * alpha_up * value - g * v for v, value in zip(ends, values) for g, _ in pairs)
        )
        good = good and height < x
        x = height
        clock += up(max((1 + g) * value for value in values for g, _ in pairs))
    return good, x, clock, long_count, largest_ab, largest_gamma


def check_schedules(checker: Checker) -> None:
    """Check the three schedules of the proof."""
    ctx.prec = 400
    alpha_low, alpha_up = log2_bounds(Fraction(3))
    falls, x, clock = elementary(alpha_up)
    checker.check(
        'the elementary schedule: 43 tests, the height falls at each, ends at 0.4998845034...'
        ' < 1/2, clock 15.9349213417... < 16',
        falls
        and Fraction(4998845034, 10**10) < x < Fraction(4998845035, 10**10)
        and Fraction(159349213417, 10**10) < clock < Fraction(159349213418, 10**10),
    )
    good, x, clock = first_schedule(alpha_low, alpha_up)
    checker.check(
        'the first schedule with two windows: 39 rows, final height 499462468363/10^12 < 1/2,'
        ' clock 15616284440138/10^12 < 16',
        good and x == Fraction(499462468363, 10**12) and clock == Fraction(15616284440138, 10**12),
    )
    good, x, clock, long_count, largest_ab, largest_gamma = second_schedule(alpha_up)
    checker.check(
        'the second schedule: 39 rows, 1,238 long and 39 short inequalities at both ends,'
        ' final height 499780954249/10^12 < 1/2, clock 15872135842069/10^12 < 16',
        good
        and len(SCHEDULE) == 39
        and long_count == 1238
        and x == Fraction(499780954249, 10**12)
        and clock == Fraction(15872135842069, 10**12)
        and x < Fraction(1, 2)
        and clock < 16,
    )
    checker.check(
        'in the second schedule the largest 1 + gamma is 5569/5000 and the largest A + 2B\''
        ' is below 0.64008',
        1 + largest_gamma == Fraction(5569, 5000) and largest_ab < Fraction(64008, 10**5),
    )


def check_visits(checker: Checker) -> None:
    """Check the exponents of clause (d)."""
    ctx.prec = 300
    two = arb(2).log()
    alpha = arb(3).log() / two
    z, d, t = arb(17) / 10, arb(28) / 1000, arb(6309) / 10000
    p = z / (1 + z)
    gamma = (1 + d + arb(1) / 5000) / 14
    xi = 1 - (1 + (2 * p - 1) ** 4).log() / two
    k = d / arb('1.585')
    e = arb('0.6309') - p
    rate = 2 / arb('0.694') * (k + e) ** 2
    value = (1 + z).log() / two - t * z.log() / two
    free = value - min(9 * rate / 14, (2 * p - arb(3) / 4) ** 2 / (14 * arb('0.694')))
    regular = (1 + gamma) * value - xi / 14
    inverse = 1 / alpha
    entropy = -(inverse * inverse.log() + (1 - inverse) * (1 - inverse).log()) / two
    checker.check(
        't log2 3 < 0.99996; the complementary class has exponent below 0.9493193 and the'
        ' regular class below 0.948789; H_2(1/log2 3) = 0.9499555...',
        bool(alpha * t < arb('0.99996'))
        and bool(e > 0)
        and bool(e < k)
        and bool(free < arb('0.9493193'))
        and bool(regular < arb('0.948789'))
        and bool(abs(entropy - arb('0.9499555')) < arb('1e-7')),
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_words(checker)
    check_energy(checker, args.quick)
    check_regular(checker, 10 if args.quick else 12)
    check_separation(checker)
    check_rates(checker)
    check_schedules(checker)
    check_visits(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
