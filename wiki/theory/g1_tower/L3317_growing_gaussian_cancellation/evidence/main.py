"""Exact finite evidence for L3317; run from the repository root.

All inputs are reconstructed, and all predicates are exact. Logarithms only
report finite margins. The written proof establishes the infinite statement.
No quick mode or cached input; runtime is a few seconds.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd, log2
from pathlib import Path

from flint import fmpz_poly as Poly

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def ck(condition: object, name: str) -> None:
    """Record an exact obligation and stop on failure."""
    if not CHECKER.check(name, bool(condition)):
        raise ArithmeticError(name)


def gaussians(r: int, curvature: int) -> list[Poly]:
    """Construct the complete Gaussian row by its integral recurrence."""
    row = [Poly([1])]
    for n in range(1, r + 1):
        row = [
            (row[h] if h < n else Poly([]))
            + (row[h - 1].left_shift(curvature * (n - h)) if h else Poly([]))
            for h in range(n + 1)
        ]
    return row


def weighted(poly: Poly, degree: int, absolute: bool = False) -> int:
    """Clear evaluation at two thirds, optionally taking coefficient moduli."""
    ck(poly.degree() <= degree, 'graph degree bound')
    weight, ans = 3**degree, 0
    for i in range(poly.degree() + 1):
        value = int(poly[i])
        ans += (abs(value) if absolute else value) * weight
        weight = (weight // 3) * 2
    return ans


def v2(value: int) -> int:
    """Return the exact binary order of a nonzero integer."""
    value = abs(int(value))
    if not value:
        raise ArithmeticError('valuation at zero')
    return (value & -value).bit_length() - 1


def support(
    count: int, curvature: int = 1, offset: int = 6, perturbed: bool = False
) -> list[int]:
    """Construct the declared quadratic or perturbed support."""
    p = [0]
    for i in range(1, count):
        p.append(
            p[-1] + curvature * i + offset + (i.bit_count() % 2 if perturbed else 0)
        )
    return p


def source(p: list[int], gap: int = 1) -> Poly:
    """Construct a finite literal source and check its cumulative powers."""
    t = 2**gap
    coeff = [0] * (p[-1] + 1)
    total = 1
    for i, pi in enumerate(p):
        ck(total == t**i, 'literal cumulative powers')
        coeff[pi] = (t - 1) * t**i
        total += coeff[pi]
    return Poly(coeff)


def measure(
    A: Poly, B: Poly, residual: Poly, shift: int = 6
) -> tuple[int, int, int, int, int, int, int]:
    """Price both graph blocks and compute finite residual precision."""
    D = max(A.degree(), B.degree())
    first = next(i for i in range(len(residual)) if residual[i])
    V = min(i + v2(residual[i]) for i in range(len(residual)) if residual[i]) + shift
    u, v = 3**shift * weighted(B, D), 2**shift * weighted(A, D)
    price = 3**shift * weighted(B, D, True) + 2**shift * weighted(A, D, True)
    content = gcd(u, v)
    ck(content != 0, 'nonzero evaluated image')
    odd = content >> v2(content)
    return D, first, V, u, v, price, odd


def gaussian_case(
    j: int, curvature: int = 1, offset: int = 6, gap: int = 1, perturbed: bool = False
) -> None:
    """Check a Gaussian construction or its stated perturbation failure."""
    r, t = 5 * j // 8, 2**gap
    p = support(j + r + 4, curvature, offset, perturbed)
    s = curvature * j + offset
    B = sum(
        (
            Q.left_shift(h * s) * (-t) ** h
            for h, Q in enumerate(gaussians(r, curvature))
        ),
        Poly([]),
    )
    D = p[j - 1] + curvature * r * (r + 1) // 2
    N = p[j] + r * s
    product = B * source(p, gap)
    A = product.truncate(D + 1)
    degree, first, V, u, v, price, odd = measure(A, B, product - A)
    ck(degree == D, 'actual numerator degree')
    ck(u > 0 and v > 0, 'positive original graph image')
    if not perturbed:
        ck(B.degree() == r * s <= D, 'Gaussian denominator degree')
        ck(first == N, 'full formal contact')
        ck(N + gap * (j + r) + 6 == V, 'finite tail order matches proof')
        ck(
            int(product[N]) == (-1) ** r * (t - 1) * t ** (j + r),
            'first residual coefficient',
        )
        ck(price < 2**V, 'strict raw saving')
        if j >= 16:
            ck(
                price * 2 ** (curvature * j * j // 80) < 2**V,
                'finite quadratic saving bound',
            )
    else:
        expected = {8: (89, 92, 106), 16: (273, 274, 297), 32: (908, 909, 947)}
        ck((D, first, V) == expected[j], 'exact perturbed failure witness')
        ck(first < N, 'Gaussian contact fails under perturbation')
        ck(2**V * odd < price, 'perturbed failure includes evaluated odd saving')
    print(
        {
            'kind': 'perturbed_gaussian' if perturbed else 'gaussian',
            'j': j,
            'r': r,
            'curvature': curvature,
            'offset': offset,
            'gap': gap,
            'D': D,
            'N': first,
            'V': V,
            'margin': V - log2(price),
            'odd_saving': log2(odd),
        }
    )


def determinant(matrix: list[list[Poly]]) -> Poly:
    """Compute a polynomial determinant by exact fraction-free elimination."""
    matrix = [[Poly(x) for x in row] for row in matrix]
    n = len(matrix)
    old, sign = Poly([1]), 1
    for k in range(n - 1):
        if not matrix[k][k]:
            row = next((i for i in range(k + 1, n) if matrix[i][k]), None)
            if row is None:
                return Poly([])
            matrix[k], matrix[row] = matrix[row], matrix[k]
            sign = -sign
        pivot = matrix[k][k]
        for i in range(k + 1, n):
            for h in range(k + 1, n):
                value = pivot * matrix[i][h] - matrix[i][k] * matrix[k][h]
                matrix[i][h], remainder = divmod(value, old)
                ck(not remainder, 'fraction-free polynomial determinant division')
            matrix[i][k] = Poly([])
        old = pivot
    return sign * matrix[-1][-1]


def determinant_case(j: int, r: int, perturbed: bool) -> None:
    """Check the full gcd-reduced consecutive-difference repair."""
    p = support(j + r + 5, perturbed=perturbed)
    terms = [Poly([2**i]).left_shift(pi) for i, pi in enumerate(p)]
    sums, current = [], Poly([])
    for term in terms:
        sums.append(current)
        current += term
    m = j - r
    rows = [[terms[m + i + k] for k in range(r + 1)] for i in range(r)]
    B = determinant([[Poly([1])] * (r + 1), *rows])
    A = determinant([[sums[m + k] for k in range(r + 1)], *rows])
    common = A.gcd(B)
    A, B = A // common, B // common
    if B[0] < 0:
        A, B = -A, -B
    D = max(A.degree(), B.degree())
    while p[-1] < 2 * D + 2 * j * j:
        i = len(p)
        p.append(p[-1] + i + 6 + (i.bit_count() % 2 if perturbed else 0))
    degree, first, V, u, v, price, odd = measure(A, B, B * source(p) - A)
    ck(degree == D and u > 0 and v > 0, 'reduced determinant positive image')
    if perturbed and j >= 12:
        ck(2**V * odd < price, 'reduced determinant paid failure')
        ck(odd == 1, 'no evaluated odd content repairs these cases')
    if perturbed and j == 16:
        ck((D, first, V) == (323, 425, 455), 'exact determinant failure witness')
    print(
        {
            'kind': 'perturbed_determinant' if perturbed else 'quadratic_determinant',
            'j': j,
            'r': r,
            'D': D,
            'N': first,
            'V': V,
            'degreeB': B.degree(),
            'common_degree': common.degree(),
            'margin': V - log2(price) + log2(odd),
        }
    )


def full_source_witness() -> None:
    """Verify a retained positive full-source row without lattice reduction."""
    data = json.loads((Path(__file__).parent / 'assets/perturbed_row.json').read_text())
    D, L, shift = data['D'], data['L'], data['shift']
    ck(
        (D, L, shift, data['support_offset']) == (187, 264, 6, 6),
        'witness source parameters',
    )
    p = [0]
    while p[-1] <= D + L:
        i = len(p)
        p.append(p[-1] + i + 6 + i.bit_count() % 2)
    B = Poly(data['B'])
    product = B * source(p)
    A = product.truncate(D + 1)
    ck(B.degree() <= D, 'witness integral denominator degree')
    ck(not any(product[i] for i in range(D + 1, L)), 'witness entire formal contact')
    # In each shifted source tail, p_l+l strictly increases. The first
    # supported index beyond contact therefore bounds the infinite tail.
    orders = []
    for i in range(len(B)):
        if B[i]:
            ell = next(ell for ell, pi in enumerate(p) if i + pi >= L)
            orders.append(i + p[ell] + ell + v2(B[i]))
    V = shift + min(orders)
    u, v = 3**shift * weighted(B, D), 2**shift * weighted(A, D)
    price = 3**shift * weighted(B, D, True) + 2**shift * weighted(A, D, True)
    ck(V == 282, 'witness guaranteed infinite-tail precision')
    ck(u > 0 and v > 0, 'witness positive original-bank form')
    ck(price * 2**31 < 2**V, 'witness more than thirty-one bits of raw saving')
    print(
        {
            'kind': 'full_source_witness',
            'D': D,
            'L': L,
            'V': V,
            'margin': V - log2(price),
        }
    )


def main() -> int:
    """Run every declared finite case and the cyclic-bank controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    for j in (4, 8, 16, 32, 64, 96):
        gaussian_case(j)
    for args in ((16, 2, 0, 1), (24, 1, 6, 3), (32, 3, 2, 2)):
        gaussian_case(*args)
    for j in (8, 16, 32):
        gaussian_case(j, perturbed=True)
    for perturbed in (False, True):
        for j, r in ((8, 4), (12, 6), (16, 8)):
            determinant_case(j, r, perturbed)
    full_source_witness()
    xi = F(2, 3)
    ck(
        8 * (1 - 2 * xi) + xi**3 + 4 * xi**4 + 44 * xi**5 - 48 * xi**6 == 0,
        'actual seed-seven root retained',
    )
    ck(4 * (1 - 2 * xi**2) - xi**2 == 0, 'minus-cycle root retained')
    xi5 = F(2, 5)
    ck(4 * (1 - 8 * xi5**2) + 7 * xi5**2 == 0, 'multiplier-five cyclic root retained')
    ck(3**5 < 2**8 and 3**89 < 2**144, 'positive multiplier-three leading margin')
    ck(5**89 > 2**144 and 5 > 2**2, 'multiplier-five price obstruction')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
