"""Replay exact even-to-full corrections and their entire rational image.

Only retained input bases and output pairs are used. No lattice reduction
or approximation search is performed. Every final preimage is reconstructed.
"""

from __future__ import annotations

import math
from fractions import Fraction as F

import flint

from .checks import require
from .quadratic import CS, Q, comb, primitive_pair, read, thue
from .refinements import kernel, valuation
from .ternary import source_data

QQ = Q**4


def fq(x: F | int) -> flint.fmpq:
    """Convert a Python rational to an exact Flint rational."""
    x = F(x)
    return flint.fmpq(x.numerator, x.denominator)


def rational(x: flint.fmpq) -> F:
    """Convert a Flint rational without loss."""
    return F(int(x.p), int(x.q))


def primitive_vector(vec: list[F]) -> tuple[list[int], int, int]:
    """Clear and divide the whole rational coefficient vector."""
    den = math.lcm(*(x.denominator for x in vec))
    integral = [int(den * x) for x in vec]
    content = math.gcd(*integral)
    require(content > 0, 'nonzero rational preimage')
    return [x // content for x in integral], den, content


def full_pair(
    vec: list[F | int], weights: list[F], partial: list[F], start: int
) -> tuple[F, F]:
    """Evaluate both original coefficients using complete paired heads."""
    mu = [x * w for x, w in zip(vec, weights)]
    u = sum(mu)
    v = sum(x * partial[2 * (start + j)] for j, x in enumerate(mu))
    return 27 * u, 35 * u + CS * v


def pair_price(
    vec: list[int],
    weights: list[F],
    partial: list[F],
    start: int,
    n: int,
    bits: list[int],
    original: int | None,
) -> dict[str, object]:
    """Pay the full primitive pair and resolve its infinite source valuation."""
    a0, b0 = full_pair(vec, weights, partial, start)
    a, b, den, content = primitive_pair(a0 / 27, (b0 - 35 * a0 / 27) / CS)
    xi = -(35 + CS * partial[-1]) / 27 if original is None else original
    value = a * xi + b
    val = valuation(value, 2)
    nu = (
        40 * (comb(start + n) + comb(n))
        + 87 * (start + 2 * n)
        + (n + 1) * bits[start + n]
        - n * bits[start + n - 1]
    )
    lower = nu + 11 + valuation(den, 2) - valuation(content, 2)
    require(val >= lower, 'full grouped conductor after individual content')
    if original is None:
        k = len(partial) - 1
        tail = valuation(a, 2) + 11 + 10 * comb(k) + 38 * k + sum(bits[: k + 1])
        require(val < tail, 'same infinite source resolved before omitted tail')
        if vec[n] % 2:
            require(val == lower, 'distinguished grouped odd conductor')
    elif value:
        require(abs(value) >= F(2) ** val, 'fixed integer control pays original height')
    height = max(abs(a), abs(b)).bit_length()
    return {
        'a': str(a),
        'b': str(b),
        'denominator': str(den),
        'content': str(content),
        'K': lower,
        'valuation': val if value else 'infinity',
        'height': height,
        'margin': val - height if value else None,
        'guard': a * b > 0 or (valuation(a, 3) > 0 and valuation(b, 3) == 0),
        'source_nonzero': bool(value),
    }


def image_case(data: dict[str, object]) -> dict[str, object]:
    """Reconstruct one entire rational image and both integral output lifts."""
    n, d, start = data['n'], data['d'], data['J']
    require((d, start) == ((5 * n + 2) // 3, 12 * n // 5), 'paired proportions')
    length = start + n + d + 8
    bits = thue(2 * length + 5)
    original, _, partial = source_data(bits, 2 * length, data['kind'])
    even = [
        (partial[2 * k + 1] - partial[2 * k]) / QQ ** comb(k) for k in range(length)
    ]
    full = [
        (partial[2 * k + 2] - partial[2 * k]) / QQ ** comb(k) for k in range(length)
    ]
    rows = [
        [QQ ** (t * j) * full[start + t + j] for j in range(d + 1)] for t in range(n)
    ]
    erows = [
        [QQ ** (t * j) * even[start + t + j] for j in range(d + 1)] for t in range(n)
    ]
    basis = [list(map(int, row)) for row in data['input_basis']]
    rank = d + 1 - n
    require(
        len(basis) == rank and all(len(v) == d + 1 for v in basis), 'even basis domain'
    )
    require(
        all(sum(x * y for x, y in zip(v, row)) == 0 for v in basis for row in erows),
        'every even input row',
    )
    exact = kernel(erows)
    index = abs(int(flint.fmpz_mat([v[n:] for v in basis]).det()))
    full_index = abs(int(flint.fmpz_mat([v[n:] for v in exact]).det()))
    require(index == full_index > 0, 'retained even basis is saturated')
    pivots = (
        list(range(n)) if data['anchor'] == 'left' else list(range(d + 1 - n, d + 1))
    )
    require(data['anchor'] in ('left', 'right'), 'designated pivot block')
    inv = flint.fmpq_mat([[fq(row[j]) for j in pivots] for row in rows]).inv()
    require(
        flint.fmpq_mat([[fq(row[j]) for j in pivots] for row in erows]).det() != 0,
        'even pivot is also invertible',
    )
    weights = [QQ ** (-comb(j) - start * j) for j in range(d + 1)]
    corrected, raw, individual = [], [], []
    require(len(data['individual']) == rank, 'all individual correction prices present')
    for vec, expected in zip(basis, data['individual']):
        residual = [
            sum((x - y) * z for x, y, z in zip(row, erow, vec))
            for row, erow in zip(rows, erows)
        ]
        delta = [
            rational(x)
            for x in (inv * flint.fmpq_mat([[fq(-x)] for x in residual])).entries()
        ]
        lifted = list(map(F, vec))
        for j, x in zip(pivots, delta):
            lifted[j] += x
        require(
            all(sum(x * y for x, y in zip(lifted, row)) == 0 for row in rows),
            'exact complete rational correction',
        )
        lam, den, _ = primitive_vector(lifted)
        price = pair_price(lam, weights, partial, start, n, bits, original)
        away = den // 2 ** valuation(den, 2) // 3 ** valuation(den, 3)
        price.update(
            correction_den_v2=valuation(den, 2),
            correction_den_v3=valuation(den, 3),
            correction_den_away6_bits=away.bit_length(),
        )
        require(
            all(price[k] == v for k, v in expected.items()),
            'each individual correction full price',
        )
        ratio = max(abs(x * weights[j]) for j, x in zip(pivots, delta)) / max(
            abs(x * w) for x, w in zip(vec, weights)
        )
        individual.append((price, ratio))
        corrected.append(lifted)
        raw.append(full_pair(lifted, weights, partial, start))
    den = math.lcm(*(x.denominator for row in raw for x in row))
    integral = [[int(x * den) for x in row] for row in raw]
    content = math.gcd(*(x for row in integral for x in row))
    require(
        (den, content)
        == (int(data['global_denominator']), int(data['global_content'])),
        'entire image denominator and content',
    )
    normalized = [[x // content for x in row] for row in integral]
    hnf, transform = flint.fmpz_mat(normalized).hnf(transform=True)
    positions = [i for i in range(rank) if any(hnf[i, j] for j in (0, 1))]
    hb = [[int(hnf[i, j]) for j in (0, 1)] for i in positions]
    require(
        hb == [list(map(int, row)) for row in data['normalized_image_basis']],
        'entire corrected image HNF',
    )
    require(len(hb) == 2, 'corrected image has rank two')
    transforms = [[int(transform[i, j]) for j in range(rank)] for i in positions]
    det = hb[0][0] * hb[1][1] - hb[0][1] * hb[1][0]
    away = abs(det) // 2 ** valuation(det, 2) // 3 ** valuation(det, 3)
    require(
        (valuation(det, 2), valuation(det, 3), away.bit_length())
        == (data['index_v2'], data['index_v3'], data['index_away6_bits']),
        'complete image index factors',
    )
    output = []
    image_coeffs = []
    for expected in data['pairs']:
        a, b = int(expected['a']), int(expected['b'])
        require(math.gcd(a, b) == 1, 'retained output pair is primitive')
        coords = [
            F(a * hb[1][1] - b * hb[1][0], det),
            F(hb[0][0] * b - hb[0][1] * a, det),
        ]
        scale = math.lcm(*(x.denominator for x in coords))
        coords = [int(scale * x) for x in coords]
        image_coeffs.append(coords)
        coeffs = [
            sum(coords[i] * transforms[i][j] for i in (0, 1)) for j in range(rank)
        ]
        lift = [
            F(den, content) * sum(z * v[j] for z, v in zip(coeffs, corrected))
            for j in range(d + 1)
        ]
        require(
            full_pair(lift, weights, partial, start) == (scale * a, scale * b),
            'explicit preimage of complete image row',
        )
        lam, _, _ = primitive_vector(lift)
        require(
            all(sum(x * y for x, y in zip(lam, row)) == 0 for row in rows),
            'every final integral full row',
        )
        price = pair_price(lam, weights, partial, start, n, bits, original)
        require(
            price == expected,
            'reconstructed output has entire individual primitive price',
        )
        if original is None:
            require(
                price['guard'] and price['margin'] > 0,
                'actual image supplies useful guarded pair',
            )
        output.append(price['margin'])
    require(
        len(image_coeffs) == 2 and abs(int(flint.fmpz_mat(image_coeffs).det())) == 1,
        'selected unnormalized rows form a basis of the corrected image',
    )
    if original is not None:
        require(
            sum(x is None for x in output) == 1, 'control zero form receives no margin'
        )
        require(
            max(x for x in output if x is not None) <= 10,
            'control remaining margin owes original height',
        )
    useful = [(p, r) for p, r in individual if p['source_nonzero']]
    best, ratio = max(useful, key=lambda x: x[0]['margin'])
    if original is None and data['anchor'] == 'left':
        exponent = {2: 97, 4: 211, 6: 323, 8: 436}[n]
        require(
            ratio < F(1, 2**exponent),
            'tiny real correction still has a large exact bill',
        )
    return {
        'n': n,
        'kind': data['kind'],
        'anchor': data['anchor'],
        'individual_margin': best['margin'],
        'image_margins': output,
    }


def replay() -> list[dict[str, object]]:
    """Verify every designated actual and control image case."""
    names = read('paired_image_manifest.json')
    require(len(names) == len(set(names)) == 16, 'complete paired image manifest')
    cases = [read(name) for name in names]
    require(
        {(x['n'], x['kind'], x['anchor']) for x in cases}
        == {
            (n, kind, anchor)
            for n in (2, 4, 6, 8)
            for kind in ('true', 'profile')
            for anchor in ('left', 'right')
        },
        'complete paired image grid',
    )
    return [image_case(data) for data in cases]
