"""Direct verification of retained literal lifts, without lattice reduction."""

from __future__ import annotations

import json
import math
from fractions import Fraction as Q
from pathlib import Path

from . import profile_walk as w


def verify(s, f, L, M, D, B, p, e, bank=None):
    mass = 1
    for j in range(M + 1):
        value = f.get(j, 0)
        w.check(value >= 0, 'nonnegative original coefficient')
        mass += value
        w.check(mass.bit_count() == 1, 'every literal word prefix')
    sigma = M + mass.bit_length()
    alpha = (
        -e
        * sum(
            v * pow(2 * pow(p, -1, 2**sigma), j, 2**sigma)
            for j, v in f.items()
            if j <= M
        )
        % 2**sigma
    )
    fp = w.flint.fmpz_poly([f.get(j, 0) for j in range(M + 1)])
    total = w.flint.fmpz_poly([0])
    power = w.flint.fmpz_poly([1])
    weights = [2**i * p ** (L - i) for i in range(L + 1)]
    coeff = [0]
    U = 0
    for k in range(1, D + 1):
        power = power.mul_low(fp, M + 1)
        A = s['lift'][(k - 1) * (L + 1) : k * (L + 1)]
        w.check(len(A) == L + 1, 'full original coefficient vector')
        total += w.flint.fmpz_poly(A).mul_low(power, M + 1)
        coeff.append((-e) ** k * sum(a * b for a, b in zip(A, weights)))
        U += B**k * sum(abs(a) * b for a, b in zip(A, weights))
    numerator = [int(total[j]) for j in range(L + 1)]
    w.check(numerator == s['B_coefficients'], 'retained actual numerator')
    w.check(
        all(total[j] == 0 for j in range(L + 1, M + 1)),
        'all original contact equations',
    )
    coeff[0] = -sum(a * b for a, b in zip(numerator, weights))
    U += sum(abs(a) * b for a, b in zip(numerator, weights))
    w.check(coeff == s['polynomial'], 'full evaluated polynomial')
    g = math.gcd(*coeff)
    w.check(g > 0 and g == s['content'], 'full primitive content')
    z = [a // g for a in coeff]
    w.check(
        z == s['primitive'] and U == int(s['U']),
        'primitive image and literal graded cost',
    )
    w.check(sigma == s['source_precision'], 'original prefix precision')
    w.check(
        all(
            w.value(z, alpha + j * 2**sigma) % 2 ** s['order'] == 0
            for j in range(D + 1)
        ),
        'uniform original-prefix valuation',
    )
    w.check(Q(s['gain']) == Q(2 ** s['order'] * g, U), 'retained paid gain')
    w.check(
        s['guards'] == [w.value(z, j) % 3 for j in range(3)], 'primitive residue guards'
    )
    if bank is not None:
        val = w.value(z, bank)
        w.check(
            bank % 2**sigma == alpha and val % 2 ** s['order'] == 0, 'same integer bank'
        )
        if val:
            w.check(Q(s['gain']) <= 1, 'nonzero integer bank ceiling')


def main():
    data = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets/witnesses.json').read_text()
    )
    for case in data['base_witnesses']:
        f = {int(j): v for j, v in case['source'].items()}
        verify(
            case['base'],
            f,
            case['base_L'],
            case['base_M'],
            case['base_D'],
            case['B'],
            case['p'],
            case['e'],
            case['bank'],
        )
    for case in data['odd_content_witnesses']:
        f = w.c.word(4096, case['name'])
        args = (
            f,
            case['L'],
            case['M'],
            case['D'],
            case['trial_bank'],
            case['p'],
            case['e'],
        )
        pool = case['saturation']['pool']
        for s in pool:
            verify(s, *args)
        w.check(
            [s['gain'] for s in w.choose(pool)] == case['profile_before'],
            'retained original covering profile',
        )
        for row in case['saturation']['candidates']:
            ss = [pool[j] for j in row['indices']]
            K = max(s['order'] for s in ss)
            vector = [
                sum(
                    Q(c * 2 ** (K - s['order']) * s['lift'][j], s['content'])
                    for c, s in zip(row['coefficients'], ss)
                )
                for j in range(case['D'] * (case['L'] + 1))
            ]
            den = math.lcm(*(x.denominator for x in vector))
            w.check(
                row['result']['lift'] == [int(den * x) for x in vector],
                'literal odd-content combination and clearing',
            )
            verify(row['result'], *args)
        extended = pool + [row['result'] for row in case['saturation']['candidates']]
        w.check(
            [s['gain'] for s in w.choose(extended)] == case['profile_after'],
            'retained combined covering profile',
        )
        before = min(map(Q, case['profile_before']))
        after = min(map(Q, case['profile_after']))
        if case['M'] == 45:
            w.check(
                Q(1, 4) < before < Q(1, 2) and 1 < after < 2,
                'published shallow-45 comparison',
            )
        else:
            w.check(
                Q(1, 2) < before < 1 and 2 < after < 4, 'published covering comparison'
            )
    return len(data['base_witnesses']), len(data['odd_content_witnesses'])
