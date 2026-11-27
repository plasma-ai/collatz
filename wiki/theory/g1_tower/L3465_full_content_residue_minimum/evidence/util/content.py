"""Exact retained checks; all obligations remain active under python -O."""

import math
from fractions import Fraction as F
import reset_common as bl
from reset_common import qm, ex, ck
import prime as pc


def local_minimum(basis, metric, constant, modulus, p):
    u, v = ex.gauss(basis, metric)

    def residue(w):
        z = constant(w)
        ck(z % modulus == 0, 'content_cosets: exact obligation 19')
        return z // modulus % p

    good = lambda w: w[1] != 0 and residue(w) != 0
    ck(residue(u) or residue(v), 'content_cosets: exact obligation 22')
    candidates = [
        u,
        v,
        [v[i] + u[i] for i in range(2)],
        [v[i] - u[i] for i in range(2)],
    ]
    eligible = [w for w in candidates if good(w)]
    ck(eligible, 'content_cosets: exact obligation 25')
    selected = min(eligible, key=lambda w: metric(w, w))
    aa = F(metric(u, u))
    bb = F(metric(v, v))
    ab = F(metric(u, v))
    h = bb - ab * ab / aa
    ck(0 < aa <= bb and 2 * abs(ab) <= aa, 'content_cosets: exact obligation 29')
    if good(u):
        ck(metric(selected, selected) == aa, 'content_cosets: exact obligation 31')
    else:
        ck(not good([2 * u[0], 2 * u[1]]), 'content_cosets: exact obligation 33')
        ck(
            metric(selected, selected) <= h + aa < 4 * h,
            'content_cosets: exact obligation 34',
        )
    return (selected, [u, v])


def optimize(e, f, metric, a, b0, c, p):
    ck(a % p and b0 % p == 0, 'content_cosets: exact obligation 39')
    power = c
    C = 0
    while power % p == 0:
        power //= p
        C += 1
    ck(power == 1 and C > 0, 'content_cosets: exact obligation 43')
    const = lambda v: a * v[0] + b0 * v[1]
    layers = []
    for h in range(C):
        mh = p**h
        k = -const([f, 1]) * pow(a * 2**e, -1, mh) % mh
        basis = [[mh * 2**e, 0], [f + k * 2**e, 1]]
        v, reduced = local_minimum(basis, metric, const, mh, p)
        ck((v[0] - f * v[1]) % 2**e == 0, 'content_cosets: exact obligation 51')
        ck(
            const(v) % mh == 0 and const(v) // mh % p != 0,
            'content_cosets: exact obligation 52',
        )
        g = math.gcd(const(v), c * v[1])
        ck(ex.oddpart(g) == mh, 'content_cosets: exact obligation 54')
        squared = metric(v, v) / mh**2
        layers.append(
            dict(h=h, v=v, normalized_square=squared, gauss_basis=reduced, content=g)
        )
    best = min(layers, key=lambda x: x['normalized_square'])
    return (best, layers)


def inspect(q, label, M=None, known_f=None):
    print('start full-content', label, flush=True)
    e = q.common_precision
    p = q.xden
    a, b0, c = q.bank_map
    f = (
        known_f
        if known_f is not None
        else sum((z * pow(2, j, 2**e) * pow(p, -j, 2**e) for j, z in enumerate(q.phi)))
        % 2**e
    )
    best, layers = optimize(e, f, q.metric, a, b0, c, p)
    simple, _, simple_sq = pc.minimum([[2**e, 0], [f, 1]], q.metric, c, (a, b0))
    simple_g = math.gcd(a * simple[0] + b0 * simple[1], c * simple[1])
    simple_normalized = simple_sq / ex.oddpart(simple_g) ** 2
    ck(
        best['normalized_square'] <= simple_normalized,
        'content_cosets: exact obligation 70',
    )
    v = best['v']
    t = None if known_f is None else ex.v2(v[0] - known_f * v[1])
    rec = qm.bank_certificate(q, v, label, M, precision=t)
    ck(
        rec['root_free'] and rec['content_before_clearing'] == best['content'],
        'content_cosets: exact obligation 74',
    )
    if M is not None:
        ck(rec['gain_ratio'] <= M, 'content_cosets: exact obligation 76')
    rec.update(
        selected_layer=best['h'],
        layer_count=len(layers),
        optimal_normalized_square=best['normalized_square'],
        simpler_normalized_square=simple_normalized,
        layers=layers,
    )
    print(
        'full-content',
        label,
        'layers',
        len(layers),
        'best h',
        best['h'],
        'Euclidean improvement bits',
        bl.log(simple_normalized / best['normalized_square']) / 2,
        'paid bits',
        rec['gain'],
        flush=True,
    )
    return rec


def small_check():
    checks = 0
    records = []
    for e in range(1, 5):
        for f in range(1, 2**e, 2):
            for C in range(1, 4):
                a, b0, c = (4, 3, 3**C)
                metric = lambda v, w: F(
                    2 * v[0] * w[0] + v[0] * w[1] + v[1] * w[0] + 7 * v[1] * w[1]
                )
                best, layers = optimize(e, f, metric, a, b0, c, 3)
                for A in range(-60, 61):
                    for B in range(-12, 13):
                        if B == 0 or (A - f * B) % 2**e:
                            continue
                        const = a * A + b0 * B
                        slope = c * B
                        g = math.gcd(const, slope)
                        if const and const // g % 3 and (slope // g % 3 == 0):
                            val = metric([A, B], [A, B]) / ex.oddpart(g) ** 2
                            ck(
                                val >= best['normalized_square'],
                                'content_cosets: exact obligation 102',
                            )
                            checks += 1
                records.append(dict(e=e, f=f, C=C, best=best))
    print('full-content algebra', checks, 'eligible comparisons', flush=True)
    return dict(checks=checks, records=records)
