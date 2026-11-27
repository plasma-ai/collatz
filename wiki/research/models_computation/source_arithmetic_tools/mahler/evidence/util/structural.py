"""Exact first tests of periodic, content, branching and paired repairs."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction as F

import flint

from .checks import require
from .paired import QQ, full_pair, pair_price
from .quadratic import (
    C0,
    C1,
    CS,
    Z0,
    Z1,
    Q,
    R,
    comb,
    heads,
    primitive_pair,
    read,
    source,
    thue,
)
from .refinements import introws, kernel, valuation
from .ternary import source_data


def periodic_content() -> dict[str, object]:
    """Check periodic contacts, entire minor content and elementary failures."""
    contacts = []
    for p in range(1, 17):
        bits = thue(6 * p + 20)
        periodic = [bits[k % p] for k in range(len(bits))]
        k = next(k for k, (x, y) in enumerate(zip(bits, periodic)) if x != y)
        v = valuation(p, 2)
        u = p // 2**v
        require(
            p <= k <= (p if u == 1 else 2**v * (u + 2)), 'periodic first-mismatch bound'
        )
        expected = 11 + 10 * comb(k) + 38 * k + sum(bits[:k])
        actual = valuation(
            (source(bits, expected + 1) - source(periodic, expected + 1))
            % (1 << (expected + 1)),
            2,
        )
        require(actual == expected, 'complete periodic-source contact')
        contacts.append(actual)
    require(
        contacts[:8] == [49, 98, 304, 225, 392, 846, 490, 599],
        'periodic contact calibration',
    )
    contents = []
    for n in range(1, 11):
        start = 12 * n // 5
        cumulative = list(itertools.accumulate(thue(start + 3 * n + 5)))
        vandermonde = math.prod(
            (3 ** (8 * s) - 2 ** (10 * s)) ** (n - s) for s in range(1, n)
        )
        for d in (n, 2 * n):
            for kind in ('constant', 'thue'):
                rows = [
                    [
                        Q ** (t * j)
                        * (R ** cumulative[start + t + j] if kind == 'thue' else F(1))
                        for j in range(d + 1)
                    ]
                    for t in range(n)
                ]
                normal = flint.fmpz_mat(introws(rows)).transpose().hnf()
                basis = [
                    [int(normal[i, j]) for j in range(n)]
                    for i in range(d + 1)
                    if any(normal[i, j] for j in range(n))
                ]
                require(len(basis) == n, 'maximal-minor content has full row rank')
                content = abs(int(flint.fmpz_mat(basis).det()))
                for prime in (2, 3):
                    content //= prime ** valuation(content, prime)
                require(
                    content == (1 if kind == 'thue' else vandermonde),
                    'entire maximal-minor ideal away from 2 and 3',
                )
                contents.append(content.bit_length())
    shifted = [[-1, 1], [-1, -1]]
    require(
        int(flint.fmpz_mat(shifted).det()) == 2, 'shifted Thue tensor is not rank one'
    )
    require(F(1) * R**2 - R**2 == 0, 'unweighted moment determinant vanishes')
    require(
        Q * R**2 - R**2 == F(4, 9) * (Q - 1) != 0,
        'quadratic weighting repairs this minor',
    )
    return {'period_contacts': contacts, 'content_cases': len(contents)}


def branches() -> list[dict[str, object]]:
    """Replay every selected narrow and wide complete branching form."""
    records = read('branch_selected.json')
    require(len(records) == 18, 'all narrow and wide branching tests retained')
    require(
        {(r['kind'], r['n'], r['wide']) for r in records}
        == {
            (kind, n, wide)
            for kind, upper in (('two_D', 6), ('full_source', 3))
            for n in range(1, upper + 1)
            for wide in (False, True)
        },
        'complete branching parameter grid',
    )
    output = []
    for rec in records:
        n, d, start, kind = rec['n'], rec['d'], rec['J'], rec['kind']
        if kind == 'two_D':
            alpha = Q * Z0**2
            components = [(F(1), alpha, True), (-Z0, Q**2 * alpha, True)]
        else:
            components = []
            for c, z in ((C0, Z0), (C1, Z1)):
                alpha = R * Q * z * z
                components.extend(
                    [
                        (F(5, 6) * c, alpha, False),
                        (F(1, 6) * c, alpha, True),
                        (R * z * c, Q**2 * alpha, False),
                    ]
                )
        require(
            start == 12 * n // 5
            and d
            == (
                (5 * len(components) * n + 2) // 3
                if rec['wide']
                else len(components) * n
            ),
            'branch shape',
        )
        length = start + d + n + 20
        terms = [
            sum(
                c * QQ ** comb(k) * alpha**k * (-1 if sign and k.bit_count() % 2 else 1)
                for c, alpha, sign in components
            )
            for k in range(length + 1)
        ]
        partial = [F(0)]
        for term in terms[:-1]:
            partial.append(partial[-1] + term)
        if kind == 'full_source':
            _, old = heads(thue(2 * length + 2), 2 * length)
            require(
                all(partial[k] == old[2 * k] for k in range(length + 1)),
                'all six branches retain every original term',
            )
        else:
            old = [
                (-1 if k.bit_count() % 2 else 1) * Q ** comb(k) * Z0**k
                for k in range(2 * length)
            ]
            require(
                all(terms[k] == old[2 * k] + old[2 * k + 1] for k in range(length)),
                'two twisted branches retain the entire partial D value',
            )
        fixture = rec['vector']
        vec = list(map(int, fixture['lambda_vector']))
        require(len(vec) == d + 1 and any(vec), 'branch witness dimension')
        for _, alpha, sign in components:
            for t in range(n):
                require(
                    sum(
                        vec[j]
                        * QQ ** (t * j)
                        * alpha**j
                        * (-1 if sign and (start + t + j).bit_count() % 2 else 1)
                        for j in range(d + 1)
                    )
                    == 0,
                    'complete branch cancellation row',
                )
        mu = [x * QQ ** (-comb(j) - start * j) for j, x in enumerate(vec)]
        u, v = sum(mu), sum(x * partial[start + j] for j, x in enumerate(mu))
        if kind == 'full_source':
            a, b, den, content = primitive_pair(u, v)
            xi = -(35 + CS * partial[-1]) / 27
        else:
            den = math.lcm(u.denominator, v.denominator)
            content = math.gcd(int(u * den), int(v * den))
            a, b = int(u * den) // content, -int(v * den) // content
            xi = partial[-1]
        val = valuation(a * xi + b, 2)
        require(
            val
            < valuation(a, 2)
            + valuation(terms[-1], 2)
            + (11 if kind == 'full_source' else 0),
            'branch value resolved before the entire omitted tail',
        )
        height = max(abs(a), abs(b)).bit_length()
        observed = {
            'a': str(a),
            'b': str(b),
            'denominator': str(den),
            'content': str(content),
            'valuation': val,
            'height': height,
            'margin': val - height,
            'nonzero_positive_guard': (
                a * b > 0 or (valuation(a, 3) > 0 and valuation(b, 3) == 0)
            ),
        }
        require(
            all(observed[k] == v for k, v in fixture.items() if k != 'lambda_vector'),
            'branch complete primitive price',
        )
        output.append(
            {'n': n, 'kind': kind, 'wide': rec['wide'], 'margin': val - height}
        )
    return output


def grouped() -> list[dict[str, object]]:
    """Replay grouped forms and the local denominator boundary grid."""
    records = read('grouped_selected.json')
    require(
        len(records) == 18
        and {(x['n'], x['kind'], x['split']) for x in records}
        == {
            (n, kind, s)
            for n in (4, 6, 8)
            for kind in ('true', 'profile')
            for s in (0, 1, 2)
        },
        'complete grouped selected grid',
    )
    output = []
    beta = [R * Q**3 * z * z for z in (Z0, Z1)]
    alpha = [R * Q * z * z for z in (Z0, Z1)]
    for rec in records:
        n, d, start, kind, split = (
            rec['n'],
            rec['d'],
            rec['J'],
            rec['kind'],
            rec['split'],
        )
        require(
            (d, start) == ((5 * n + 2) // 3, 12 * n // 5),
            'grouped selected proportions',
        )
        length = start + n + d + 10
        bits = thue(2 * length + 5)
        original, _, partial = source_data(bits, 2 * length, kind)
        full = [
            (partial[2 * k + 2] - partial[2 * k]) / QQ ** comb(k) for k in range(length)
        ]
        odd = [
            (partial[2 * k + 2] - partial[2 * k + 1]) / QQ ** comb(k)
            for k in range(length)
        ]
        residual = [
            odd[k + 2] - sum(beta) * odd[k + 1] + math.prod(beta) * odd[k]
            for k in range(length - 2)
        ]
        require(
            bool(any(residual)) == (kind == 'profile'),
            'actual unit odd recurrence distinguishes fixed-original control',
        )
        require(
            all(
                valuation(x, 2) == 87 * k + bits[k] and valuation(x, 3) == -85 * k - 46
                for k, x in enumerate(full)
            ),
            'both grouped valuation profiles',
        )
        if kind == 'true':
            require(
                all(
                    full[k]
                    == sum(
                        c * (F(5 + (-1) ** bits[k], 6) * a**k + R * z * b**k)
                        for c, z, a, b in zip((C0, C1), (Z0, Z1), alpha, beta)
                    )
                    for k in range(length)
                ),
                'exact complete Thue paired identity',
            )
        rows = [
            [QQ ** (t * j) * full[start + t + j] for j in range(d + 1)]
            for t in range(n)
        ]
        rows.extend(
            [
                [QQ ** (t * j) * odd[start + t + j] for j in range(d + 1)]
                for t in range(split)
            ]
        )
        weights = [QQ ** (-comb(j) - start * j) for j in range(d + 1)]
        zeros = 0
        for fixture in rec['vectors']:
            vec = list(map(int, fixture['vector']))
            require(
                len(vec) == d + 1
                and all(sum(x * y for x, y in zip(vec, row)) == 0 for row in rows),
                'every full and additional odd-half row',
            )
            observed = pair_price(vec, weights, partial, start, n, bits, original)
            require(
                all(observed[k] == v for k, v in fixture.items() if k != 'vector'),
                'grouped complete primitive selected price',
            )
            zeros += not observed['source_nonzero']
        if (n, kind, split) == (8, 'profile', 0):
            require(zeros == 6, 'six retained grouped zero directions')
        output.append(
            {
                'n': n,
                'kind': kind,
                'split': split,
                'margin': rec['vectors'][0]['margin'],
            }
        )
    # Include left-head and equal-weight boundary cases in the universal formula checks.
    for n in range(1, 5):
        d = n + 1
        for start in (0, 1, 3):
            length = start + n + d + 8
            bits = thue(2 * length + 5)
            _, partial = heads(bits, 2 * length)
            values = [
                (partial[2 * k + 2] - partial[2 * k]) / QQ ** comb(k)
                for k in range(length)
            ]
            rows = [
                [QQ ** (t * j) * values[start + t + j] for j in range(d + 1)]
                for t in range(n)
            ]
            basis = kernel(rows)
            weights = [QQ ** (-comb(j) - start * j) for j in range(d + 1)]
            pairs = [full_pair(v, weights, partial, start) for v in basis]
            den = math.lcm(*(x.denominator for pair in pairs for x in pair))
            d2 = 40 * (comb(d) + start * d)
            d3 = 32 * comb(start) + 53 * (start + d - n - 1) + 53
            require(
                den == 2**d2 * 3**d3,
                'grouped exact common denominator including boundary cases',
            )
            require(any(v[n] % 2 for v in basis), 'grouped odd coset is nonempty')
            for vec in basis:
                pair_price(vec, weights, partial, start, n, bits, None)
    return output


def replay() -> dict[str, object]:
    """Run the complete structural first-test domain."""
    return {
        'elementary': periodic_content(),
        'branching': branches(),
        'grouped': grouped(),
    }
