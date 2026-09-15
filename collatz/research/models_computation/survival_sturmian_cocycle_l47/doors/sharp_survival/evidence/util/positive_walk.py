"""Exact finite interfaces for the positive-walk and renewal arguments.

Heights are represented by 3**weight / 2**length, never rounded logs.
The three-block probability bound is tested at rational letter probabilities;
its finite independence statement does not require the mean-zero tilt.
The infinite estimates and their constants are carried by the written proof.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from tools import Checker


def height_ratios(word: tuple[int, ...], sign: int = 1) -> list[Fraction]:
    """Multiplicative encoding of the heights of S or -S."""
    heights = [Fraction(1)]
    for bit in word:
        ratio = Fraction(3**bit, 2)
        heights.append(heights[-1] * (ratio if sign == 1 else 1 / ratio))
    return heights


def probability(row: dict[int, int], n: int, p: Fraction) -> Fraction:
    """Evaluate a row of literal word counts at a rational letter bias."""
    return sum(
        (count * p**a * (1 - p) ** (n - a) for a, count in row.items()),
        Fraction(0),
    )


def convolve(left: dict[int, int], right: dict[int, int]) -> Counter[int]:
    """Combine word-count rows while keeping their total binary weight."""
    result: Counter[int] = Counter()
    for a, count_a in left.items():
        for b, count_b in right.items():
            result[a + b] += count_a * count_b
    return result


def check_positive_walk(
    checker: Checker, layers: list[dict[int, int]], quick: bool
) -> None:
    """Check records, shifted minima, outer blocks, and crossing atoms."""
    limit = 8 if quick else 11
    barriers = (*map(Fraction, (1, 2, 3, 4)), Fraction(3, 2), Fraction(9, 4))
    positive_rows = {}
    descending_rows = {}
    shifted_rows = {}
    duality_ok = True
    words = {n: list(product((0, 1), repeat=n)) for n in range(limit + 1)}
    for sign in (1, -1):
        for n in range(limit + 1):
            pos: Counter[int] = Counter()
            record: Counter[int] = Counter()
            desc = {barrier: Counter() for barrier in barriers}
            shifted = {barrier: Counter() for barrier in barriers}
            for word in words[n]:
                heights = height_ratios(word, sign)
                a = sum(word)
                if all(h > 1 for h in heights[1:]):
                    pos[a] += 1
                if n == 0 or heights[-1] > max(heights[:-1]):
                    record[a] += 1
                for barrier in barriers:
                    if min(heights) >= 1 / barrier:
                        shifted[barrier][a] += 1
                    if (n == 0 or heights[-1] < min(heights[:-1])) and (
                        heights[-1] >= 1 / barrier
                    ):
                        desc[barrier][a] += 1
            positive_rows[sign, n] = pos
            duality_ok &= pos == record
            if sign == 1:
                duality_ok &= pos == layers[n]
            for barrier in barriers:
                descending_rows[sign, barrier, n] = desc[barrier]
                shifted_rows[sign, barrier, n] = shifted[barrier]
    checker.check(
        f'record/positive-path duality for both signs through {limit}', duality_ok
    )

    minimum_ok = True
    for sign in (1, -1):
        for barrier in barriers:
            for n in range(limit + 1):
                assembled: Counter[int] = Counter()
                for t in range(n + 1):
                    assembled.update(
                        convolve(
                            descending_rows[sign, barrier, t],
                            positive_rows[sign, n - t],
                        )
                    )
                minimum_ok &= assembled == shifted_rows[sign, barrier, n]
    checker.check(
        'shifted weak-boundary minimum factorization, six heights and both signs',
        minimum_ok,
    )
    checker.check(
        'weak shifted boundary includes the zero letter at starting height beta',
        shifted_rows[1, Fraction(2), 1] == {0: 1, 1: 1}
        and height_ratios((0,))[-1] == Fraction(1, 2),
    )

    probabilities = (Fraction(1, 3), Fraction(1, 2), Fraction(2, 3))
    outer_ok = True
    reverse_condition_ok = True
    for n in range(3, limit + 1):
        ell = n // 3
        middle = n - 2 * ell
        for a, count in layers[n].items():
            endpoint = Fraction(3**a, 2**n)
            last_row: Counter[int] = Counter()
            for word in words[ell]:
                if max(height_ratios(tuple(reversed(word)))[1:]) < endpoint:
                    last_row[sum(word)] += 1
            for word in words[n]:
                if sum(word) != a or min(height_ratios(word)[1:]) <= 1:
                    continue
                reverse_condition_ok &= all(
                    h < endpoint
                    for h in height_ratios(tuple(reversed(word[-ell:])))[1:]
                )
            for p in probabilities:
                actual = count * p**a * (1 - p) ** (n - a)
                atom = max(
                    comb(middle, b) * p**b * (1 - p) ** (middle - b)
                    for b in range(middle + 1)
                )
                bound = atom * probability(layers[ell], ell, p)
                bound *= probability(last_row, ell, p)
                outer_ok &= actual <= bound
    checker.check(
        'the reversed final block stays strictly below its endpoint',
        reverse_condition_ok,
    )
    checker.check(
        'three-block endpoint bound at three exact letter probabilities', outer_ok
    )

    atom_ok = True
    strict_matters = False
    for n in range(1, limit + 1):
        for a, count in layers[n].items():
            endpoint = Fraction(3**a, 2**n)
            for p in probabilities:
                inclusive = Fraction(1)
                strict = Fraction(1)
                for s in range(1, limit + 1):
                    for b, other_count in layers[s].items():
                        height = Fraction(3**b, 2**s)
                        mass = other_count * p**b * (1 - p) ** (s - b)
                        if height <= endpoint:
                            inclusive += mass
                        if height < endpoint:
                            strict += mass
                expected = count * p**a * (1 - p) ** (n - a)
                atom_ok &= inclusive - strict == expected
                strict_matters |= inclusive != strict
    checker.check(
        'strict/non-strict renewal height difference is the unique endpoint atom',
        atom_ok,
    )
    checker.check(
        'replacing the strict potential by the inclusive one is detected',
        strict_matters,
    )

    horizon = 50 if quick else 160
    crossing_ok = True
    for d in range(1, horizon):
        boundary_length = (3**d).bit_length() - 1
        if boundary_length > horizon:
            break
        weight_total = (
            1
            if d == 1
            else sum(
                layers[s].get(d - 1, 0)
                for s in range(d - 1, (3 ** (d - 1)).bit_length())
            )
        )
        crossing_ok &= layers[boundary_length].get(d, 0) == weight_total
        crossing_ok &= 1 < Fraction(3**d, 2**boundary_length) < 2
    checker.check(
        f'weight/boundary dictionary with the formal empty word through {horizon}',
        crossing_ok,
    )
    loss_ok = True
    for p in probabilities:
        mass = Fraction(1)
        for n in range(1, horizon + 1):
            row = {a: count for a, count in layers[n].items() if 3**a < 2 ** (n + 1)}
            mass += probability(row, n, p)
        loss_ok &= (1 - p) * mass == 1 - probability(
            layers[horizon + 1], horizon + 1, p
        )
    checker.check(
        'finite boundary renewal mass identity retains its exact terminal remainder',
        loss_ok,
    )
