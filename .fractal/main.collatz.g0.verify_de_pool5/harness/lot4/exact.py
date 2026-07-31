#!/usr/bin/env python3
"""Exact primitives for the lot-4 disjoint reproduction.

The frozen depth-free programs certify ``log_2(3)`` with an atanh series.
This verifier deliberately uses the positive Mercator expansions

    ln(2)   = sum_{n>=1} 1/(n 2^n),
    ln(3/2) = sum_{n>=1} 1/(n 3^n),

with rational geometric tail bounds.  No frozen program is imported.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import permutations


def mercator_reciprocal_bounds(
    denominator: int, terms: int
) -> tuple[Fraction, Fraction]:
    """Bound -ln(1-1/denominator) by a positive rational series."""
    if denominator < 2 or terms < 1:
        raise ValueError("bad Mercator parameters")
    lower = sum(
        (Fraction(1, n * denominator**n) for n in range(1, terms + 1)),
        Fraction(0),
    )
    # For n >= terms+1, replace 1/n by 1/(terms+1) and sum
    # the resulting geometric series.
    tail = Fraction(
        1,
        (terms + 1) * (denominator - 1) * denominator**terms,
    )
    return lower, lower + tail


def log_one_over_one_minus_bounds(
    z: Fraction, terms: int
) -> tuple[Fraction, Fraction]:
    """Bound -ln(1-z), 0 <= z <= 1/2, by its positive series."""
    if not (0 <= z <= Fraction(1, 2)) or terms < 1:
        raise ValueError("series input outside [0,1/2]")
    lower = sum(
        (z**n / n for n in range(1, terms + 1)),
        Fraction(0),
    )
    if z == 0:
        return lower, lower
    tail = z ** (terms + 1) / ((terms + 1) * (1 - z))
    return lower, lower + tail


def alpha_interval(terms: int = 384) -> tuple[Fraction, Fraction]:
    """Enclose alpha=log_2(3)=1+ln(3/2)/ln(2)."""
    l2, u2 = mercator_reciprocal_bounds(2, terms)
    l32, u32 = mercator_reciprocal_bounds(3, terms)
    if l2 <= 0:
        raise ArithmeticError("nonpositive ln(2) lower bound")
    return 1 + l32 / u2, 1 + u32 / l2


def common_cf_digits(
    lower: Fraction, upper: Fraction, count: int
) -> list[int]:
    """Return the CF digits common to every number in [lower, upper]."""
    if not (0 < lower < upper):
        raise ValueError("bad continued-fraction interval")
    lo, hi = lower, upper
    out: list[int] = []
    for index in range(count):
        a_lo = lo.numerator // lo.denominator
        a_hi = hi.numerator // hi.denominator
        if a_lo != a_hi:
            raise ArithmeticError(
                f"CF digit {index} undecided: endpoint floors "
                f"{a_lo} and {a_hi}"
            )
        out.append(a_lo)
        lo -= a_lo
        hi -= a_hi
        if lo <= 0 or hi <= 0:
            raise ArithmeticError("a rational endpoint terminated")
        lo, hi = 1 / hi, 1 / lo
    return out


def convergents(digits: list[int]) -> tuple[list[int], list[int]]:
    """Build p_n,q_n from their defining two-column recurrence."""
    p: list[int] = []
    q: list[int] = []
    pm2, pm1 = 0, 1
    qm2, qm1 = 1, 0
    for digit in digits:
        pn = digit * pm1 + pm2
        qn = digit * qm1 + qm2
        p.append(pn)
        q.append(qn)
        pm2, pm1 = pm1, pn
        qm2, qm1 = qm1, qn
    return p, q


def certified_ladder(
    count: int = 120, terms: int = 384
) -> tuple[list[int], list[int], list[int], tuple[Fraction, Fraction]]:
    bounds = alpha_interval(terms)
    digits = common_cf_digits(*bounds, count)
    p, q = convergents(digits)
    return digits, p, q, bounds


def log2_integer_bounds(
    value: int, terms: int = 256
) -> tuple[Fraction, Fraction]:
    """Enclose log_2(value) using positive Mercator series only."""
    if value <= 0:
        raise ValueError("logarithm input must be positive")
    exponent = value.bit_length() - 1
    scaled = Fraction(value, 1 << exponent)
    # scaled = 1/(1-z), with 0 <= z < 1/2.
    z = 1 - 1 / scaled
    lx, ux = log_one_over_one_minus_bounds(z, terms)
    l2, u2 = mercator_reciprocal_bounds(2, terms)
    return exponent + lx / u2, exponent + ux / l2


def fib(index: int) -> int:
    if index < 0:
        raise ValueError("negative Fibonacci index")
    left, right = 0, 1
    for _ in range(index):
        left, right = right, left + right
    return left


def n_value(p: list[int], r: int) -> int:
    """The W1 exponent N_r=p_{r+1}-3p_r-21."""
    return p[r + 1] - 3 * p[r] - 21


def shifted_integer_gt(power_two: int, odd_factor: int, right: int) -> bool:
    """Decide 2^power_two*odd_factor > right without a giant shift."""
    if power_two < 0 or odd_factor <= 0 or right <= 0:
        raise ValueError("bad shifted-integer comparison")
    left_bits = power_two + odd_factor.bit_length()
    right_bits = right.bit_length()
    if left_bits != right_bits:
        return left_bits > right_bits
    # Equality of bit lengths can occur only when ``right`` already carries
    # that many bits, so this exact comparison cannot create a larger object
    # than one already in memory.
    return (odd_factor << power_two) > right


def w_holds(
    p: list[int], q: list[int], r: int, j: int
) -> bool:
    """Decide the exact corpus (W) predicate in both directions."""
    n = n_value(p, r)
    if n < 0:
        return False
    m = j - r
    base = q[j] * (q[j] + q[j + 1]) * 9 ** (m - 2)
    return shifted_integer_gt(n, q[r + 1] ** 4, base**4)


def g_holds(q: list[int], r: int, j: int) -> bool:
    return q[j] > 1 << (j - r + 1)


def cond3_fails(q: list[int], j: int) -> bool:
    """Decide the disjunction defining failure of Cond_3."""
    exponent = q[j] - 3 * q[j - 1]
    if exponent < 0:
        return True
    right = 49**4 * q[j + 1] ** 4
    # If exponent is this large, 3^exponent > 2^exponent > right.
    if exponent >= right.bit_length():
        return False
    return 3**exponent < right


def mechanical_height(
    seam: int, bounds: tuple[Fraction, Fraction]
) -> int:
    """Certify E_s=floor((s+1)alpha)-1 from both rational endpoints."""
    if seam < 0:
        raise ValueError("negative seam")
    lo, hi = bounds
    scale = seam + 1
    floor_lo = (scale * lo.numerator) // lo.denominator
    floor_hi = (scale * hi.numerator) // hi.denominator
    if floor_lo != floor_hi:
        raise ArithmeticError(
            f"height {seam} undecided: {floor_lo} versus {floor_hi}"
        )
    return floor_lo - 1


def coefficients_mod(
    digits: list[int],
    p: list[int],
    q: list[int],
    index: int,
    modulus: int,
) -> tuple[int, int]:
    """Construct the stated A_index,B_index directly modulo ``modulus``."""
    digit = digits[index]
    a_value = sum(
        pow(
            3,
            (digit - 1 - t) * q[index - 1] + q[index - 2],
            modulus,
        )
        * pow(2, t * p[index - 1], modulus)
        for t in range(digit)
    ) % modulus
    b_value = pow(2, digit * p[index - 1], modulus)
    return a_value, b_value


def matching_continuant_mod(
    digits: list[int],
    p: list[int],
    q: list[int],
    r: int,
    j: int,
    modulus: int,
) -> int:
    """Enumerate path matchings, never the author's K recurrence."""
    vertices = tuple(range(r + 2, j + 1))
    edges = tuple(range(r + 3, j + 1))
    coefficients = {
        n: coefficients_mod(digits, p, q, n, modulus)
        for n in vertices
    }
    total = 0
    for mask in range(1 << len(edges)):
        chosen = tuple(
            edges[k] for k in range(len(edges)) if mask & (1 << k)
        )
        if any(
            chosen[k + 1] == chosen[k] + 1
            for k in range(len(chosen) - 1)
        ):
            continue
        incident: set[int] = set()
        weight = 1
        for edge in chosen:
            incident.update((edge - 1, edge))
            weight = weight * coefficients[edge][1] % modulus
        for vertex in vertices:
            if vertex not in incident:
                weight = weight * coefficients[vertex][0] % modulus
        total = (total + weight) % modulus
    return total


def v2(value: int) -> int:
    value = abs(value)
    if value == 0:
        raise ValueError("v2(0)")
    return (value & -value).bit_length() - 1


def matrix_multiply(
    left: tuple[tuple[int, int], tuple[int, int]],
    right: tuple[tuple[int, int], tuple[int, int]],
) -> tuple[tuple[int, int], tuple[int, int]]:
    return (
        (
            left[0][0] * right[0][0] + left[0][1] * right[1][0],
            left[0][0] * right[0][1] + left[0][1] * right[1][1],
        ),
        (
            left[1][0] * right[0][0] + left[1][1] * right[1][0],
            left[1][0] * right[0][1] + left[1][1] * right[1][1],
        ),
    )


def digit_transfer(
    digits: tuple[int, ...]
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Return M(a_last)...M(a_first), M(a)=((a,1),(1,0))."""
    result = ((1, 0), (0, 1))
    for digit in digits:
        result = matrix_multiply(((digit, 1), (1, 0)), result)
    return result


def determinant_by_permutations(digits: tuple[int, ...]) -> int:
    """Compute the continuant as a tridiagonal determinant.

    This is intentionally disjoint from the target checker's two-term
    continuant recurrence.  The superdiagonal is 1 and subdiagonal -1.
    """
    size = len(digits)
    if size == 0:
        return 1
    total = 0
    for perm in permutations(range(size)):
        product = 1
        inversions = 0
        for row, column in enumerate(perm):
            inversions += sum(
                1 for earlier in range(row) if perm[earlier] > column
            )
            if column == row:
                entry = digits[row]
            elif column == row + 1:
                entry = 1
            elif column + 1 == row:
                entry = -1
            else:
                entry = 0
            product *= entry
            if product == 0:
                break
        total += (-1 if inversions % 2 else 1) * product
    return total
