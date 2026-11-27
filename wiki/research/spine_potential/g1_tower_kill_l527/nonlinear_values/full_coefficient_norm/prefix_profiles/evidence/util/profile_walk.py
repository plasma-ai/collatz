"""Prefix-only paid residue profiles and exact full-polynomial transport.

Only f_0,...,f_M are passed into the coefficient construction. The original
word rule certifies alpha modulo 2^(M+E_M+1). No later coefficient or value
is read for a profile, even when the complete test word is available.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
from . import renewal as old

a, n, c, b, flint = old.a, old.n, old.c, old.b, old.flint
CHECKS = 0


def check(ok, msg):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise AssertionError(msg)


def value(poly, x):
    return sum(v * x**j for j, v in enumerate(poly))


def source(f, M, p=3, e=1):
    prefix = {j: v for j, v in f.items() if j <= M}
    mass = 1 + sum(prefix.values())
    check(mass > 0 and mass.bit_count() == 1, 'literal word coefficient rule')
    E = mass.bit_length() - 1
    precision = M + E + 1
    mod = 2**precision
    alpha = (
        -e * sum(v * pow(2 * pow(p, -1, mod), j, mod) for j, v in prefix.items()) % mod
    )
    return prefix, precision, alpha


def setup(f, L, M, D, B, p=3, e=1):
    prefix, precision, alpha = source(f, M, p, e)
    data = a.setup(prefix, L, M, D, p, e)
    data['precision'], data['source_alpha'], data['trial_bank'] = precision, alpha, B
    weights = [
        B ** (j // (L + 1) + 1) if j < D * (L + 1) else 1
        for j in range((D + 1) * (L + 1))
    ]
    ext = data['extmap'].tolist()
    data['priced_map'] = flint.fmpz_mat(
        [[int(x) * weights[j] for j, x in enumerate(row)] for row in ext]
    )
    return data


def describe(vector, data, origin='fresh'):
    rational = [Q(str(x)) for x in vector]
    den = math.lcm(*(x.denominator for x in rational))
    vi = [int(x * den) for x in rational]
    vv = flint.fmpz_mat([vi])
    check(
        not any(x for row in (vv * data['eq']).tolist() for x in row),
        'every original contact equation',
    )
    coeff = list(map(int, (vv * data['E']).tolist()[0]))
    if not any(coeff):
        return None
    content = math.gcd(*coeff)
    z = [x // content for x in coeff]
    mod = 2 ** data['precision']
    val = sum(x * pow(data['source_alpha'], i, mod) for i, x in enumerate(z)) % mod
    order = c.v2(val) if val else data['precision']
    U = sum(abs(int(x)) for x in (vv * data['priced_map']).tolist()[0])
    Bcoeff = list(map(int, (vv * data['Bmap']).tolist()[0]))
    gain = Q(2**order * content, U)
    guards = [value(z, x) % 3 for x in range(3)]
    check(abs(value(coeff, data['trial_bank'])) <= U, 'graded coefficient upper bound')
    return {
        'lift': vi,
        'B_coefficients': Bcoeff,
        'polynomial': coeff,
        'primitive': z,
        'content': content,
        'order': order,
        'order_lower_bound': not bool(val),
        'source_precision': data['precision'],
        'U': str(U),
        'gain': str(gain),
        'guards': guards,
        'origin': origin,
    }


def fresh(data):
    ext = data['K'] * data['priced_map']
    red, U = ext.lll(transform=True)
    check(U * ext == red and abs(int(U.det())) == 1, 'exact weighted reduction')
    vectors = (U * data['K']).tolist()
    return [row for v in vectors if (row := describe(v, data)) is not None]


def choose(rows):
    result = []
    for r in range(3):
        choices = [s for s in rows if s['guards'][r]]
        result.append(max(choices, key=lambda s: Q(s['gain']), default=None))
    return result


def weight_norm(vector, data):
    return sum(
        abs(Q(str(x)))
        for x in (a.qrow(vector) * flint.fmpq_mat(data['priced_map'])).tolist()[0]
    )


def correction(olddata, newdata):
    L, D, M = newdata['L'], newdata['D'], newdata['M']
    fp = flint.fmpz_poly([newdata['f'].get(j, 0) for j in range(M + 1)])
    powers = [flint.fmpz_poly([1])]
    for _ in range(D):
        powers.append(powers[-1].mul_low(fp, M + 1))
    ell = [int(powers[k][M - i]) for k in range(1, D + 1) for i in range(L + 1)]
    fiber = b.integer_kernel(olddata['K'] * olddata['E']) * olddata['K']
    if not fiber.nrows():
        return ell, None
    red, U = (fiber * olddata['priced_map']).lll(transform=True)
    fiber = U * fiber
    vals = fiber * flint.fmpz_mat([[x] for x in ell])
    choices = [
        (Q(sum(abs(int(x)) for x in row), abs(int(vals[i, 0]))), i)
        for i, row in enumerate(red.tolist())
        if vals[i, 0]
    ]
    if not choices:
        return ell, None
    _, i = min(choices)
    h = [Q(int(x), int(vals[i, 0])) for x in fiber.tolist()[i]]
    check(sum(x * y for x, y in zip(h, ell)) == 1, 'unit residual')
    check(
        not any(x for x in (a.qrow(h) * flint.fmpq_mat(olddata['E'])).tolist()[0]),
        'zero full polynomial image',
    )
    return ell, h


def transport(s, oldL, olddata, newdata, ell, h):
    L, D = newdata['L'], newdata['D']
    vector = [Q(x) for x in s['lift']]
    if L > oldL:
        vector = [
            x
            for k in range(D)
            for x in vector[k * (oldL + 1) : (k + 1) * (oldL + 1)] + [Q(0)] * (L - oldL)
        ]
    residual = sum(x * y for x, y in zip(vector, ell))
    if residual and h is None:
        return None
    updated = vector if not residual else [x - residual * y for x, y in zip(vector, h)]
    t = describe(updated, newdata, 'transport')
    check(
        t is not None and t['primitive'] == s['primitive'],
        'entire primitive polynomial preserved',
    )
    w0 = Q(s['U']) / s['content']
    w1 = Q(t['U']) / t['content']
    cost = w1 / w0
    credit = t['order'] - s['order']
    check(credit >= 0, 'compatible prefix valuation certificates')
    check(
        Q(t['gain']) / Q(s['gain']) == Q(2**credit) / cost,
        'exact primitive paid transport law',
    )
    t['transport_cost'] = str(cost)
    t['order_credit'] = credit
    t['old_gain'] = s['gain']
    t['residual'] = str(residual)
    return t


def lg(x):
    x = Q(x)
    return math.log2(x.numerator) - math.log2(x.denominator)


def walk(name, B=1024, end=94):
    f = c.word(4096, name)
    D, M, L = 3, 27, 10
    data = setup(f, L, M, D, B)
    picks = choose(fresh(data))
    check(all(picks), 'initial three profiles')
    rows = [{'M': M, 'L': L, 'source_precision': data['precision'], 'profiles': picks}]
    for M in range(28, end + 1):
        nextL = (M + 5) // 3
        olddata = data if nextL == L else setup(f, nextL, M - 1, D, B)
        newdata = setup(f, nextL, M, D, B)
        check(
            newdata['source_alpha'] % 2 ** data['precision'] == data['source_alpha'],
            'nested source residues',
        )
        ell, h = correction(olddata, newdata)
        carried = [
            t
            for s in picks
            if (t := transport(s, L, olddata, newdata, ell, h)) is not None
        ]
        newrows = fresh(newdata)
        picks = choose([*newrows, *carried])
        check(all(picks), 'all residue profiles covered')
        rows.append(
            {
                'M': M,
                'L': nextL,
                'source_precision': newdata['precision'],
                'profiles': picks,
                'transported': carried,
                'fresh': newrows,
            }
        )
        print(
            name,
            B,
            M,
            nextL,
            newdata['precision'],
            [round(lg(s['gain']), 3) for s in picks],
            [s['origin'] for s in picks],
            flush=True,
        )
        L, data = nextL, newdata
    return {'name': name, 'trial_bank': B, 'D': D, 'rows': rows}


def controls():
    out = []
    for p, e, x0 in [
        (3, 1, 1),
        (3, 1, 6),
        (3, 1, 27),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 7),
        (5, -1, 1),
    ]:
        bank = (p - 2) * x0 + e
        f = n.orbit_f(x0, p, e, 4096)
        data = setup(f, 10, 27, 3, bank, p, e)
        rows = fresh(data)
        picks = choose(rows)
        actual = bank % 3
        for s in rows:
            val = value(s['primitive'], bank)
            check(val % 2 ** s['order'] == 0, 'control prefix divisibility')
            if s['guards'][actual]:
                check(val != 0 and Q(s['gain']) <= 1, 'one-residue actual-bank ceiling')
        if all(picks):
            check(Q(picks[actual]['gain']) <= 1, 'bottleneck at actual residue')
        out.append(
            {
                'p': p,
                'e': e,
                'x0': x0,
                'bank': bank,
                'actual_residue': actual,
                'profiles': picks,
                'L': 10,
                'M': 27,
                'D': 3,
            }
        )
    return out


def main():
    out = {'walks': [], 'controls': controls()}
    for name in ['tm', 'shallow']:
        out['walks'].append(walk(name))
        out['checks'] = CHECKS
        (HERE / 'profile_walk.json').write_text(json.dumps(out, indent=1) + '\n')
    print('PASS', CHECKS, flush=True)


if __name__ == '__main__':
    main()
