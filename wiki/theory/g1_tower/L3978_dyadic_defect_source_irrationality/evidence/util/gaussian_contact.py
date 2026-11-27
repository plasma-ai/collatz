"""Finite original-source contact tests in the quadratic-exponent variable."""

from __future__ import annotations

import math

import dyadic
import source_auxiliary as sa

sh = dyadic.sh
require = dyadic.require


def construct(e: int, m: int) -> list[dict[str, object]]:
    """Rebuild maximal formal contact, then pay the full original polynomial."""
    columns = [(i, j) for i in range(e + 1) for j in range(m + 1)]
    upto = 3 * len(columns) + 40
    coefficients = [sh.Q(0)] * (upto + 1)
    cumulative = 0
    n = 0
    while n * (n - 1) // 2 <= upto:
        cumulative += sh.csk.tm(n)
        coefficients[n * (n - 1) // 2] += sh.csk.R**cumulative * sum(
            c * z**n for c, z in zip(sh.csk.cs, sh.csk.zs)
        )
        n += 1
    constant = coefficients[0]
    coefficients[0] = sh.Q(0)
    series = sh.Poly(coefficients)
    powers = [sh.Poly([1])]
    for _ in range(e):
        powers.append((powers[-1] * series).truncate(upto + 1))
    rows = [
        [powers[i][k - j] if k >= j else sh.Q(0) for i, j in columns]
        for k in range(upto + 1)
    ]
    # Kernel dimension is monotone in the number of cancelled coefficients.
    # Binary search finds its final nonzero value without one RREF per row.
    lo, hi = 0, upto + 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        _, basis = sa.nullspace(rows[:mid])
        if basis:
            lo = mid
        else:
            hi = mid
    require(hi < upto + 1, 'Gaussian contact search resolves the final kernel')
    rank, basis = sa.nullspace(rows[:lo])
    next_rank, next_basis = sa.nullspace(rows[: lo + 1])
    require(
        len(basis) == 1 and rank + 1 == next_rank == len(columns) and not next_basis,
        'maximal contact has one direction and the next coefficient kills it',
    )
    output = []
    for vector in basis:
        remainder = sum(
            (
                sh.Poly([sh.Q(0)] * j + [value]) * powers[i]
                for value, (i, j) in zip(vector, columns)
            ),
            sh.Poly([]),
        )
        require(all(remainder[k] == 0 for k in range(lo)), 'all formal cancellations')
        require(remainder[lo] != 0, 'exact first surviving formal coefficient')
        specialized = sh.Poly(
            [
                sum(
                    value * sh.csk.q**j
                    for value, (i, j) in zip(vector, columns)
                    if i == a
                )
                for a in range(e + 1)
            ]
        )
        scale = 16 * sh.csk.C7
        original = specialized(
            sh.Poly([-sh.Q(35) / scale - constant, -sh.Q(27) / scale])
        )
        primitive, denominator, content = sh.primitive(original)
        require(primitive.degree() == e, 'degree survives complete original pullback')
        integers = [int(x) for x in primitive]
        require(math.gcd(*integers) == 1, 'full coefficient content removed')
        require(
            denominator == math.lcm(*(int(x.q) for x in original)),
            'least denominator retained',
        )
        require(
            content == math.gcd(*(int(x * denominator) for x in original)),
            'full original coefficient gcd retained',
        )
        norm = sum(abs(x) for x in integers)
        bits = max(8192, 2 * norm.bit_length() + 1024)
        valuations = []
        for precision in (bits, bits + 257):
            value = sh.evalmod(primitive, sh.source(precision, 'tm'), 1 << precision)
            require(value != 0, 'ordinary-word source evaluation resolved')
            valuations.append(sh.valuation(value, 2))
        require(
            valuations[0] == valuations[1] and valuations[0] < bits - 64,
            'actual source order agrees at two independent precisions',
        )
        height = valuations[0]
        require(
            all(int(primitive(x)) % 3 != 0 for x in range(3)),
            'no root modulo three',
        )
        if e > 1:
            require(
                norm > (1 << height), 'tested nonlinear primitive price is negative'
            )
        output.append(
            {
                'source_degree': e,
                'base_degree': m,
                'rank': rank,
                'dimension': len(basis),
                'formal_order': lo,
                'H': height,
                'norm_bits': math.log2(norm),
                'gain_per_degree': (height - math.log2(norm)) / e,
                'exact_positive_gain': norm < (1 << height),
                'integer_root_obstruction_prime': 3,
                'coefficients': [str(x) for x in integers],
                'least_denominator': str(denominator),
                'full_gcd': str(content),
                'auxiliary': [str(x) for x in vector],
                'columns': columns,
                'bits': bits,
            }
        )
    return output


def certificate(*, quick: bool) -> list[dict[str, object]]:
    """Check the stated finite grid; no all-degree price conclusion is inferred."""
    parameters = (
        ((1, 2), (2, 2), (3, 2))
        if quick
        else (
            (1, 2),
            (1, 4),
            (1, 8),
            (1, 12),
            (2, 2),
            (2, 4),
            (2, 8),
            (3, 2),
            (3, 4),
            (3, 6),
        )
    )
    expected = {
        (1, 2): (5, 215),
        (1, 4): (9, 295),
        (1, 8): (17, 413),
        (1, 12): (25, 569),
        (2, 2): (8, 384),
        (2, 4): (14, 510),
        (2, 8): (26, 707),
        (3, 2): (11, 491),
        (3, 4): (19, 690),
        (3, 6): (27, 842),
    }
    output = []
    for e, m in parameters:
        rows = construct(e, m)
        require(len(rows) == 1, 'one retained contact polynomial per parameter pair')
        row = rows[0]
        require(
            (row['formal_order'], row['H']) == expected[e, m],
            'retained formal and original-source orders',
        )
        output.append(row)
    return output
