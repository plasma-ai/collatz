#!/usr/bin/env python3
"""Exact checks for L13507 (the lattice of contact rows of a plateau window).

Notation: T sends an odd x to (3x + 1)/2 and an even x to x/2. For a depth
d >= 7, a = floor(d log2 3) - 2, D = 3^d, A = 2^a and C = D - 2^d. A word
b_0 ... b_(N-1) of letters 0 and 1 has partial sums B_i and coefficients
c_i = 2^(B_i). A follower is an integer whose parity word begins with the
blocks 1^d 0^(a-d+b_i); its heads satisfy A 2^(b_i) y_(i+1) = D y_i + C.
For m < N the rows are the integer vectors Q of length m + 1 with
sum_g Q_g c_(j-g) = 0 for m < j < N, the forced value is
G_y(Q) = sum_g Q_g c_(m+1-g) y_(m+1-g), and the last minimum is the least
sup norm that holds a full-rank set of rows.

What is checked (section numbers are those of the proof page):

 1. Section 2, followers. The residue of the followers of a word is
    computed from the series and checked by iterating T; the heads obey the
    block law and the growth bound.
 2. Section 3, forcing. For words of several lengths at depths 7 and 8, a
    basis of the rows is computed exactly. For followers of both signs,
    A^(N-m-1) divides G_y(Q) on every basis row, the size bound holds for
    the positive ones, and the identity between G_y and the evaluation at
    q = A/D holds.
 3. Section 4, non-vanishing and the bound through the last minimum. On
    every word of full column rank among those of check 2, G_y is non-zero
    on some basis row, and (m + 1)(y + 2) L D^(m+1) >= A^N for the least
    positive follower y, with L the largest sup norm of a reduced basis.
    For the constant word, whose rank is deficient, G vanishes on every
    row at the fixed point. For one row: the identity (4.2) and the bound
    on its last term hold on every basis row, and on each basis row that
    passes the test (4.1) G_y is non-zero at the non-negative followers
    and the bound of Proposition 4.4 holds. The two examples of Remark
    4.5 are run on the words 0^8 and 0^7 1 at depth 7.
 4. Section 5, rational series. For periodic and eventually periodic
    words the rational x = -(C/D) H(q) lies in (-2, 0), has denominator
    dividing the stated integer, follows the window, and the least
    positive follower obeys the bound. For the sixteen words v 0^4 at
    depth 7 the unit dilate of Remark 5.3 is small.
 5. Section 6, the periodic family. For (u, v) = (3, 5), (7, 9) and
    (11, 13) the matrix has full column rank, the identity
    Q U - P B = 2^u [z^m]P z^N holds on every basis row, the divisor
    divides [z^m]P, some row has it non-zero, and the reduced basis has a
    row of sup norm between the floor and the pinned value. The six
    weights of Remark 6.4 have the stated total, and each row with
    [z^m]P non-zero has sup norm at least the sharper floor. With equal
    runs the last minimum is exactly 2^u.
 6. Section 7, the two-stream word. At depths 17, 18 and 20 the
    coefficients obey the recurrence of order R, no factor of length R
    occurs twice, h R < 3 N, and the rational follower has denominator
    dividing the stated product. At depth 17 the least positive follower
    is computed and obeys the bound of section 5, and the denominator of
    the series is a row that passes the test (4.1).
 7. Controls. At depth 12 the word 0101 has a positive rational follower
    below 2 for which the inequality of section 4 fails; its least
    positive integer follower satisfies it.
 8. A survey at m = 3N/4 and N = 64, 96: the largest sup norm of a reduced
    basis for four random words, for a long run of ones, and for a
    periodic word of section 6 before and after one changed letter.

With --quick, check 2 uses fewer words, check 5 stops at (7, 9), check 6
runs depth 17 only, and check 8 runs N = 64 only.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13507_plateau_contact_row_lattice/evidence/main.py

Dependencies: the repository environment (python-flint). The program reads
no input and writes no file. Exit status 0 means every check passed.

The checks confirm identities and run the constructions of the proof on
exact data; they accompany the proof and do not replace it.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import pairwise
from math import gcd

from flint import fmpz_mat

from tools import Checker, evidence_parser

DEPTHS = (7, 8)
WINDOWS = ((8, 6), (12, 9), (16, 12), (16, 10), (20, 15))
PERIODIC = ((3, 5), (7, 9), (11, 13))
QUICK_PERIODIC = ((3, 5), (7, 9))
# (u, v) -> largest sup norm of the reduced basis, in bits, rounded down
PERIODIC_BITS = {(3, 5): 3, (7, 9): 33, (11, 13): 97}
STREAM_DEPTHS = (17, 18, 20)
# depth -> (P, Q, R, longest repeated factor)
STREAMS = {17: (23, 24, 188, 172), 18: (32, 33, 260, 248), 20: (64, 65, 516, 504)}
CONTROL_DEPTH = 12
CONTROL_RATIONAL = Fraction(1740417501536923357183, 1180591620717411303425)
CONTROL_INTEGER = 559825880819512053759
SURVEY = (64, 96)


class Sequence:
    """A fixed pseudo-random sequence of integers."""

    def __init__(self, seed: int) -> None:
        """Start the sequence at the given state."""
        self.state = seed

    def bit(self) -> int:
        """Return the next bit."""
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) % 2**64
        return (self.state >> 40) & 1

    def word(self, length: int) -> list[int]:
        """Return a word of the given length."""
        return [self.bit() for _ in range(length)]


class Depth:
    """The constants of one depth."""

    def __init__(self, d: int) -> None:
        """Compute a, D, A and C for the depth d."""
        self.d = d
        self.big = 3**d
        self.a = self.big.bit_length() - 3
        self.small = 2**self.a
        self.c = self.big - 2**d


def partial_sums(word: list[int]) -> list[int]:
    """Return B_0, ..., B_N."""
    sums = [0]
    for letter in word:
        sums.append(sums[-1] + letter)
    return sums


def shortcut(x: Fraction | int) -> Fraction | int:
    """Return T(x) for an integer or a rational with odd denominator."""
    numerator = Fraction(x).numerator
    return (3 * x + 1) / 2 if numerator % 2 else x / 2


def follows(depth: Depth, word: list[int], start: Fraction | int) -> bool:
    """Return True when the parity word of the start begins with the blocks."""
    x = Fraction(start)
    for letter in word:
        for parity in [1] * depth.d + [0] * (depth.a - depth.d + letter):
            if x.numerator % 2 != parity or x.denominator % 2 == 0:
                return False
            x = shortcut(x)
    return True


def heads(depth: Depth, word: list[int], start: Fraction | int) -> list[Fraction]:
    """Return the heads y_0, ..., y_N by the block law."""
    values = [Fraction(start)]
    for letter in word:
        values.append((depth.big * values[-1] + depth.c) / (depth.small * 2**letter))
    return values


def residue(depth: Depth, word: list[int]) -> tuple[int, int]:
    """Return the residue of the followers and its modulus 2^(aN + B_N)."""
    sums = partial_sums(word)
    length = len(word)
    modulus = 2 ** (depth.a * length + sums[length])
    inverse = pow(depth.big, -1, modulus)
    total, power = 0, inverse
    for k in range(length):
        total += 2 ** sums[k] * power
        power = power * depth.small * inverse % modulus
    return -depth.c * total % modulus, modulus


def row_basis(word: list[int], m: int) -> tuple[fmpz_mat, int, int]:
    """Return a reduced basis of the rows, the Hankel rank and its column count."""
    sums = partial_sums(word)
    length = len(word)
    conditions = list(range(m + 1, length))
    rows = [
        [2 ** (sums[j - g] - sums[j - m]) for j in conditions] for g in range(m + 1)
    ]
    hankel = fmpz_mat(
        [
            [2 ** sums[i + column] for column in range(length - m)]
            for i in range(1, m + 1)
        ]
    )
    if not conditions:
        basis = fmpz_mat([[int(i == j) for j in range(m + 1)] for i in range(m + 1)])
        return basis, hankel.rank(), length - m
    matrix = fmpz_mat(rows)
    hermite, transform = matrix.hnf(transform=True)
    kernel = [
        [int(transform[i, c]) for c in range(m + 1)]
        for i in range(m + 1)
        if all(hermite[i, c] == 0 for c in range(len(conditions)))
    ]
    return fmpz_mat(kernel).lll(), hankel.rank(), length - m


def vectors(basis: fmpz_mat) -> list[list[int]]:
    """Return the rows of a matrix as lists of integers."""
    return [
        [int(basis[i, c]) for c in range(basis.ncols())] for i in range(basis.nrows())
    ]


def forced(row: list[int], sums: list[int], values: list[Fraction], m: int) -> Fraction:
    """Return G_y(Q)."""
    return sum(
        (q * 2 ** sums[m + 1 - g] * values[m + 1 - g] for g, q in enumerate(row)),
        Fraction(0),
    )


def is_row(row: list[int], sums: list[int], m: int, length: int) -> bool:
    """Return True when the vector satisfies every contact condition."""
    return all(
        sum(q * 2 ** sums[j - g] for g, q in enumerate(row)) == 0
        for j in range(m + 1, length)
    )


def check_followers(checker: Checker) -> None:
    """Check 1: followers and the block law."""
    source = Sequence(3)
    good = True
    for d in DEPTHS:
        depth = Depth(d)
        for length in (1, 2, 5, 9):
            word = source.word(length)
            least, modulus = residue(depth, word)
            for start in (least, least + modulus, least - modulus, least + 7 * modulus):
                good = good and follows(depth, word, start)
                values = heads(depth, word, start)
                good = good and all(v.denominator == 1 for v in values)
                if start > 0:
                    good = good and all(
                        (after + 2) * depth.small <= depth.big * (before + 2)
                        for before, after in pairwise(values)
                    )
            good = good and not follows(depth, word, least + modulus // 2)
    constants = all(
        4 * depth.small < depth.big < 8 * depth.small and 0 < depth.c < depth.big
        for depth in map(Depth, (7, 8, CONTROL_DEPTH, *STREAM_DEPTHS))
    )
    checker.check('4A < D < 8A and 0 < C < D at every depth used', constants)
    checker.check(
        'the residue from the series follows the word, the heads are integers obeying the block law, and y + 2 grows by at most D/A a block',
        good,
    )


def check_forcing(checker: Checker, quick: bool) -> list[tuple]:
    """Check 2: forcing, on a basis of the rows."""
    source = Sequence(17)
    cases = []
    divides, bounded, evaluated, rows_ok = True, True, True, True
    for d in DEPTHS:
        depth = Depth(d)
        for length, m in WINDOWS[: 3 if quick else len(WINDOWS)]:
            for _ in range(2 if quick else 4):
                word = source.word(length)
                sums = partial_sums(word)
                basis, rank, columns = row_basis(word, m)
                least, modulus = residue(depth, word)
                rows = vectors(basis)
                rows_ok = rows_ok and all(is_row(row, sums, m, length) for row in rows)
                cases.append((depth, word, m, rows, rank, columns, least, modulus))
                for start in (
                    least,
                    least + 3 * modulus,
                    least - modulus,
                    least - 4 * modulus,
                ):
                    values = heads(depth, word, start)
                    for row in rows:
                        value = forced(row, sums, values, m)
                        divides = divides and value.denominator == 1
                        divides = (
                            divides
                            and value.numerator % depth.small ** (length - m - 1) == 0
                        )
                        if start > 0:
                            bound = (
                                (m + 1)
                                * max(abs(q) for q in row)
                                * (start + 2)
                                * Fraction(depth.big, depth.small) ** (m + 1)
                            )
                            bounded = bounded and abs(value) <= bound
                        # F_y(Q) = y Q(q) + (C/D) P_Q(q) = q^(m+1) G_y(Q)
                        ratio = Fraction(depth.small, depth.big)
                        series = [
                            sum(row[g] * 2 ** sums[i - g] for g in range(min(i, m) + 1))
                            for i in range(m + 1)
                        ]
                        left = start * sum(
                            q * ratio**g for g, q in enumerate(row)
                        ) + Fraction(depth.c, depth.big) * sum(
                            p * ratio**i for i, p in enumerate(series)
                        )
                        evaluated = evaluated and left == ratio ** (m + 1) * value
    checker.check(
        'every basis vector computed satisfies the contact conditions', rows_ok
    )
    checker.check(
        'A^(N-m-1) divides G_y(Q) for followers of both signs, on every basis row',
        divides,
    )
    checker.check(
        '|G_y(Q)| <= (m + 1) |Q| (y + 2) (D/A)^(m+1) for the positive followers',
        bounded,
    )
    checker.check('y Q(q) + (C/D) P_Q(q) = q^(m+1) G_y(Q) at q = A/D', evaluated)
    return cases


def check_minimum(checker: Checker, cases: list[tuple]) -> None:
    """Check 3: non-vanishing and the bound through the last minimum."""
    full = 0
    nonzero, bound, ranks = True, True, True
    for depth, word, m, rows, rank, columns, least, modulus in cases:
        length = len(word)
        if rank < columns:
            continue
        full += 1
        sums = partial_sums(word)
        ranks = ranks and len(rows) == 2 * m + 2 - length
        for start in (least, least + modulus, least - modulus):
            values = heads(depth, word, start)
            nonzero = nonzero and any(forced(row, sums, values, m) != 0 for row in rows)
        largest = max(max(abs(q) for q in row) for row in rows)
        bound = (
            bound
            and (m + 1) * (least + 2) * largest * depth.big ** (m + 1)
            >= depth.small**length
        )
    checker.check(
        f'on the {full} words of full column rank the rows have rank 2m + 2 - N and G_y is non-zero on some basis row',
        full > 0 and nonzero and ranks,
    )
    checker.check(
        '(m + 1)(y + 2) L D^(m+1) >= A^N for the least positive follower, L the largest sup norm of the reduced basis',
        bound,
    )
    depth = Depth(7)
    word, m = [0] * 10, 6
    sums = partial_sums(word)
    basis, rank, columns = row_basis(word, m)
    fixed = Fraction(-depth.c, depth.big - depth.small)
    values = heads(depth, word, fixed)
    checker.check(
        'for the constant word the rank is 1, below the column count, and G vanishes on every row at the fixed point -C/(D - A)',
        rank == 1
        and columns == 4
        and all(v == fixed for v in values)
        and -2 < fixed < -1
        and all(forced(row, sums, values, m) == 0 for row in vectors(basis)),
    )


def real_test(
    depth: Depth, row: list[int], sums: list[int], length: int
) -> tuple[Fraction, Fraction, Fraction, bool]:
    """Return Q(q), H(q), E(q) and whether the row passes the test (4.1)."""
    ratio = Fraction(depth.small, depth.big)
    value = sum((q * ratio**g for g, q in enumerate(row)), Fraction(0))
    series = sum((2 ** sums[i] * ratio**i for i in range(length)), Fraction(0))
    tail = sum(
        (
            row[g] * ratio**g * 2 ** sums[i] * ratio**i
            for g in range(1, len(row))
            for i in range(length - g, length)
        ),
        Fraction(0),
    )
    norm = max(abs(q) for q in row)
    passes = norm > 0 and abs(value) >= 2 * norm * (2 * ratio) ** length
    return value, series, tail, passes


def check_one_row(checker: Checker, cases: list[tuple]) -> None:
    """Check 3, second part: one row that passes the test (4.1)."""
    passing = 0
    identity, small, nonzero, bound = True, True, True, True
    for depth, word, m, rows, _, _, least, modulus in cases:
        length = len(word)
        sums = partial_sums(word)
        ratio = Fraction(depth.small, depth.big)
        share = Fraction(depth.c, depth.big)
        for row in rows:
            value, series, tail, passes = real_test(depth, row, sums, length)
            norm = max(abs(q) for q in row)
            small = small and abs(tail) < 2 * norm * (2 * ratio) ** length
            for start in (least, least + 5 * modulus, least - 2 * modulus):
                values = heads(depth, word, start)
                left = ratio ** (m + 1) * forced(row, sums, values, m)
                identity = (
                    identity and left == value * (start + share * series) - share * tail
                )
                if passes and start >= 0:
                    nonzero = nonzero and left != 0
            if passes:
                passing += 1
                bound = (
                    bound
                    and (m + 1) * (least + 2) * norm * depth.big ** (m + 1)
                    >= depth.small**length
                )
    checker.check(
        'q^(m+1) G_y(Q) = Q(q)(y + (C/D) H(q)) - (C/D) E(q) and |E(q)| < 2 |Q| (2q)^N on every basis row',
        identity and small,
    )
    checker.check(
        f'on the {passing} basis rows that pass the test, G_y is non-zero at the non-negative followers and (m + 1)(y + 2) |Q| D^(m+1) >= A^N',
        passing > 0 and nonzero and bound,
    )
    depth = Depth(7)
    fixed = Fraction(-depth.c, depth.big - depth.small)
    zeros, m = [0] * 8, 6
    sums = partial_sums(zeros)
    shifted = [0] * (m - 1) + [1, -1]
    least, _ = residue(depth, zeros)
    values = heads(depth, zeros, fixed)
    checker.check(
        'on the word 0^8 the row z^5 (1 - z) fails the test and is forced only at the fixed point, while 1 - z at m = 1 passes and gives the bound',
        is_row(shifted, sums, m, 8)
        and not real_test(depth, shifted, sums, 8)[3]
        and forced(shifted, sums, values, m) == 0
        and forced(shifted, sums, heads(depth, zeros, least), m) != 0
        and is_row([1, -1], sums, 1, 8)
        and real_test(depth, [1, -1], sums, 8)[3]
        and 2 * (least + 2) * depth.big**2 >= depth.small**8,
    )
    last = [0] * 7 + [1]
    sums = partial_sums(last)
    values = heads(depth, last, fixed)
    checker.check(
        'on the word 0^7 1 the row 1 - z passes, and its zero follows 0^7 but not the word',
        is_row([1, -1], sums, 1, 8)
        and real_test(depth, [1, -1], sums, 8)[3]
        and forced([1, -1], sums, values, 1) == 0
        and follows(depth, last[:7], fixed)
        and not follows(depth, last, fixed),
    )


def rational_follower(
    depth: Depth, prefix: list[int], period: list[int]
) -> tuple[Fraction, int]:
    """Return x = -(C/D) H(q) for the word prefix period^infinity, and the stated integer."""
    ratio = Fraction(depth.small, depth.big)
    sums = partial_sums(prefix + period)
    head = sum((2 ** sums[i] * ratio**i for i in range(len(prefix))), Fraction(0))
    cycle = sum(
        (
            2 ** sums[len(prefix) + i] * ratio ** (len(prefix) + i)
            for i in range(len(period))
        ),
        Fraction(0),
    )
    ones = sum(period)
    series = head + cycle / (1 - 2**ones * ratio ** len(period))
    stated = depth.big ** len(prefix) * (
        depth.big ** len(period) - 2**ones * depth.small ** len(period)
    )
    return -Fraction(depth.c, depth.big) * series, stated


def check_rational(checker: Checker) -> None:
    """Check 4: rational series, for eventually periodic words."""
    source = Sequence(29)
    interval, divisor, follow, bound = True, True, True, True
    for d in DEPTHS:
        depth = Depth(d)
        for prefix_length, period_length in ((0, 1), (0, 3), (2, 2), (3, 5), (5, 4)):
            prefix, period = source.word(prefix_length), source.word(period_length)
            x, stated = rational_follower(depth, prefix, period)
            window = (prefix + period * 8)[: prefix_length + 3 * period_length + 2]
            least, modulus = residue(depth, window)
            interval = interval and -2 < x < 0
            divisor = divisor and stated > 0 and stated % x.denominator == 0
            follow = follow and follows(depth, window, x)
            follow = follow and (x.denominator * least - x.numerator) % modulus == 0
            bound = bound and (least + 2) * stated >= modulus
    depth = Depth(7)
    theta = depth.big**4 * (depth.big - depth.small)
    dilated = set()
    small = True
    for index in range(16):
        word = [(index >> i) & 1 for i in range(4)] + [0] * 4
        least, modulus = residue(depth, word)
        value = -theta * least % modulus
        small = small and 0 < value < 2 * theta < modulus
        dilated.add(least)
    checker.check(
        'for the 16 words v 0^4 at depth 7, the least follower times -D^4 (D - A) lies below 2 D^4 (D - A) modulo 2^S',
        small and len(dilated) == 16,
    )
    checker.check('x = -(C/D) H(q) lies in (-2, 0)', interval)
    checker.check('its denominator divides D^j (D^p - 2^beta A^p)', divisor)
    checker.check(
        'x follows the window and is congruent to the least positive follower', follow
    )
    checker.check(
        '(z + 2) D^j (D^p - 2^beta A^p) >= 2^(aN + B_N) for the least positive follower z',
        bound,
    )


def multiply(left: list[int], right: list[int]) -> list[int]:
    """Multiply two polynomials given by their coefficient lists."""
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return out


def check_periodic(checker: Checker, quick: bool) -> None:
    """Check 5: the periodic family with coprime runs."""
    rank_ok, identity, divides, floor_ok, pinned = True, True, True, True, True
    sharp = True
    for u, v in QUICK_PERIODIC if quick else PERIODIC:
        p = u + v
        length, m = 4 * p, 3 * p
        word = ([1] * u + [0] * v) * 4
        sums = partial_sums(word)
        basis, rank, columns = row_basis(word, m)
        rows = vectors(basis)
        rank_ok = rank_ok and rank == columns == p and len(rows) == m - p + 2
        numerator = [2 ** sums[i] for i in range(p)]
        denominator = [1] + [0] * (p - 1) + [-(2**u)]
        divisor = (2 ** (u * v) - 1) // ((2**u - 1) * (2**v - 1))
        floor = Fraction(divisor, (m + 1) * 2 ** (3 * u))
        weights = [
            2 ** sums[m + 2 - g] - 3 * 2 ** sums[m + 1 - g] + 2 * 2 ** sums[m - g]
            for g in range(m + 1)
        ]
        total = 2**u + 2 ** (2 * u) + 2 ** (3 * u)
        sharp = sharp and sum(1 for weight in weights if weight) == 6
        sharp = sharp and sum(abs(weight) for weight in weights) == 2 * total
        tops = []
        for row in rows:
            head = [
                sum(row[g] * 2 ** sums[i - g] for g in range(min(i, m) + 1))
                for i in range(m + 1)
            ]
            difference = [
                x - y
                for x, y in zip(
                    multiply(row, numerator) + [0] * (length + 1),
                    multiply(head, denominator) + [0] * (length + 1),
                    strict=False,
                )
            ][: length + 1]
            identity = identity and difference == [0] * length + [2**u * head[m]]
            divides = divides and head[m] % divisor == 0
            sharp = sharp and 2 * head[m] == sum(
                q * weight for q, weight in zip(row, weights, strict=True)
            )
            tops.append((head[m], max(abs(q) for q in row)))
        floor_ok = floor_ok and any(top for top, _ in tops)
        floor_ok = floor_ok and all(norm >= floor for top, norm in tops if top)
        sharp = sharp and all(norm * total >= divisor for top, norm in tops if top)
        largest = max(norm for _, norm in tops)
        pinned = pinned and largest.bit_length() - 1 == PERIODIC_BITS[(u, v)]
        pinned = pinned and gcd(u, v) == 1
    checker.check(
        'the matrix has full column rank p and the rows have rank m - p + 2', rank_ok
    )
    checker.check('Q U - P B = 2^u [z^m]P z^N on every basis row', identity)
    checker.check(
        'the divisor (2^(uv) - 1) / ((2^u - 1)(2^v - 1)) divides [z^m]P on every basis row',
        divides,
    )
    checker.check(
        'some basis row has [z^m]P non-zero, and each such row has sup norm at least the floor',
        floor_ok,
    )
    checker.check(
        'Remark 6.4: six weights of total 2 (t + t^2 + t^3), and each such row has sup norm at least L / (t + t^2 + t^3)',
        sharp,
    )
    checker.check(
        'the largest sup norm of the reduced basis has the pinned bit length', pinned
    )
    equal = True
    for u in (4, 8, 12):
        word = ([1] * u + [0] * u) * 4
        basis, rank, columns = row_basis(word, 6 * u)
        largest = max(max(abs(q) for q in row) for row in vectors(basis))
        equal = equal and rank == columns and largest == 2**u
    checker.check(
        'with equal runs the reduced basis has largest sup norm exactly 2^u', equal
    )


def stream_word(first: int, second: int, length: int) -> list[int]:
    """Return the first letters of the two-stream word with periods P and Q."""
    word = []
    t = 0
    while len(word) < length:
        u, v = int(t % first == 0), int(t % second == 0)
        word.extend((u, 1 - u, v, 1 - v))
        t += 1
    return word[:length]


def longest_repeat(word: list[int]) -> int:
    """Return the length of the longest factor that occurs at two places."""
    text = ''.join(map(str, word))
    low, high = 0, len(text)
    while low < high:
        middle = (low + high + 1) // 2
        seen = set()
        repeated = False
        for i in range(len(text) - middle + 1):
            factor = text[i : i + middle]
            if factor in seen:
                repeated = True
                break
            seen.add(factor)
        if repeated:
            low = middle
        else:
            high = middle - 1
    return low


def check_streams(checker: Checker, quick: bool) -> None:
    """Check 6: the two-stream word."""
    shape, recurrence, repeats, budget, denominators = True, True, True, True, True
    for d in STREAM_DEPTHS[: 1 if quick else len(STREAM_DEPTHS)]:
        depth = Depth(d)
        length = 2 ** (d - 6)
        first, second, order, repeat = STREAMS[d]
        shape = shape and first * first >= length / 4 > (first - 1) ** 2
        shape = shape and second == first + 1 and order == 4 * (first + second)
        shape = shape and 4 * first * second > length
        word = stream_word(first, second, length)
        sums = partial_sums(word)
        recurrence = recurrence and all(
            2 ** sums[i + order]
            - 4**first * 2 ** sums[i + 4 * second]
            - 4**second * 2 ** sums[i + 4 * first]
            + 4 ** (first + second) * 2 ** sums[i]
            == 0
            for i in range(length - order)
        )
        repeats = repeats and longest_repeat(word) == repeat < order
        budget = budget and depth.big**order < 2 ** (3 * length)
    checker.check('P = ceil(sqrt(N)/2), Q = P + 1, R = 4(P + Q) and 4PQ > N', shape)
    checker.check(
        'the coefficients are annihilated by (E^(4P) - 4^P)(E^(4Q) - 4^Q) on the whole word',
        recurrence,
    )
    checker.check('the longest repeated factor has the pinned length, below R', repeats)
    checker.check('D^R < 2^(3N), that is h R < 3N', budget)
    depth = Depth(17)
    first, second, order, _ = STREAMS[17]
    length = 2**11
    word = stream_word(first, second, length)
    ratio = Fraction(depth.small, depth.big)
    g = 4 * ratio**4
    series = (
        (1 + ratio + 2 * ratio**2 + 2 * ratio**3) / (1 - g)
        + ratio / (1 - g**first)
        + 2 * ratio**3 / (1 - g**second)
    )
    x = -Fraction(depth.c, depth.big) * series
    product = (depth.big ** (4 * first) - 4**first * depth.small ** (4 * first)) * (
        depth.big ** (4 * second) - 4**second * depth.small ** (4 * second)
    )
    least, modulus = residue(depth, word)
    denominators = (
        -2 < x < 0
        and product % x.denominator == 0
        and 0 < product < depth.big**order
        and (x.denominator * least - x.numerator) % modulus == 0
    )
    checker.check(
        'at depth 17 the rational -(C/D) H(q) lies in (-2, 0), its denominator divides the product, and it is congruent to the least positive follower',
        denominators,
    )
    checker.check(
        'at depth 17 the least positive follower z has (z + 2) D^R > 2^(aN), so log2(z + 2) > aN - hR > 3N',
        (least + 2) * depth.big**order > depth.small**length
        and depth.small**length > 2 ** (3 * length) * depth.big**order,
    )
    denominator = [0] * (order + 1)
    denominator[0] = 1
    denominator[4 * first] -= 4**first
    denominator[4 * second] -= 4**second
    denominator[order] += 4 ** (first + second)
    sums = partial_sums(word)
    checker.check(
        'at depth 17 the denominator of the series is a row at m = R that passes the test, and its bound holds',
        is_row(denominator, sums, order, length)
        and real_test(depth, denominator, sums, length)[3]
        and (order + 1) * (least + 2) * 4 ** (first + second) * depth.big ** (order + 1)
        >= depth.small**length,
    )


def largest_bits(word: list[int], m: int) -> tuple[int, bool]:
    """Return the bit length, less one, of the largest sup norm of a reduced basis, and full rank."""
    basis, rank, columns = row_basis(word, m)
    largest = max(max(abs(q) for q in row) for row in vectors(basis))
    return largest.bit_length() - 1, rank == columns


def check_survey(checker: Checker, quick: bool) -> None:
    """Check 8: the size of a reduced basis on four kinds of words."""
    source = Sequence(41)
    random_ok, run_ok, changed_ok = True, True, True
    for length in SURVEY[: 1 if quick else len(SURVEY)]:
        m = 3 * length // 4
        for _ in range(4):
            bits, full = largest_bits(source.word(length), m)
            random_ok = random_ok and full and length <= 20 * bits <= 5 * length
        ones = [0, 0] + [1] * (m - 1) + [0] * (length - m - 1)
        run_ok = run_ok and largest_bits(ones, m) == (m - 1, True)
        u, v = length // 8 - 1, length // 8 + 1
        periodic = ([1] * u + [0] * v) * 4
        changed = list(periodic)
        changed[length // 2] ^= 1
        before, _ = largest_bits(periodic, m)
        after, full = largest_bits(changed, m)
        changed_ok = changed_ok and full and 4 * after <= length < 2 * before + 2
    checker.check(
        'at m = 3N/4, four random words have a reduced basis of largest sup norm between N/20 and N/4 bits',
        random_ok,
    )
    checker.check(
        'the word 0^2 1^(m-1) 0^(N-m-1) has full rank and largest sup norm exactly 2^(m-1)',
        run_ok,
    )
    checker.check(
        'for runs N/8 - 1 and N/8 + 1 the periodic word has more than N/2 - 1 bits, and one changed letter at N/2 leaves at most N/4',
        changed_ok,
    )


def check_controls(checker: Checker) -> None:
    """Check 7: a positive rational follower."""
    depth = Depth(CONTROL_DEPTH)
    word, m = [0, 1, 0, 1], 2
    basis, rank, columns = row_basis(word, m)
    rows = vectors(basis)
    largest = max(max(abs(q) for q in row) for row in rows)
    least, _ = residue(depth, word)
    y = CONTROL_RATIONAL
    checker.check(
        'at depth 12 the word 0101 has full rank at m = 2, last minimum at most 2, and least positive follower 559825880819512053759',
        rank == columns == 2 and largest == 2 and least == CONTROL_INTEGER,
    )
    checker.check(
        'a positive rational below 2 follows it, and (m + 1)(y + 2) * 2 * D^(m+1) < A^N there: the bound needs an integer',
        0 < y < 2
        and follows(depth, word, y)
        and (m + 1) * (y + 2) * 2 * depth.big ** (m + 1) < depth.small ** len(word),
    )
    checker.check(
        'the least positive integer follower satisfies the bound',
        (m + 1) * (least + 2) * largest * depth.big ** (m + 1)
        >= depth.small ** len(word),
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_followers(checker)
    cases = check_forcing(checker, args.quick)
    check_minimum(checker, cases)
    check_one_row(checker, cases)
    check_rational(checker)
    check_periodic(checker, args.quick)
    check_streams(checker, args.quick)
    check_controls(checker)
    check_survey(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
