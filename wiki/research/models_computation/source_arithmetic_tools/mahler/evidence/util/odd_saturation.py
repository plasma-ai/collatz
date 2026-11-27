"""Explicit odd-saturation lifts with exact Gauss certificates and full refunds.

The full even-kernel input bases are reconstructed and checked; no large
lattice reduction search is needed to replay the compact retained outputs.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction as F
from pathlib import Path

import flint

from .checks import require
from .paired import fq, full_pair, pair_price, primitive_vector, rational
from .quadratic import Q, comb, thue
from .refinements import kernel, valuation
from .ternary import source_data

BASE = Path(__file__).resolve().parents[1]


def norm(v: list[int]) -> int:
    """Return the exact squared Euclidean norm."""
    return sum(x * x for x in v)


def gauss(basis: list[list[int]]) -> tuple[list[list[int]], int]:
    """Reduce a two-dimensional integer basis by exact nearest projection."""
    u, v = [list(x) for x in basis]
    steps = 0
    while True:
        if norm(v) < norm(u):
            u, v = (v, u)
        dot = sum((a * b for a, b in zip(u, v)))
        mu = (2 * dot + norm(u)) // (2 * norm(u))
        if not mu:
            require(
                norm(u) <= norm(v) and 2 * abs(dot) <= norm(u),
                'norm(u) <= norm(v) and 2 * abs(dot) <= norm(u)',
            )
            return ([u, v], steps)
        v = [b - mu * a for a, b in zip(u, v)]
        steps += 1


def image_case(witness: dict[str, object]) -> dict[str, object]:
    """Reconstruct one complete image and all three primitive lifts."""
    n, kind, anchor = (witness['n'], witness['kind'], witness['anchor'])
    data = json.loads(
        (BASE / f'assets/paired_image_{n}_{kind}_{anchor}.json').read_text()
    )
    d, J = (data['d'], data['J'])
    require(
        (d, J) == (witness['d'], witness['J']) == ((5 * n + 2) // 3, 12 * n // 5),
        'retained image shape',
    )
    length = J + n + d + 8
    bits = thue(2 * length + 5)
    original, _, partial = source_data(bits, 2 * length, kind)
    QQ = Q**4
    even = [
        (partial[2 * k + 1] - partial[2 * k]) / QQ ** comb(k) for k in range(length)
    ]
    full = [
        (partial[2 * k + 2] - partial[2 * k]) / QQ ** comb(k) for k in range(length)
    ]
    E = [[QQ ** (t * j) * even[J + t + j] for j in range(d + 1)] for t in range(n)]
    A = [[QQ ** (t * j) * full[J + t + j] for j in range(d + 1)] for t in range(n)]
    basis = [list(map(int, v)) for v in data['input_basis']]
    require(
        all(sum((x * y for x, y in zip(row, v))) == 0 for row in E for v in basis),
        'all((sum((x * y for x, y in zip(row, v))) == 0 for row in E for v in basis))',
    )
    exact = kernel(E)
    require(
        abs(int(flint.fmpz_mat([v[n:] for v in basis]).det()))
        == abs(int(flint.fmpz_mat([v[n:] for v in exact]).det()))
        > 0,
        'abs(int(flint.fmpz_mat([v[n:] for v in basis]).det())) == abs(int(flint.fmpz_mat([v[n:] for v in exact]).det())) > 0',
    )
    pivots = list(range(n)) if anchor == 'left' else list(range(d + 1 - n, d + 1))
    inv = flint.fmpq_mat([[fq(row[j]) for j in pivots] for row in A]).inv()
    weights = [QQ ** (-comb(j) - J * j) for j in range(d + 1)]
    corrected, raw = ([], [])
    for v in basis:
        residual = [
            sum(((a - e) * x for a, e, x in zip(ar, er, v))) for ar, er in zip(A, E)
        ]
        delta = [
            rational(x)
            for x in (inv * flint.fmpq_mat([[fq(-x)] for x in residual])).entries()
        ]
        w = list(map(F, v))
        for j, x in zip(pivots, delta):
            w[j] += x
        require(
            all(sum((x * y for x, y in zip(row, w))) == 0 for row in A),
            'all((sum((x * y for x, y in zip(row, w))) == 0 for row in A))',
        )
        corrected.append(w)
        raw.append(full_pair(w, weights, partial, J))
    den = math.lcm(*(x.denominator for row in raw for x in row))
    integral = [[int(x * den) for x in row] for row in raw]
    content = math.gcd(*(x for row in integral for x in row))
    normalized = [[x // content for x in row] for row in integral]
    hn, tr = flint.fmpz_mat(normalized).hnf(transform=True)
    pos = [i for i in range(len(basis)) if any(hn[i, j] for j in (0, 1))]
    hb = [[int(hn[i, j]) for j in (0, 1)] for i in pos]
    trans = [[int(tr[i, j]) for j in range(len(basis))] for i in pos]
    require(
        hb == [list(map(int, row)) for row in data['normalized_image_basis']],
        "hb == [list(map(int, row)) for row in data['normalized_image_basis']]",
    )
    require(
        (den, content)
        == (int(data['global_denominator']), int(data['global_content'])),
        "(den, content) == (int(data['global_denominator']), int(data['global_content']))",
    )
    require(
        len(hb) == 2 and hb[1][0] == 0 and hb[0][0] % 2,
        'len(hb) == 2 and hb[1][0] == 0 and hb[0][0] % 2',
    )
    det = hb[0][0] * hb[1][1]
    K = valuation(det, 2)
    require(data['index_v2'] == K, "K == data['index_v2']")
    modulus = 1 << K
    slope = hb[0][1] * pow(hb[0][0], -1, modulus) % modulus
    from .quadratic import source

    xi = original if kind == 'profile' else source(bits, K)
    discrepancy = (slope + xi) % modulus
    sigma = K if not discrepancy else valuation(discrepancy, 2)
    if anchor == 'left':
        require(sigma == K, 'sigma == K')
    require(
        (K, sigma) == (witness['K'], witness['source_contact']),
        'image index and actual source contact',
    )
    require(
        [x['label'] for x in witness['outputs']] == ['first', 'second', 'ternary'],
        'three output directions',
    )
    red = [list(map(int, x['raw_pair'])) for x in witness['outputs'][:2]]
    dot = sum((a * b for a, b in zip(*red)))
    require(
        norm(red[0]) <= norm(red[1]) and 2 * abs(dot) <= norm(red[0]),
        'exact Gauss reduction certificate',
    )
    require(
        3 * norm(red[0]) * norm(red[1]) <= 4 * modulus**2,
        'Gauss second direction bound',
    )
    require(
        all(((b - slope * a) % modulus == 0 for a, b in red)),
        'both rows in the odd saturation',
    )
    require(
        abs(red[0][0] * red[1][1] - red[0][1] * red[1][0]) == modulus,
        'abs(red[0][0] * red[1][1] - red[0][1] * red[1][0]) == modulus',
    )
    candidates = [*red, [a + b for a, b in zip(*red)], [a - b for a, b in zip(*red)]]
    guarded = list(map(int, witness['outputs'][2]['raw_pair']))
    require(
        guarded in candidates and guarded[0] % 3 == 0 and (guarded[1] % 3 != 0),
        'short ternary line',
    )
    require(
        3 * max(map(abs, guarded)) ** 2 * norm(red[0]) <= 16 * modulus**2,
        'complete guarded coefficient bound',
    )
    outputs = []
    for label, w in [*list(zip(('first', 'second'), red)), ('ternary', guarded)]:
        a, b = w
        co = [F(a * hb[1][1], det), F(hb[0][0] * b - hb[0][1] * a, det)]
        odd = math.lcm(*(x.denominator for x in co))
        require(
            odd % 2 and det // modulus % odd == 0,
            'odd % 2 and det // modulus % odd == 0',
        )
        co = [int(odd * x) for x in co]
        coeff = [sum(co[i] * trans[i][j] for i in range(2)) for j in range(len(basis))]
        lift = [
            F(den, content) * sum((c * v[j] for c, v in zip(coeff, corrected)))
            for j in range(d + 1)
        ]
        require(
            full_pair(lift, weights, partial, J) == (odd * a, odd * b),
            'full_pair(lift, weights, partial, J) == (odd * a, odd * b)',
        )
        lam, _vden, _vgcd = primitive_vector(lift)
        require(
            all(sum((x * y for x, y in zip(row, lam))) == 0 for row in A),
            'all((sum((x * y for x, y in zip(row, lam))) == 0 for row in A))',
        )
        price = pair_price(lam, weights, partial, J, n, bits, original)
        gcd = math.gcd(a, b)
        require(
            (int(price['a']), int(price['b'])) == (a // gcd, b // gcd),
            "(int(price['a']), int(price['b'])) == (a // gcd, b // gcd)",
        )
        lower = sigma - valuation(gcd, 2)
        require(
            price['valuation'] == 'infinity' or price['valuation'] >= lower,
            "price['valuation'] == 'infinity' or price['valuation'] >= lower",
        )
        if price['valuation'] != 'infinity':
            require(
                price['margin'] >= sigma - max(abs(a), abs(b)).bit_length(),
                "price['margin'] >= sigma - max(abs(a), abs(b)).bit_length()",
            )
        pa, pb = (int(price['a']), int(price['b']))
        if kind == 'true' and label in ('first', 'second'):
            require(abs(pa) > 1, 'actual primitive Gauss pair has no integer root')
        integer_guard = abs(pa) != 1 or -pb // pa <= 0 if pa else True
        require(math.gcd(pa, pb) == 1, 'math.gcd(pa, pb) == 1')
        if label == 'ternary':
            require(
                valuation(pa, 3) > 0 and valuation(pb, 3) == 0,
                'valuation(pa, 3) > 0 and valuation(pb, 3) == 0',
            )
        expected = witness['outputs'][len(outputs)]
        require((str(a), str(b)) == tuple(expected['raw_pair']), 'retained raw pair')
        require(
            (str(pa), str(pb)) == (expected['a'], expected['b']),
            'entire individual primitive refund',
        )
        for key in ('K', 'valuation', 'height', 'margin', 'guard', 'source_nonzero'):
            require(price[key] == expected[key], 'retained complete price: ' + key)
        require(
            lower == expected['intrinsic_K'], 'actual contact after primitive content'
        )
        require(
            integer_guard == expected['integer_guard'],
            'positive integer nonvanishing guard',
        )
        outputs.append(dict(label=label, intrinsic_K=lower, **price))
    return {
        'n': n,
        'kind': kind,
        'anchor': anchor,
        'kappa': K,
        'contact': sigma,
        'outputs': outputs,
    }


def replay() -> list[dict[str, object]]:
    """Replay the full twelve-image domain from compact exact pairs."""
    witnesses = json.loads((BASE / 'assets/odd_saturation.json').read_text())
    domain = {
        (n, kind, anchor)
        for n in (2, 4, 6, 8)
        for kind, anchor in (('true', 'left'), ('profile', 'left'), ('true', 'right'))
    }
    require(
        len(witnesses) == 12
        and {(r['n'], r['kind'], r['anchor']) for r in witnesses} == domain,
        'complete twelve-image input domain',
    )
    return [image_case(w) for w in witnesses]
