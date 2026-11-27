"""Exact retained checks; all obligations remain active under python -O."""

import math
from fractions import Fraction as F
from reset_common import qm, ex, ck
import random


def good(v, modulus, linear=(1, 0)):
    return (linear[0] * v[0] + linear[1] * v[1]) % modulus != 0 and v[1] != 0


def minimum(basis, metric, modulus, linear=(1, 0)):
    u, v = ex.gauss(basis, metric)
    ck(math.gcd(ex.determinant(u, v), modulus) == 1, 'prime_coset: exact obligation 22')
    ck(math.gcd(math.gcd(*linear), modulus) == 1, 'prime_coset: exact obligation 23')
    aa = F(metric(u, u))
    bb = F(metric(v, v))
    ab = F(metric(u, v))
    ck(0 < aa <= bb and 2 * abs(ab) <= aa, 'prime_coset: exact obligation 25')
    h = bb - ab * ab / aa
    ck(h >= 3 * aa / 4, 'prime_coset: exact obligation 27')
    candidates = [
        u,
        v,
        [v[i] + u[i] for i in range(2)],
        [v[i] - u[i] for i in range(2)],
    ]
    eligible = [z for z in candidates if good(z, modulus, linear)]
    ck(eligible, 'prime_coset: exact obligation 30')
    chosen = min(eligible, key=lambda z: metric(z, z))
    sq = metric(chosen, chosen)
    if good(u, modulus, linear):
        ck(sq == aa, 'prime_coset: exact obligation 34')
    else:
        ck(
            not good([2 * u[0], 2 * u[1]], modulus, linear),
            'prime_coset: exact obligation 38',
        )
        ck(sq <= h + aa < 4 * h, 'prime_coset: exact obligation 39')
        ck(sq <= 2 * bb, 'prime_coset: exact obligation 40')
    return (chosen, [u, v], sq)


def algebra():
    example_metric = lambda v, w: F(
        v[0] * w[0] + 3 * v[0] * w[1] + 3 * v[1] * w[0] + 73 * v[1] * w[1], 16
    )
    chosen, example_basis, example_square = minimum(
        [[4, 0], [-3, 1]], example_metric, 3
    )
    ck(not any((good(v, 3) for v in example_basis)), 'prime_coset: exact obligation 47')
    ck(
        chosen in ([1, 1], [-7, 1]) and example_square == 5,
        'prime_coset: exact obligation 48',
    )
    rng = random.Random(3430)
    checks = 0
    branches = [0, 0]
    neighbor = 0
    for p in [3, 5, 7]:
        for k in range(180):
            modulus = p ** (1 + k % 3)
            linear = (2 ** rng.randrange(0, 8), p * rng.randrange(0, 20))
            e = rng.randrange(0, 10)
            f = rng.randrange(2**e)
            t = rng.randrange(-12, 13)
            s = rng.randrange(1, 30)
            z = rng.randrange(1, 30)
            metric = lambda v, w: (
                (s * v[0] + t * v[1]) * (s * w[0] + t * w[1]) + z * z * v[1] * w[1]
            )
            selected, basis, sq = minimum([[2**e, 0], [f, 1]], metric, modulus, linear)
            u, v = basis
            branches[int(not good(u, modulus, linear))] += 1
            neighbor += int(selected not in basis)
            for m in range(-6, 7):
                for n in range(-6, 7):
                    row = [m * u[i] + n * v[i] for i in range(2)]
                    if good(row, modulus, linear):
                        ck(metric(row, row) >= sq, 'prime_coset: exact obligation 66')
                        checks += 1
    print(
        'prime coset algebra',
        checks,
        'eligible comparisons; branches',
        branches,
        'neighbor selected',
        neighbor,
        flush=True,
    )
    return dict(
        checks=checks,
        branches=branches,
        neighbor_selected=neighbor,
        neighbor_example=dict(
            basis=example_basis,
            row=chosen,
            square=example_square,
            metric_numerator=[[1, 3], [3, 73]],
            metric_denominator=16,
        ),
    )


def inspect(q, label, M=None, known_f=None):
    e = q.common_precision
    p = q.xden
    f = (
        known_f
        if known_f is not None
        else sum((c * pow(2, j, 2**e) * pow(p, -j, 2**e) for j, c in enumerate(q.phi)))
        % 2**e
    )
    aa, bb, cc = q.bank_map
    strict, _, strictsq = minimum([[2**e, 0], [f, 1]], q.metric, p)
    v, basis, sq = minimum([[2**e, 0], [f, 1]], q.metric, cc, (aa, bb))
    ck((v[0] - f * v[1]) % 2**e == 0, 'prime_coset: exact obligation 81')
    ck(aa % p and bb % p == 0 and (cc % p == 0), 'prime_coset: exact obligation 82')
    constant = aa * v[0] + bb * v[1]
    slope = cc * v[1]
    ck(
        constant % cc and slope % cc == 0 and (slope != 0),
        'prime_coset: exact obligation 84',
    )
    g = math.gcd(constant, slope)
    ck(constant // g % p and slope // g % p == 0, 'prime_coset: exact obligation 86')
    ck(ex.oddpart(math.gcd(*v)) == 1, 'prime_coset: exact obligation 87')
    ck(sq <= strictsq, 'prime_coset: exact obligation 88')
    if known_f is None:
        rec = qm.bank_certificate(q, v, label, M)
    else:
        precision = ex.v2(v[0] - known_f * v[1])
        ck(precision is not None, 'prime_coset: exact obligation 93')
        rec = qm.bank_certificate(q, v, label, M, precision=precision)
        rec['gauss_exact_capture'] = [u[0] == known_f * u[1] for u in basis]
        ck(
            rec['gauss_exact_capture'] == [True, False],
            'prime_coset: exact obligation 96',
        )
    ck(rec['root_free'], 'prime_coset: exact obligation 97')
    if strict != v:
        precision = None if known_f is None else ex.v2(strict[0] - known_f * strict[1])
        other = qm.bank_certificate(
            q, strict, label + '_strict_mod_p', M, precision=precision
        )
        rec['strict_prime_certificate'] = {
            key: other[key]
            for key in [
                'v',
                'exact_row_precision_before_clearing',
                'rational_cost',
                'gain_ratio',
                'gain',
                'content_before_clearing',
                'primitive_bank',
                'root_free',
            ]
        }
    rec.update(
        prime=p,
        gauss_basis=basis,
        gauss_squared_norms=[q.metric(u, u) for u in basis],
        gauss_eligible=[good(u, cc, (aa, bb)) for u in basis],
        coset_squared_minimum=sq,
        selected_neighbor=v not in basis,
        strict_prime_coset_row=strict,
        strict_prime_squared_minimum=strictsq,
        prime_power_modulus=cc,
        bank_constant_functional=[aa, bb],
    )
    if M is not None:
        ck(rec['gain_ratio'] <= M, 'prime_coset: exact obligation 110')
    print(
        'coset',
        label,
        'e',
        e,
        'selected neighbor',
        rec['selected_neighbor'],
        'both eligible',
        rec['gauss_eligible'],
        'paid bits',
        round(rec['gain'], 6),
        flush=True,
    )
    return rec
