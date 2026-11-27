"""Actual growing signed products, with all q clearing and primitive content."""

from __future__ import annotations

import json
import math
from fractions import Fraction as Q
from pathlib import Path

from . import profile_walk as w
from .ball_precision import order as ball_order

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def mul(A, B):
    C = {}
    for (i, k), a in A.items():
        for (j, l), b in B.items():
            key = (i + j, k + l)
            C[key] = C.get(key, 0) + a * b
    return {key: v for key, v in C.items() if v}


def source_poly(s, data):
    L, D, e = data['L'], data['D'], data['e']
    C = {(i, 0): -v for i, v in enumerate(s['B_coefficients']) if v}
    for k in range(1, D + 1):
        for i in range(L + 1):
            v = (-e) ** k * s['lift'][(k - 1) * (L + 1) + i]
            if v:
                C[i, k] = v
    return C


def construct(s, data, d, sign):
    L, M, D, p = data['L'], data['M'], data['D'], data['p']
    g, k = s['content'], s['order']
    w.check(any(s['primitive'][1:]), 'nonconstant primitive base')
    quantum = Q(p * g * 2**k, 2 ** (L + 1))
    w.check(quantum.denominator == 1, 'integer coefficient for the q-shift')
    C0 = source_poly(s, data)
    product = {(0, 0): 1}
    image = w.flint.fmpz_poly([1])
    base = w.flint.fmpz_poly(s['primitive'])
    for j in range(d):
        C = C0.copy()
        if j:
            C[L + 1, 0] = -sign * j * int(quantum)
        product = mul(product, C)
        image *= base - sign * j * 2**k
    newL = d * (L + 1) - 1
    newM = newL + M - L
    newD = d * D
    w.check(max(i for i, _ in product) <= newL, 'exact q-degree budget')
    coeff = [
        sum(v * 2**i * p ** (newL - i) for (i, l), v in product.items() if l == j)
        for j in range(newD + 1)
    ]
    w.check(
        w.flint.fmpz_poly(coeff) == p ** (d - 1) * g**d * image,
        'entire evaluated nonlinear product',
    )
    fullg = math.gcd(*coeff)
    primitive = [v // fullg for v in coeff]
    image_content = math.gcd(*map(int, image.coeffs()))
    U = sum(
        abs(v) * 2**i * p ** (newL - i) * data['trial_bank'] ** j
        for (i, j), v in product.items()
    )
    cost_upper = p ** (d - 1) * math.prod(Q(s['U']) + j * g * 2**k for j in range(d))
    w.check(U <= cost_upper, 'literal coefficient product cost')
    certified, values = ball_order(primitive, data['source_alpha'], data['precision'])
    target = d * k + w.c.v2(math.factorial(d))
    w.check(
        certified >= max(0, target - w.c.v2(image_content)),
        'factorial dyadic order after primitive content',
    )
    odd = image_content // 2 ** w.c.v2(image_content)
    bound = Q(odd * 2 ** w.c.v2(math.factorial(d))) / math.prod(
        1 / Q(s['gain']) + j for j in range(d)
    )
    gain = Q(2**certified * fullg, U)
    w.check(gain >= bound, 'paid growing-product lower bound')
    # Only the original prefix is used for the formal contact test as well.
    fp = w.flint.fmpz_poly([-data['e'] * data['f'].get(j, 0) for j in range(M + 1)])
    powers = [w.flint.fmpz_poly([1])]
    for _ in range(newD):
        powers.append(powers[-1].mul_low(fp, newM + 1))
    residual = w.flint.fmpz_poly([0])
    for j in range(newD + 1):
        Aj = w.flint.fmpz_poly([product.get((i, j), 0) for i in range(newL + 1)])
        residual += Aj.mul_low(powers[j], newM + 1)
    w.check(not residual, 'every certified formal coefficient vanishes')
    return {
        'factor_count': d,
        'sign': sign,
        'L': newL,
        'M': newM,
        'D': newD,
        'source_precision': data['precision'],
        'primitive': primitive,
        'image_content': str(image_content),
        'content': str(fullg),
        'order': certified,
        'U': str(U),
        'gain': str(gain),
        'bound': str(bound),
        'source_polynomial': [[i, j, str(v)] for (i, j), v in sorted(product.items())],
    }


def case(name, f, L, M, D, B, p=3, e=1, bank=None):
    data = w.setup(f, L, M, D, B, p, e)
    ss = w.fresh(data)
    picks = w.choose(ss)
    if all(picks):
        chosen = min(picks, key=lambda s: Q(s['gain']))
    else:
        chosen = max(ss, key=lambda s: Q(s['gain']))
    base_ball, _ = ball_order(
        chosen['primitive'], data['source_alpha'], data['precision']
    )
    w.check(
        base_ball == chosen['order'], 'tested base already has its exact uniform order'
    )
    products = []
    for d in [2, 3, 4, 6]:
        pair = [construct(chosen, data, d, sign) for sign in [1, -1]]
        common = w.flint.fmpz_poly(pair[0]['primitive']).gcd(
            w.flint.fmpz_poly(pair[1]['primitive'])
        )
        original = w.flint.fmpz_poly(chosen['primitive'])
        w.check(
            common == original or common == -original,
            'signed pair retains exactly the original polynomial roots',
        )
        if bank is not None:
            for s in pair:
                val = w.value(s['primitive'], bank)
                w.check(
                    val % 2 ** s['order'] == 0,
                    'control keeps original bank divisibility',
                )
                if val:
                    w.check(Q(s['gain']) <= 1, 'nonzero actual-bank product ceiling')
        products.extend(pair)
    print(
        name,
        L,
        M,
        'base bits',
        round(w.lg(chosen['gain']), 3),
        'products',
        [(s['factor_count'], s['sign'], round(w.lg(s['gain']), 3)) for s in products],
        flush=True,
    )
    return {
        'name': name,
        'base_L': L,
        'base_M': M,
        'base_D': D,
        'B': B,
        'p': p,
        'e': e,
        'bank': bank,
        'source': data['f'],
        'base': chosen,
        'base_ball_order': base_ball,
        'products': products,
    }


def main():
    out = {'cases': []}
    for name, M in [('tm', 27), ('shallow', 27), ('tm', 34), ('shallow', 44)]:
        out['cases'].append(case(name, w.c.word(4096, name), (M + 5) // 3, M, 3, 1024))
    f, _ = w.a.critical_word(256)
    for M in [27, 60]:
        out['cases'].append(case('critical', f, (M + 5) // 3, M, 3, 1024))
    for p, e, x0 in [(3, 1, 6), (3, 1, 27), (3, -1, 17), (5, 1, 7)]:
        bank = (p - 2) * x0 + e
        out['cases'].append(
            case('control', w.n.orbit_f(x0, p, e, 4096), 10, 27, 3, bank, p, e, bank)
        )
    out['checks'] = w.CHECKS
    (HERE / 'factorial_lift.json').write_text(json.dumps(out, indent=1) + '\n')
    print('PASS', w.CHECKS, flush=True)


if __name__ == '__main__':
    main()
