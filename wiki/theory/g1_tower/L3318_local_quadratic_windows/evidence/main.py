"""Finite exact evidence for L3318, run from the repository root.

Reconstruct local Gaussian windows, full prices and infinite-tail bounds;
retain internal-defect failures and all three cyclic controls. All inputs
are specified below. Expected runtime: a few seconds. No quick mode.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd, log2

from flint import fmpz_poly as Poly

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def ck(value: object, name: str) -> None:
    """Fail on a mathematical obligation, including under python -O."""
    if not CHECKER.check(name, bool(value)):
        raise ArithmeticError(name)


def v2(value: int) -> int:
    """Exact order of a nonzero integer."""
    value = abs(int(value))
    if not value:
        raise ArithmeticError('valuation at zero')
    return (value & -value).bit_length() - 1


def gaussians(r: int, a: int) -> list[Poly]:
    """Integral recurrence, without a rational product specialization."""
    row = [Poly([1])]
    for n in range(1, r + 1):
        row = [
            (row[h] if h < n else Poly([]))
            + (row[h - 1].left_shift(a * (n - h)) if h else Poly([]))
            for h in range(n + 1)
        ]
    return row


def denominator(j: int, r: int, a: int, b: int, g: int) -> Poly:
    """The stated Gaussian denominator, with no content division."""
    return sum(
        (
            Q.left_shift(h * (a * j + b)) * (-(2**g)) ** h
            for h, Q in enumerate(gaussians(r, a))
        ),
        Poly([]),
    )


def source(
    count: int, a: int, b: int, eta: dict[int, int], clocks: list[int]
) -> tuple[Poly, list[int], list[int]]:
    """Literal coefficients, with the first omitted support and clock."""
    p, totals, values = [0], [0], {}
    cumulative = 1
    for i in range(count):
        ck(cumulative == 2 ** totals[i], 'ordinary cumulative powers')
        values[p[i]] = (2 ** clocks[i] - 1) * cumulative
        cumulative += values[p[i]]
        totals.append(totals[-1] + clocks[i])
        p.append(p[-1] + a * (i + 1) + b + eta.get(i + 1, 0))
    coeff = [0] * (p[count - 1] + 1)
    for exponent, value in values.items():
        coeff[exponent] = value
    return Poly(coeff), p, totals


def weighted(poly: Poly, n: int, absolute: bool = False) -> int:
    """Clear evaluation at two thirds at the declared common degree."""
    ck(poly.degree() <= n, 'declared degree clears the full graph')
    weight, out = 3**n, 0
    for i in range(poly.degree() + 1):
        c = int(poly[i])
        out += (abs(c) if absolute else c) * weight
        weight = (weight // 3) * 2
    return out


def price(
    A: Poly, B: Poly, D: int, e: int, k: int, prefix: Poly
) -> tuple[int, int, int, int]:
    """Price all original coordinates, even when D exceeds actual degree."""
    C = B * prefix + (2**e * A).left_shift(k)
    n = D + k
    u, v = weighted(B, n), weighted(C, n)
    P = weighted(B, n, True) + weighted(C, n, True)
    common = gcd(u, v)
    ck(common != 0, 'nonzero image')
    odd = common >> v2(common)
    return u, v, P, odd


def window_case(j: int, a: int = 1, b: int = 6, g: int = 2) -> None:
    """Vary all coefficients outside the window and keep a full prefix."""
    r, count = 5 * j // 8, 2 * j + 12
    eta = {i: 1 + i % 3 for i in range(1, count + 1) if not j - r < i <= j + r - 1}
    clocks = [
        g if j - r <= i <= j + r - 1 else 1 + (i * i + 3 * i + 1) % 4
        for i in range(count)
    ]
    phi, p, totals = source(count, a, b, eta, clocks)
    B = denominator(j, r, a, b, g)
    D = p[j - 1] + a * r * (r + 1) // 2
    N = p[j] + r * (a * j + b)
    product = B * phi
    A = product.truncate(D + 1)
    residual = product - A
    first = next(i for i in range(len(residual)) if residual[i])
    orders = [i + v2(residual[i]) for i in range(len(residual)) if residual[i]]
    rawV = N + totals[j] + g * r
    ck(B.degree() <= D and N > D, 'degree envelope and nontrivial contact')
    ck(first == N, 'exact formal order with all earlier terms')
    ck(
        int(residual[N]) == (-1) ** r * (2**g - 1) * 2 ** (totals[j] + g * r),
        'first residual coefficient',
    )
    ck(min(orders) == rawV and orders.count(rawV) == 1, 'unique least dyadic term')
    ck(p[count] + totals[count] > rawV, 'omitted infinite tail has greater order')
    ck(v2(weighted(residual, residual.degree())) == rawV, 'evaluated finite order')
    e, k, prefix = 2, 3, Poly([1, 3, 2])
    u, v, P, _ = price(A, B, D, e, k, prefix)
    V = rawV + e + k
    ck(u > 0 and v > 0, 'positive form with the complete nonzero prefix')
    ck(P * 2 ** (a * j * j // 80) < 2**V, 'paid finite margin without gcd saving')
    print(
        {
            'kind': 'window',
            'j': j,
            'a': a,
            'b': b,
            'g': g,
            'D': D,
            'N': N,
            'V': V,
            'margin': V - log2(P),
        }
    )


def powers_case(j: int) -> None:
    """A prefix of the fixed infinite word with defects at powers of eight."""
    r, count = 5 * j // 8, 2 * j + 12
    eta, d = {}, 1
    while d <= count:
        eta[d] = 1
        d *= 8
    phi, p, totals = source(count, 1, 6, eta, [1] * count)
    ck(not any(j - r < i <= j + r - 1 for i in eta), 'powers-eight clean window')
    B = denominator(j, r, 1, 6, 1)
    D, N = p[j - 1] + r * (r + 1) // 2, p[j] + r * (j + 6)
    product = B * phi
    A = product.truncate(D + 1)
    residual = product - A
    ck(
        next(i for i in range(len(residual)) if residual[i]) == N,
        'powers-eight contact',
    )
    rawV = N + j + r
    ck(
        min(i + v2(residual[i]) for i in range(len(residual)) if residual[i]) == rawV,
        'powers-eight tail order',
    )
    ck(p[count] + totals[count] > rawV, 'powers-eight infinite-tail certification')
    u, v, P, _ = price(A, B, D, 0, 6, Poly([]))
    ck(
        u > 0 and v > 0 and P * 2 ** (j * j // 80) < 2 ** (rawV + 6),
        'powers-eight positive paid form',
    )
    print(
        {
            'kind': 'powers8',
            'j': j,
            'D': D,
            'N': N,
            'V': rawV + 6,
            'margin': rawV + 6 - log2(P),
        }
    )


def determinant(rows: list[list[Poly]]) -> Poly:
    """Exact fraction-free elimination with every division checked."""
    rows = [[Poly(x) for x in row] for row in rows]
    old, sign, n = Poly([1]), 1, len(rows)
    for k in range(n - 1):
        if not rows[k][k]:
            pivotrow = next((i for i in range(k + 1, n) if rows[i][k]), None)
            if pivotrow is None:
                return Poly([])
            rows[k], rows[pivotrow] = rows[pivotrow], rows[k]
            sign = -sign
        pivot = rows[k][k]
        for i in range(k + 1, n):
            for h in range(k + 1, n):
                value = pivot * rows[i][h] - rows[i][k] * rows[k][h]
                rows[i][h], remainder = divmod(value, old)
                ck(not remainder, 'fraction-free exact division')
            rows[i][k] = Poly([])
        old = pivot
    return sign * rows[-1][-1]


def internal_failures() -> None:
    """Retain the direct and full gcd-reduced one-defect failures."""
    j, count = 16, 100
    phi, p, totals = source(count, 1, 6, {j: 1}, [1] * count)
    for method, r in (('direct', 10), ('determinant', 8)):
        if method == 'direct':
            B = denominator(j, r, 1, 6, 1)
            D = p[j - 1] + r * (r + 1) // 2
            A = (B * phi).truncate(D + 1)
        else:
            terms = [Poly([2**i]).left_shift(pi) for i, pi in enumerate(p[: j + r + 3])]
            sums, current = [], Poly([])
            for term in terms:
                sums.append(current)
                current += term
            m = j - r
            rows = [[terms[m + i + h] for h in range(r + 1)] for i in range(r)]
            B = determinant([[Poly([1])] * (r + 1), *rows])
            A = determinant([[sums[m + h] for h in range(r + 1)], *rows])
            common = A.gcd(B)
            A, B = A // common, B // common
            if B[0] < 0:
                A, B = -A, -B
            D = max(A.degree(), B.degree())
        residual = B * phi - A
        first = next(i for i in range(len(residual)) if residual[i])
        orders = [i + v2(residual[i]) for i in range(len(residual)) if residual[i]]
        rawV = min(orders)
        ck(orders.count(rawV) == 1, 'failure precision is exact')
        ck(p[count] + totals[count] > rawV, 'failure infinite-tail certification')
        u, v, P, odd = price(A, B, D, 0, 6, Poly([]))
        V = rawV + 6
        expected = (265, 276, 300) if method == 'direct' else (326, 417, 447)
        ck((D, first, V) == expected, 'exact single-defect witness')
        ck(
            u > 0 and v > 0 and odd == 1,
            'failure keeps positive images and full content',
        )
        ck(2**V * odd < P, 'single-defect paid failure')
        print(
            {
                'kind': method,
                'j': j,
                'r': r,
                'D': D,
                'N': first,
                'V': V,
                'margin': V - log2(P),
            }
        )


def main() -> int:
    """Run the stated finite coverage and exact cyclic controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    for j in (8, 16, 32, 64):
        window_case(j)
    for params in ((24, 1, 0, 4), (24, 2, 0, 1), (32, 3, 2, 3)):
        window_case(*params)
    for j in (24, 192):
        powers_case(j)
    internal_failures()
    xi = F(2, 3)
    ck(
        8 * (1 - 2 * xi) + xi**3 + 4 * xi**4 + 44 * xi**5 - 48 * xi**6 == 0,
        'seed-seven root',
    )
    ck(4 * (1 - 2 * xi**2) - xi**2 == 0, 'minus-cycle root')
    xi5 = F(2, 5)
    ck(4 * (1 - 8 * xi5**2) + 7 * xi5**2 == 0, 'multiplier-five cyclic root')
    ck(3**5 < 2**8 and 5**89 > 2**144, 'signs of the leading price comparisons')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
