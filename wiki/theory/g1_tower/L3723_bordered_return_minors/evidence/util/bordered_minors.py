"""Exact valuation gain at deep-run entry and its loss at the first defect.

All determinants use actual integer shortcut prefixes. The closed formula
keeps a and c and includes the first even transition after the odd run.
"""

from pathlib import Path
import json
import sys

COMMON = (
    Path(__file__).resolve().parents[3]
    / 'L3721_timed_affine_source_grams/evidence/util'
)
sys.path.insert(0, str(COMMON))

from source_tests import orbit, require, v2


def bareiss(matrix):
    """Exact integer determinant with row swaps and checked divisions."""
    A = [row[:] for row in matrix]
    n, sign, previous = len(A), 1, 1
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if A[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            A[k], A[pivot_row] = A[pivot_row], A[k]
            sign = -sign
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value, remainder = divmod(pivot * A[i][j] - A[i][k] * A[k][j], previous)
                require(remainder == 0, 'exact determinant division')
                A[i][j] = value
            A[i][k] = 0
        previous = pivot
    return sign * A[-1][-1]


def work(a, c, d, z):
    numerator = (1 << d) * z - c
    if numerator % (a - 2):
        return None
    n = 2 * (numerator // (a - 2))
    xs = orbit(n, 2 * d + 1, a, c)
    ys = [(a - 2) * x + c for x in xs]
    require(v2(ys[1]) == d, 'exact entry depth')
    low = bareiss([[ys[i + j] for j in range(2)] for i in range(2)])
    high = bareiss([[ys[i + j] for j in range(d + 1)] for i in range(d + 1)])
    first_factor = (1 << (d + 1)) * (a - 1) * z - a * c
    defect_numerator = c - (a - 1) * (a**d) * z
    sign = (-1) ** ((d - 1) * (d - 2) // 2)
    require(low == (1 << (d - 1)) * z * first_factor, 'entry minor formula')
    require(
        high == sign * z * first_factor * defect_numerator ** (d - 1),
        'return-charged leading minor formula',
    )
    require(
        v2(low) == d - 1 and v2(abs(high)) == 0,
        'gain grows at entry and vanishes at first defect',
    )
    zero_sizes = []
    for k in range(3, d + 1):
        det = bareiss([[ys[i + j] for j in range(k)] for i in range(k)])
        require(det == 0, 'intervening zero leading minor')
        zero_sizes.append(k)
    return {
        'a': a,
        'c': c,
        'd': d,
        'core': z,
        'n': n,
        'entry_minor': str(low),
        'entry_valuation': d - 1,
        'first_return_minor': str(high),
        'first_return_valuation': 0,
        'zero_sizes': zero_sizes,
    }
