"""Check canonical Pade determinants, integer heights and precision.

From the repository root:
cd wiki/theory/models_computation/pair_trace/L6056_paired_pade_criterion
uv run --no-sync python -O evidence/main.py
Full and quick modes run the same deterministic finite checks.
Normally under one minute and below 1 GiB. No cached output is read.
Infinite statements rely on the owning proof, not this finite domain.
"""

from __future__ import annotations

import json
import random
from fractions import Fraction as F
from math import gcd, lcm

from tools import Checker, evidence_parser


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def val2(x):
    if not x:
        return None
    x = F(x)
    a, b = abs(x.numerator), x.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def evaluate(coefficients, z):
    result = F(0)
    for c in reversed(coefficients):
        result = result * z + c
    return result


def solve(matrix, right):
    n = len(right)
    aug = [list(row) + [right[i]] for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if aug[i][j]), None)
        if pivot is None:
            return None
        aug[j], aug[pivot] = aug[pivot], aug[j]
        divisor = aug[j][j]
        aug[j] = [v / divisor for v in aug[j]]
        for i in range(n):
            if i == j:
                continue
            multiplier = aug[i][j]
            if multiplier:
                aug[i] = [x - multiplier * y for x, y in zip(aug[i], aug[j])]
    return [aug[i][-1] for i in range(n)]


def multiply(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def normal_pairs(positions):
    r, z = F(8, 9), F(2, 3)
    coeff = [r ** (p - positions[0]) for p in positions]
    rows, normal, pairs = [], {}, []
    value = evaluate(coeff, z)
    for n in range(1, 9):
        solution = solve(
            [[coeff[k - j] for j in range(1, n + 1)] for k in range(n + 1, 2 * n + 1)],
            [-coeff[k] for k in range(n + 1, 2 * n + 1)],
        )
        if solution is None:
            rows.append(dict(n=n, singular=True))
            continue
        q = [F(1)] + solution
        p = [
            sum((q[j] * coeff[k - j] for j in range(min(k, n) + 1)), F(0))
            for k in range(n + 1)
        ]
        pv, qv = evaluate(p, z), evaluate(q, z)
        D = lcm(pv.denominator, qv.denominator)
        u, v = int(D * pv), int(D * qv)
        g = gcd(u, v)
        require(g != 0, 'evaluated pair is nonzero')
        u, v, scale = u // g, v // g, F(D, g)
        # An infinite error bound using only order 2n+1 and increasing
        # B positions. This does not assume evaluated nonvanishing.
        theta = (
            val2(scale)
            + 2 * n
            + 1
            + min(
                val2(q[j]) + 3 * (positions[2 * n + 1 - j] - positions[0])
                for j in range(n + 1)
                if q[j]
            )
        )
        error = v * value - u
        error_val = val2(error)
        tail = (val2(v) or 0) + 3 * (positions[-1] + 1 - positions[0]) + len(positions)
        if error_val is not None:
            require(error_val >= theta, 'order-only error lower bound')
            require(error_val < tail, 'independent finite error certificate')
        height = max(abs(u).bit_length(), abs(v).bit_length())
        rows.append(
            dict(
                n=n,
                theta=theta,
                height=height,
                conservative_margin=theta - height,
                exact_error=error_val,
            )
        )
        normal[n] = (p, q, theta - height, u, v)
    for n in range(1, 8):
        if n not in normal or n + 1 not in normal:
            continue
        p, q, m1, u1, v1 = normal[n]
        pp, qq, m2, u2, v2 = normal[n + 1]
        left, right = multiply(p, qq), multiply(pp, q)
        determinant = [x - y for x, y in zip(left, right)]
        require(
            all(c == 0 for c in determinant[:-1]), 'adjacent determinant is a monomial'
        )
        kappa = determinant[-1]
        if not kappa:
            pairs.append(dict(n=n, kappa_zero=True))
            continue
        require(
            evaluate(determinant, z) == kappa * z ** (2 * n + 1),
            'exact nonzero evaluated adjacent determinant',
        )
        require(u1 * v2 - u2 * v1 != 0, 'normalized rational values remain distinct')
        pairs.append(
            dict(n=n, degree=2 * n + 1, nonzero=True, smaller_margin=min(m1, m2))
        )
    gap_pairs = []
    degrees = sorted(normal)
    for lo, hi in zip(degrees, degrees[1:]):
        if hi == lo + 1:
            continue
        p, q, m1, u1, v1 = normal[lo]
        pp, qq, m2, u2, v2 = normal[hi]
        left, right = multiply(p, qq), multiply(pp, q)
        determinant = [x - y for x, y in zip(left, right)]
        support = [k for k, c in enumerate(determinant) if c]
        require(
            len(support) == 1, 'finite degree-gap repair has a monomial determinant'
        )
        require(u1 * v2 - u2 * v1 != 0, 'gap-pair evaluated values are distinct')
        gap_pairs.append(
            dict(
                degrees=[lo, hi], monomial_degree=support[0], smaller_margin=min(m1, m2)
            )
        )
    return dict(rows=rows, adjacent_pairs=pairs, degree_gap_pairs=gap_pairs)


def pade_checks():
    rng = random.Random(7114)
    random_positions = [1]
    for _ in range(127):
        random_positions.append(random_positions[-1] + rng.choice((1, 2)))
    positions, shadow, i = [], F(4), 0
    while len(positions) < 128:
        if shadow >= 3:
            shadow = (9 * shadow - 5) / 8
        else:
            positions.append(i)
            shadow = (27 * shadow - 19) / 16
        i += 1
    square = [(j + 1) ** 2 for j in range(32)]
    # Exact rational geometric control: all normal-looking copies of
    # this same pair have zero cross determinant and must be rejected.
    r, z = F(8, 9), F(2, 3)
    p, q = [F(1)], [F(1), -r * r]
    require(
        evaluate(p, z) / evaluate(q, z) == 1 / (1 - r * r * z),
        'periodic geometric control',
    )
    pp, qq = [F(1), F(1)], [F(1), 1 - r * r, -r * r]
    left, right = multiply(p, qq), multiply(pp, q)
    require(left == right, 'distinct rational polynomial pairs have zero determinant')
    return dict(
        random=normal_pairs(random_positions),
        l6047=normal_pairs(positions),
        square=normal_pairs(square),
        periodic_pair_rejected=True,
    )


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    result = pade_checks()
    checker.check(
        'irregular and fixed-shadow finite schedules',
        len(result['random']['adjacent_pairs']) == 2
        and len(result['l6047']['adjacent_pairs']) == 5,
    )
    checker.check(
        'three exact degree-gap determinants',
        len(result['random']['degree_gap_pairs']) == 2
        and len(result['l6047']['degree_gap_pairs']) == 1,
    )
    checker.check(
        'rational geometric control rejected', result['periodic_pair_rejected']
    )
    print(json.dumps(result, indent=2))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
