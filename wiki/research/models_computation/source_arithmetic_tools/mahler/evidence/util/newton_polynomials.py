"""Newton pivots and explicit polynomial-image refunds, with exact prices."""

from __future__ import annotations

import json
import math
from collections.abc import Iterator
from fractions import Fraction as F

from flint import fmpq, fmpq_mat, fmpz_mat, fmpz_poly

from . import polynomial_images as pi
from .checks import require


def epsilon(k: int) -> int:
    """Return the Thue digit."""
    return k.bit_count() & 1


def count(k: int) -> int:
    """Return the inclusive Thue one-count."""
    return sum(epsilon(i) for i in range(k + 1))


def fraction(x: fmpq) -> F:
    """Convert an exact flint rational."""
    return F(int(x.numerator), int(x.denominator))


def raw_pair(values: list[F], J: int) -> list[F]:
    """Keep both complete coefficients at the original source."""
    _, _, heads = pi.source(J + len(values) + 1)
    mu = [x * pi.Q ** (-pi.choose2(j) - J * j) for j, x in enumerate(values)]
    U = sum(mu)
    V = sum(x * heads[J + j] for j, x in enumerate(mu))
    return [27 * U, 35 * U + F(2**11, 3**7) * V]


def primitive_pair(
    values: list[F],
    J: int,
    expected: dict[str, object] | None = None,
    precision: int = 0,
) -> dict[str, object]:
    """Clear the full vector and pair contents, then certify the source value."""
    den = math.lcm(*(x.denominator for x in values))
    integers = [int(x * den) for x in values]
    content = math.gcd(*integers)
    require(content > 0, 'nonzero evaluated kernel vector')
    raw = raw_pair([F(x // content) for x in integers], J)
    denominator = math.lcm(*(x.denominator for x in raw))
    pair = [int(x * denominator) for x in raw]
    gcd = math.gcd(*pair)
    require(gcd > 0, 'nonzero complete original pair')
    a, b = [x // gcd for x in pair]
    height = max(abs(a), abs(b)).bit_length()
    if expected is not None:
        target = list(map(int, expected['pair']))
        require(
            [a, b] in (target, [-x for x in target]), 'entire individual pair refund'
        )
        precision = max(precision, expected['K'] + 2)
    precision = max(precision, height + 6000)
    residue = (a * pi.original(precision) + b) % (1 << precision)
    require(residue != 0, 'source precision resolves a nonzero value')
    K = pi.v2(residue)
    result = {'pair': [str(a), str(b)], 'K': K, 'H': height, 'margin': K - height}
    if expected is not None:
        require(
            (K, height) == (expected['K'], expected['H']),
            'primitive source valuation and height',
        )
    return result


def check_polynomial(
    row: list[int], n: int, d: int, J: int, D: int, matrix: fmpz_mat | None = None
) -> None:
    """Check every formal coefficient equation, with no truncated row window."""
    require(len(row) == (d + 1) * (D + 1), 'complete polynomial width')
    A = pi.equations(n, d, J, D) if matrix is None else matrix
    require(
        A * fmpz_mat([row]).transpose() == fmpz_mat(A.nrows(), 1),
        'all formal equations',
    )


def pivot_replay() -> dict[str, int]:
    """Check 700 complete-source pivots and 2100 low-coordinate valuations."""
    total = low_count = 0
    for n in range(1, 6):
        for d in range(n + 1, n + 5):
            for J in range(10):
                h, _, _ = pi.source(J + n + d + 1)
                matrix = [
                    [pi.Q ** (t * j) * h[J + t + j] for j in range(d + 1)]
                    for t in range(n)
                ]
                left = fmpq_mat([[str(x) for x in row[:n]] for row in matrix])
                nu = (
                    10 * (pi.choose2(J + n) + pi.choose2(n))
                    + 38 * (J + 2 * n)
                    + count(J + n)
                    + n * epsilon(J + n)
                )
                for m in range(n, d + 1):
                    low = left.solve(fmpq_mat([[str(-row[m])] for row in matrix]))
                    values = [fraction(low[i, 0]) for i in range(n)] + [F(0)] * (
                        d + 1 - n
                    )
                    values[m] = F(1)
                    for i in range(n):
                        predicted = (
                            10 * pi.choose2(n - i)
                            + 38 * (m - i)
                            + count(J + m)
                            - count(J + n - 1)
                            + (n - 1 - i) * epsilon(J + n)
                        )
                        require(
                            pi.v2(values[i]) == predicted,
                            'exact low-coordinate Newton valuation',
                        )
                        low_count += 1
                    require(
                        all(
                            sum(row[j] * values[j] for j in range(d + 1)) == 0
                            for row in matrix
                        ),
                        'actual Cramer kernel relation',
                    )
                    raw = raw_pair(values, J)
                    denominator = math.lcm(*(x.denominator for x in raw))
                    a, b = [int(x * denominator) for x in raw]
                    target = (
                        nu
                        + 38 * (m - n)
                        + count(J + m)
                        - count(J + n)
                        + 11
                        + pi.v2(denominator)
                    )
                    bits = target + 2
                    residue = (a * pi.original(bits) + b) % (1 << bits)
                    require(
                        residue != 0 and pi.v2(residue) == target,
                        'complete infinite-source pivot',
                    )
                    total += 1
    require((total, low_count) == (700, 2100), 'entire Newton test domain')
    return {'pivots': total, 'low_coordinates': low_count}


def cramer_polynomials(n: int, d: int, J: int, m: int) -> list[fmpz_poly]:
    """Construct the two supported primitive cofactor tuples, not a search."""
    columns = [*list(range(n)), m]
    _, w, _ = pi.source(J + n + d + 1)
    matrix = []
    for t in range(n):
        weights = [w[J + t + j] for j in columns]
        denominator = math.lcm(*(x.denominator for x in weights))
        integers = [int(x * denominator) for x in weights]
        gcd = math.gcd(*integers)
        matrix.append(
            [
                fmpz_poly([0] * (t * j) + [integers[a] // gcd])
                for a, j in enumerate(columns)
            ]
        )
    polys = [
        (-1) ** a * pi.determinant([row[:a] + row[a + 1 :] for row in matrix])
        for a in range(n + 1)
    ]
    order = n * (n - 1) * (n - 2) // 6
    require(
        all(all(p[e] == 0 for e in range(order)) for p in polys),
        'common monomial factor',
    )
    polys = [fmpz_poly(p.coeffs()[order:]) for p in polys]
    content = math.gcd(*(int(p.content()) for p in polys))
    polys = [p // content for p in polys]
    require(polys[-1][0] % 2 == 1, 'primitive free constant term is odd')
    degree = order + (n - 1) * m
    require(max(p.degree() for p in polys) == degree, 'exact supported cofactor degree')
    result = [fmpz_poly([]) for _ in range(d + 1)]
    for j, p in zip(columns, polys):
        result[j] = p
    return result


def gauss(v: list[int], w: list[int]) -> list[list[int]]:
    """Deterministically reduce an explicit binary plane lattice."""

    def norm(x: list[int]) -> int:
        return sum(t * t for t in x)

    while True:
        if norm(w) < norm(v):
            v, w = w, v
        numerator, denominator = sum(x * y for x, y in zip(v, w)), norm(v)
        m = (2 * numerator + denominator) // (2 * denominator)
        if m == 0:
            require(
                norm(v) <= norm(w) and 2 * abs(numerator) <= denominator,
                'Gauss reduction inequalities',
            )
            return [v, w]
        w = [x - m * y for x, y in zip(w, v)]


def cubic_replay() -> list[dict[str, object]]:
    """Construct eight core images and three boundary or larger-degree cases."""
    expected_precision = [1619, 1778, 2115, 2274, 4889, 5128, 7139, 12980]
    expected_pairs = [
        [(1620, 808), (1618, 811)],
        [(1779, 889), (1774, 886)],
        [(2120, 1058), (2113, 1056)],
        [(2276, 1136), (2274, 1138)],
        [(4889, 2444), (4890, 2446)],
        [(5127, 2563), (5129, 2564)],
        [(7138, 3567), (7140, 3571)],
        [(12979, 6489), (12982, 6491)],
    ]
    result = []
    cases = [(n, max((3 * n + 1) // 2, n + 1), None, 0) for n in range(1, 9)]
    cases += [(1, 2, 0, 0), (1, 5, 0, 0), (3, 7, 10, 3)]
    for n, d, fixed_shift, extra_degree in cases:
        J0 = 9 * n // 4 if fixed_shift is None else fixed_shift
        J = J0
        while (J + n - 1) % 4 or epsilon((J + n - 1) // 4):
            J += 1
        require(J <= J0 + 11, 'bounded favorable shift')
        D = n * (n - 1) * (n - 2) // 6 + (n - 1) * d + extra_degree
        D2 = 10 * (pi.choose2(d) + J * d)
        D3 = 8 * pi.choose2(J) + 22 * (J + d - n - 1) + count(J + d - n - 1) + 22
        nu = (
            10 * (pi.choose2(J + n) + pi.choose2(n))
            + 38 * (J + 2 * n)
            + count(J + n)
            + n * epsilon(J + n)
        )
        K = D2 + 11 + nu + 38 * (d - n)
        if fixed_shift is None:
            require(expected_precision[n - 1] == K, 'retained image precision')
        Delta = 2**D2 * 3**D3
        mult = 2 ** (38 * d) * 6561**D
        A = pi.equations(n, d, J, D)
        rows, images = [], []
        for m in (n, d):
            polys = cramer_polynomials(n, d, J, m)
            row = [int(p[e]) for p in polys for e in range(D + 1)]
            check_polynomial(row, n, d, J, D, A)
            values = [x * mult for x in pi.evaluated(row, d, D)]
            require(
                all(x.denominator == 1 for x in values),
                'complete specialized vector is integral',
            )
            image = [x * Delta for x in raw_pair(values, J)]
            require(
                all(x.denominator == 1 for x in image), 'full common pair denominator'
            )
            image = list(map(int, image))
            alpha = D2 + 38 * (d - m) - 10 * (pi.choose2(m) + J * m)
            require(pi.v2(image[0]) == alpha, 'exact first-coordinate valuation')
            exact = K + count(J + m) - count(J + n)
            residue = (image[0] * pi.original(exact + 2) + image[1]) % (
                1 << (exact + 2)
            )
            require(
                residue != 0 and pi.v2(residue) == exact,
                'exact complete cofactor value',
            )
            rows.append(row)
            images.append(image)
        B = fmpz_mat(images)
        require(pi.v2(int(B.det())) == K, 'exact binary determinant index')
        modulus = 1 << K
        rho = -pi.original(K) % modulus
        basis = gauss([1, rho], [0, modulus])
        pairs = []
        for index, v in enumerate(basis):
            rational = fmpq_mat([v]) * B.inv()
            odd = math.lcm(*(int(x.denominator) for x in rational.entries()))
            require(odd % 2 == 1, 'only odd lift denominators')
            coeffs = [int(rational[0, i] * odd) for i in range(2)]
            row = [
                sum(coeffs[i] * rows[i][j] for i in range(2)) for j in range(A.ncols())
            ]
            check_polynomial(row, n, d, J, D, A)
            rec = primitive_pair(pi.evaluated(row, d, D), J, precision=K + 64)
            primitive = [x // math.gcd(*v) for x in v]
            actual = list(map(int, rec['pair']))
            require(
                actual in (primitive, [-x for x in primitive]),
                'individual odd multiplier refund',
            )
            if fixed_shift is None:
                require(
                    (rec['K'], rec['H']) == expected_pairs[n - 1][index],
                    'retained cubic-lift value and height',
                )
            require(abs(actual[0]) > 1, 'nonzero at every ordinary integer original')
            pairs.append(rec)
        result.append({'n': n, 'd': d, 'J': J, 'D': D, 'K': K, 'pairs': pairs})
    return result


def load_modules() -> Iterator[tuple[dict[str, object], list[list[int]]]]:
    """Read exact retained bases and their mathematical parameter domain."""
    manifest = json.loads((pi.BASE / 'newton_modules.json').read_text())
    expected = {
        (4, 6, 9, 14),
        (5, 8, 13, 21),
        (5, 8, 16, 21),
        (6, 9, 14, 31),
        (6, 9, 15, 31),
    }
    require(
        len(manifest) == 5 and {tuple(x['parameters']) for x in manifest} == expected,
        'five complete coefficient modules',
    )
    for item in manifest:
        rows = []
        for name in item['basis_parts']:
            rows.extend(
                [
                    list(map(int, row))
                    for row in json.loads((pi.BASE / name).read_text())
                ]
            )
        yield item, rows
