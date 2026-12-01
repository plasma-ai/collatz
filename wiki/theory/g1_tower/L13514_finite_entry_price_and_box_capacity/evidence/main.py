#!/usr/bin/env python3
"""Exact checks for L13514 (entry price, box capacity, grouped blocks).

T is the shortcut map: T(x) = x/2 for even x and (3x + 1)/2 for odd x. At
depth d put a = floor(d log2 3) - 2, D = 3^d, A = 2^a, c = D - 2^d,
s = A/D and v = c/D. A follower of a word b_0 ... b_(L-1) is a positive
integer whose parity word begins with the blocks 1^d 0^(a-d+b_i).

Checks (section numbers are those of the proof page):

1. Section 2, the entry price, run in full at depths 7 to 10, where
   k = 0, 0, 2, 2. For sampled words of the least admissible length L and
   two followers of each: the records of the box are integers in
   [0, (m + 1) 2^p], below A; the box has more than 2^(p^2) vectors and
   p^2 > a k; two vectors with equal records are found; their difference
   Q has contact n with P = (Q H)_(<= m) and a first coefficient of
   valuation below a; A_n P_n has integer coefficients within 2^j R_0;
   the identity (2.2) at t = n; the cleared integer is divisible by
   2^(a n) c_(n-p) and is not 0; and the bound (2.1) holds.
2. Section 3, the capacity. For a = 2 with lags among 0 to 3, and a = 3
   with lags among 0 to 2, weights 2^0 to 2^3 and every range of digits:
   each box that meets the hypothesis has at most a^2 bits. For a = 1 to
   8 the allowance (a - |j - j*|)_+ sums to a^2 over the integers.
3. Section 4, the grouped example, at (d, l) = (41, 8), (41, 13) and
   (67, 21): the divisibility and the size of the coefficients, the
   m - 2 vanishing records, the value and the valuation of the next
   record, and a positive integer follower of the word.
4. A control for check 1: a word one letter shorter than the least
   admissible length does not satisfy the hypothesis 2^L > 2^(a+1) D^m.

What the run cannot show: clause (a) at the depths where it is strong.
The run executes its proof at depths 7 to 10, where the bound itself is
weak; the bound of about a^2 bits is the argument on the proof page. All
arithmetic is exact, in integers and rationals. The program reads no input
and writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13514_finite_entry_price_and_box_capacity/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import combinations, product

from tools import Checker, evidence_parser

GROUPED = ((41, 8), (41, 13), (67, 21))


class Stream:
    """A fixed pseudo-random sequence."""

    def __init__(self, seed: int) -> None:
        """Start the sequence at a seed."""
        self.state = seed

    def below(self, bound: int) -> int:
        """Return the next value, reduced modulo a bound."""
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) % 2**64
        return (self.state >> 33) % bound


class Depth:
    """The constants of one depth, the parameters of section 2, and followers."""

    def __init__(self, d: int) -> None:
        """Set a, D, A, c and p, m, k, n for the depth d."""
        self.d = d
        self.big = 3**d
        self.a = self.big.bit_length() - 3
        self.small = 1 << self.a
        self.toll = self.big - (1 << d)
        self.p = self.a - (2 * self.a + 1).bit_length() - 2
        self.m = 2 * self.p
        self.k = (self.p**2 - 1) // self.a
        self.n = self.m + self.k + 1
        self.length = max(self.n, self.a + 1 + (self.big**self.m).bit_length())

    def least(self, word: list[int]) -> tuple[int, int]:
        """Return the least follower of a word and the modulus of its cylinder."""
        power, exponent, total = 1, 0, 0
        for letter in word:
            total = self.big * total + (self.toll << exponent)
            power *= self.big
            exponent += self.a + letter
        modulus = 1 << exponent
        follower = -total * pow(power, -1, modulus) % modulus
        return follower or modulus, modulus

    def heads(self, word: list[int], x: int) -> list[int] | None:
        """Return the heads of x along the word, or None if one is not integral."""
        found = [x]
        for letter in word:
            numerator = self.big * found[-1] + self.toll
            if numerator % (self.small << letter):
                return None
            found.append(numerator >> (self.a + letter))
        return found


def evaluate(polynomial: list[int], point: Fraction) -> Fraction:
    """Return the value of an integer polynomial at a rational point."""
    value = Fraction(0)
    for coefficient in reversed(polynomial):
        value = value * point + coefficient
    return value


def records(depth: Depth, sums: list[int], digits: list[int]) -> tuple[int, ...] | None:
    """Return the records of a vector of the box, or None if one is not integral."""
    p, m = depth.p, depth.m
    found = []
    for i in range(m + 1, m + depth.k + 1):
        total = Fraction(0)
        for j, digit in enumerate(digits):
            weight = digit << max(j - p, 0)
            total += Fraction(weight << sums[i - j], 1 << sums[i - p])
        if total.denominator != 1:
            return None
        found.append(total.numerator)
    return tuple(found)


def collision(depth: Depth, sums: list[int], stream: Stream) -> tuple[list[int], bool]:
    """Return the difference of two box vectors with equal records, and a range flag."""
    p, m = depth.p, depth.m
    seen: dict[tuple[int, ...], list[int]] = {}
    in_range = True
    while True:
        digits = [stream.below((1 << (p - abs(j - p))) + 1) for j in range(m + 1)]
        found = records(depth, sums, digits)
        in_range &= found is not None and all(
            0 <= r <= (m + 1) << p for r in found or ()
        )
        other = seen.get(found)
        if other is not None and other != digits:
            return [x - y for x, y in zip(digits, other, strict=True)], in_range
        seen[found] = digits


def check_price(checker: Checker, quick: bool) -> None:
    """Checks 1 and 4: the proof of section 2, run at small depths."""
    stream = Stream(20261130)
    labels = (
        'the records are integers in [0, (m + 1) 2^p], which is below A',
        'the box has more than 2^(p^2) vectors, and p^2 > a k',
        'Q H - P has no term below degree n, and the first coefficient of Q has '
        'valuation below a',
        'A_n P_n has integer coefficients, the j-th within 2^j R_0, and R_0 < A',
        'the identity (2.2) at t = n',
        'the cleared integer is divisible by 2^(a n) c_(n-p) and is not 0',
        'the bound (2.1)',
    )
    flags = [True] * len(labels)
    shorter = True
    tested = 0
    for d in (7, 8, 9) if quick else (7, 8, 9, 10):
        depth = Depth(d)
        a, p, m, k, n = depth.a, depth.p, depth.m, depth.k, depth.n
        point = Fraction(depth.small, depth.big)
        ratio = Fraction(depth.toll, depth.big)
        size = 1
        for j in range(m + 1):
            size *= (1 << (p - abs(j - p))) + 1
        flags[1] &= size > 1 << (p * p) and p * p > a * k and (m + 1) << p < depth.small
        shorter &= (
            depth.length == n or 1 << (depth.length - 1) <= (2 << a) * depth.big**m
        )
        shorter &= 1 << depth.length > (2 << a) * depth.big**m
        for _ in range(2):
            word = [stream.below(2) for _ in range(depth.length)]
            sums = [0]
            for letter in word:
                sums.append(sums[-1] + letter)
            series = [1 << value for value in sums]
            delta, in_range = collision(depth, sums, stream)
            flags[0] &= in_range
            q = [value << max(j - p, 0) for j, value in enumerate(delta)]
            mass = sum(abs(value) << abs(j - p) for j, value in enumerate(delta))
            product_ = [
                sum(q[j] * series[i - j] for j in range(min(m, i) + 1))
                for i in range(n + m)
            ]
            first = next(value for value in q if value)
            flags[2] &= (
                all(value == 0 for value in product_[m + 1 : n])
                and first % depth.small != 0
                and sum(abs(value) for value in q) <= mass
            )
            numerator = product_[: m + 1]
            # P_n = (P - Q sum_(i<n) c_i z^i) / (c_n z^n); its coefficients times A_n
            shifted = [
                Fraction(
                    -sum(q[lag] * series[n + j - lag] for lag in range(j + 1, m + 1)),
                    series[n - p],
                )
                for j in range(m)
            ]
            flags[3] &= mass < depth.small and all(
                value.denominator == 1 and abs(value) <= mass << j
                for j, value in enumerate(shifted)
            )
            scale = Fraction(series[n], series[n - p])
            least, modulus = depth.least(word)
            for x in (least, least + modulus):
                heads = depth.heads(word, x)
                tested += 1
                left = x * evaluate(q, point) + ratio * evaluate(numerator, point)
                later = sum(value * point**j for j, value in enumerate(shifted)) / scale
                flags[4] &= left == series[n] * point**n * (
                    heads[n] * evaluate(q, point) + ratio * later
                )
                cleared = depth.big ** (m + 1) * left
                flags[5] &= (
                    cleared.denominator == 1
                    and cleared != 0
                    and cleared.numerator % ((1 << (a * n)) * series[n - p]) == 0
                )
                flags[6] &= (x + 1) * depth.big ** (m + 1) > 1 << (
                    a * k - a - 1 + sums[n - p] + a * (m + 1)
                )
    for label, flag in zip(labels, flags, strict=True):
        checker.check(
            f'section 2 at depths 7 and above, {tested} followers: {label}', flag
        )
    checker.check(
        'the least admissible length is max(n, floor(a + 1 + m h) + 1), and one '
        'letter fewer fails 2^L > 2^(a+1) D^m unless L = n',
        shorter,
    )


def check_capacity(checker: Checker) -> None:
    """Check 2: the capacity of a box, on every small box."""
    for a, lags, top, pinned in (
        (2, range(4), 4, (75, 4)),
        (3, range(3), 4, (340, 20)),
    ):
        admissible = 0
        best = 0
        bounded = True
        columns = True
        for size in range(1, len(lags) + 1):
            for chosen in combinations(lags, size):
                for weights in product(range(top), repeat=size):
                    zero = min(weights)
                    one = min(v - j for v, j in zip(weights, chosen, strict=True))
                    for ranges in product(range(1, 1 << a), repeat=size):
                        low = sum(
                            z << (v - zero)
                            for z, v in zip(ranges, weights, strict=True)
                        )
                        high = sum(
                            z << (v - j - one)
                            for z, v, j in zip(ranges, weights, chosen, strict=True)
                        )
                        if low >= 1 << a or high >= 1 << a:
                            continue
                        admissible += 1
                        vectors = 1
                        for z, v, j in zip(ranges, weights, chosen, strict=True):
                            vectors *= z + 1
                            excess = max(v - zero, v - j - one)
                            columns &= abs(
                                j - (zero - one)
                            ) <= excess < a and z + 1 <= 1 << (a - excess)
                        best = max(best, vectors)
                        bounded &= vectors <= 1 << (a * a)
        checker.check(
            f'a = {a}, lags among {list(lags)}: the admissible boxes number {pinned[0]}, '
            f'and the largest has {pinned[1]} vectors, at most 2^(a^2)',
            bounded and (admissible, best) == pinned,
        )
        checker.check(
            f'a = {a}: in each of them every column has E_j >= |j - j*|, E_j < a and '
            f'Z_j + 1 <= 2^(a - E_j)',
            columns,
        )
    checker.check(
        'for a = 1, ..., 8 the allowances (a - |j|)_+ sum to a^2 over the integers',
        all(
            sum(max(a - abs(j), 0) for j in range(-a, a + 1)) == a * a
            for a in range(1, 9)
        ),
    )


def group_series(group: list[int], point: Fraction) -> Fraction:
    """Return H_g(s) for a group of letters."""
    total, ones = Fraction(0), 0
    for i, letter in enumerate(group):
        total += (1 << ones) * point**i
        ones += letter
    return total


def check_grouped(checker: Checker, quick: bool) -> None:
    """Check 3: the example of section 4."""
    for d, length in GROUPED[:1] if quick else GROUPED:
        depth = Depth(d)
        a = depth.a
        point = Fraction(depth.small, depth.big)
        m = a // 3
        top = (m + 2) * length + a
        low = [0] * (length - 2) + [0, 1]
        up = [0] * (length - 2) + [1, 0]
        full = [1] * length
        groups = [low] * (m - 1) + [up] + [full] * m
        coefficients = {0: 1, 1: -(1 << length), m: 1 << top, m + 1: -(1 << (top + 1))}
        values = [group_series(group, point) for group in groups]
        weights = [0]
        for group in groups:
            weights.append(weights[-1] + sum(group))
        found = {
            i: sum(
                q * Fraction(1 << weights[i - j], 1 << weights[i]) * values[i - j]
                for j, q in coefficients.items()
            )
            for i in range(m + 1, 2 * m)
        }
        last = found[2 * m - 1]
        expected = Fraction(1 << (top - 1 - (m - 1) * length)) * point ** (length - 1)
        valuation = (last.numerator & -last.numerator).bit_length() - 1
        word = [letter for group in groups for letter in group]
        least, _ = depth.least(word)
        checker.check(
            f'd = {d}, l = {length}, a = {a}: 2^(l j) divides Q_j and the sum of the '
            f'|Q_j| is below 2^(S+2) < 2^(a l / 2)',
            a >= 60
            and length >= 8
            and all(q % (1 << (length * j)) == 0 for j, q in coefficients.items())
            and sum(abs(q) for q in coefficients.values()) < 1 << (top + 2)
            and 2 * (top + 2) < a * length,
        )
        checker.check(
            f'd = {d}, l = {length}: the {m - 2} records at i = m + 1, ..., 2m - 2 vanish',
            all(found[i] == 0 for i in range(m + 1, 2 * m - 1)),
        )
        checker.check(
            f'd = {d}, l = {length}: the next record is 2^(S - 1 - (m-1) l) s^(l-1), of '
            f'valuation a l + 3 l - 1 = {a * length + 3 * length - 1} >= (a + 1) l',
            last == expected
            and last != 0
            and valuation == a * length + 3 * length - 1 >= (a + 1) * length,
        )
        checker.check(
            f'd = {d}, l = {length}: the word of {len(word)} blocks has a positive '
            f'integer follower',
            least > 0 and depth.heads(word, least) is not None,
        )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_price(checker, args.quick)
    check_capacity(checker)
    check_grouped(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
