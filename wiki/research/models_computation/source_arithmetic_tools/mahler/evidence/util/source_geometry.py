"""Exact finite content, projected functional and covering calibrations."""

from __future__ import annotations

import math
from fractions import Fraction as F

import flint

from .checks import require
from .paired import fq, rational
from .quadratic import CS, conductor, read, source, thue
from .refinements import kernel, matrix, valuation, weights
from .ternary import source_data


def case(kind: str) -> dict[str, object]:
    """Reconstruct one saturated kernel and its exact source functional."""
    data = read('source_geometry_' + kind + '.json')
    p = data['parameters']
    n, d, start, original = p['n'], p['d'], p['J'], p['M']
    require(
        (n, d, start, original, p['kind']) == (12, 20, 28, 1895, kind),
        'geometry case domain',
    )
    bits = thue(180)
    _, h, partial = source_data(bits, 82, kind)
    rows = matrix(h, n, d, start)
    basis = [list(map(int, row)) for row in data['basis']]
    require(
        len(basis) == p['R'] == 9 and all(len(v) == d + 1 for v in basis),
        'geometry basis domain',
    )
    require(
        all(sum(x * y for x, y in zip(v, row)) == 0 for v in basis for row in rows),
        'geometry complete kernel rows',
    )
    exact = kernel(rows)
    require(
        abs(int(flint.fmpz_mat([v[n:] for v in basis]).det()))
        == abs(int(flint.fmpz_mat([v[n:] for v in exact]).det()))
        > 0,
        'geometry basis spans the saturated integral kernel',
    )
    nu, d2, d3 = conductor({'n': n, 'd': d, 'J': start, 'bits': bits})
    n2 = d2 + 11 + nu
    require(
        (nu, d2, d3, n2) == (p['nu'], p['D2'], p['D3'], p['N2']),
        'geometry conductor and complete denominator',
    )
    delta = 2**d2 * 3**d3
    ww = weights(d + 1, start)
    mus = [[x * w for x, w in zip(v, ww)] for v in basis]
    gram = flint.fmpq_mat(
        [[fq(sum(x * y for x, y in zip(v, w))) for w in mus] for v in mus]
    )
    raw = []
    for mu in mus:
        u = sum(mu)
        v = sum(x * partial[start + j] for j, x in enumerate(mu))
        raw.append([27 * u * delta, (35 * u + CS * v) * delta])
    require(
        all(x.denominator == 1 for row in raw for x in row), 'full image is cleared'
    )
    raw = [[int(x) for x in row] for row in raw]
    glob = math.gcd(*(x for row in raw for x in row))
    image = flint.fmpz_mat([[x // glob for x in row] for row in raw]).hnf()
    hb = [
        [int(image[i, j]) for j in (0, 1)]
        for i in range(len(basis))
        if any(image[i, j] for j in (0, 1))
    ]
    require(
        hb == [list(map(int, row)) for row in data['image_basis']],
        'entire normalized source image',
    )
    index = abs(int(flint.fmpz_mat(hb).det()))
    require(
        (valuation(index, 2), valuation(index, 3)) == (n2, d3 + 3),
        'source image local indices',
    )
    away = index // 2**n2 // 3 ** (d3 + 3)
    values = [original * a + b for a, b in raw]
    gcd_value = math.gcd(*values)
    e = (
        valuation((source(bits, n2 + 1) - original) % (1 << (n2 + 1)), 2)
        if kind == 'true'
        else math.inf
    )
    require(
        (str(glob), str(away), str(gcd_value), e if kind == 'true' else 'infinity')
        == (p['g_global'], p['iota_o'], p['g_M'], p['e']),
        'source evaluation content and contact',
    )
    require(
        glob == away == 1 and gcd_value == 2 ** min(e, n2),
        'exact finite source content formula',
    )
    z = flint.fmpq_mat([[fq(F(x, delta))] for x in values])
    rho2 = rational((z.transpose() * gram.solve(z))[0, 0])
    distance2 = F(gcd_value, delta) ** 2 / rho2
    norms = sorted(rational(gram[i, i]) for i in range(len(basis)))
    radius2 = (2 * len(basis)) ** 2 * norms[-2]
    require(rho2 == F(data['rho_M_squared']) > 0, 'exact projected rational functional')
    require(
        distance2 == F(data['real_transverse_distance_squared']),
        'exact transverse distance',
    )
    require(
        radius2 == F(data['SD_radius_squared']), 'exact certified covering test radius'
    )
    require(
        sum(x == 0 for x in values)
        == p['count_zero_basis']
        == (0 if kind == 'true' else 8),
        'actual and control zero directions',
    )
    pivots, lower = [], [[flint.fmpq(0) for _ in basis] for _ in basis]
    for i in range(len(basis)):
        for j in range(i):
            lower[i][j] = (
                gram[i, j]
                - sum(lower[i][k] * lower[j][k] * pivots[k] for k in range(j))
            ) / pivots[j]
        pivots.append(gram[i, i] - sum(lower[i][k] ** 2 * pivots[k] for k in range(i)))
    low, high = (3648, 3649) if kind == 'true' else (3866, 3868)
    require(
        F(2) ** (2 * low) < min(map(rational, pivots))
        and norms[-2] < F(2) ** (2 * high),
        'outward exact successive-minimum enclosure',
    )
    if kind == 'profile':
        require(
            radius2 < distance2,
            'all vectors inside the control test radius have zero value',
        )
    return {
        'kind': kind,
        'source_contact': e if kind == 'true' else 'infinity',
        'ell_log2_enclosure': [low, high],
        'zero_directions': p['count_zero_basis'],
    }


def replay() -> list[dict[str, object]]:
    """Check the nonlinear counterexample and both affine calibrations."""
    require(
        math.gcd(1 * (1 - 1), 2**20) == 2**20 and valuation(1 - 0, 2) == 0,
        'nonlinear evaluation-content counterexample',
    )
    return [case(kind) for kind in ('true', 'profile')]
