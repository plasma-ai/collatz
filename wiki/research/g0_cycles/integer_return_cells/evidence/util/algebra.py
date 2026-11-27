"""Exact norm and all-composition modular controls of stated finite scope."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations
from math import comb

from .cells import canonical
from .checks import require
from .exact import affine


def determinant(matrix):
    """Compute a small determinant by exact rational elimination."""
    rows = [[F(x) for x in row] for row in matrix]
    result = F(1)
    for j in range(len(rows)):
        pivot = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            rows[j], rows[pivot] = rows[pivot], rows[j]
            result = -result
        value = rows[j][j]
        result *= value
        for i in range(j + 1, len(rows)):
            factor = rows[i][j] / value
            for col in range(j + 1, len(rows)):
                rows[i][col] -= factor * rows[j][col]
            rows[i][j] = F(0)
    return result


def norm_controls():
    """Check all seven canonical composition classes at K=5,A=8."""
    expected = {
        (2, 2, 1, 2, 1): 1,
        (2, 2, 2, 1, 1): 3,
        (2, 3, 1, 1, 1): 139,
        (3, 1, 1, 2, 1): 35,
        (3, 1, 2, 1, 1): 37,
        (3, 2, 1, 1, 1): 53,
        (4, 1, 1, 1, 1): 2401,
    }
    seen = set()
    for cuts in combinations(range(1, 8), 4):
        points = (0, *cuts, 8)
        w, xs, clocks, _, _ = canonical([b - a for a, b in zip(points, points[1:])])
        gamma = [0] * 5
        delta = [F(0)] * 5
        for j, clock in enumerate(clocks):
            sigma = j * 8 % 5
            index = 0 if sigma == 0 else 5 - sigma
            factor = F(1) if sigma == 0 else F(1, 2)
            gamma[index] += 2**clock * factor
            delta[index] += xs[j] * 2**clock * factor
        product = [F(0)] * 5
        for j, value in enumerate(delta):
            q, r = divmod(j + 8, 5)
            product[r] += 2**q * value
            product[j] -= 3 * value
        require(product == gamma, 'number-field coefficient identity')
        matrix = [[F(0)] * 5 for _ in range(5)]
        for col in range(5):
            for j, value in enumerate(gamma):
                q, row = divmod(j + col, 5)
                matrix[row][col] += 2**q * value
        require(determinant(matrix) == expected[tuple(w)], 'exact norm table')
        seen.add(tuple(w))
    require(seen == set(expected), 'complete canonical five-step class coverage')


def closing_counts(k, total, modulus):
    """Count every positive exponent composition with its unreduced carry."""
    require((2**total - 3**k) % modulus == 0, 'modulus divides conductor')
    states = {0: [1] + [0] * (modulus - 1)}
    powers = [pow(2, b, modulus) for b in range(total + 1)]
    for j in range(k):
        following = {}
        for b, bins in states.items():
            transformed = [0] * modulus
            for residue, count in enumerate(bins):
                transformed[(3 * residue + powers[b]) % modulus] += count
            for exponent in range(1, total - b - (k - j - 1) + 1):
                target = following.setdefault(b + exponent, [0] * modulus)
                for residue, count in enumerate(transformed):
                    target[residue] += count
        states = following
    bins = states[total]
    require(sum(bins) == comb(total - 1, k - 1), 'all-composition coverage')
    if total <= 12:
        brute = [0] * modulus
        for cuts in combinations(range(1, total), k - 1):
            points = (0, *cuts, total)
            word = [b - a for a, b in zip(points, points[1:])]
            brute[affine(word)[2] % modulus] += 1
        require(bins == brute, 'modular dynamic count agrees with enumeration')
    return bins


def run():
    """Replay the displayed norm and residue-count witnesses."""
    norm_controls()
    for k, total, modulus, zeros in [
        (5, 8, 13, 0),
        (7, 12, 23, 14),
        (7, 12, 83, 0),
        (12, 19, 23, 1404),
        (17, 27, 71, 72420),
        (41, 65, 19, 13192058158923382),
        (41, 65, 29, 8643072652031427),
    ]:
        require(
            closing_counts(k, total, modulus)[0] == zeros, 'exact modular zero count'
        )
