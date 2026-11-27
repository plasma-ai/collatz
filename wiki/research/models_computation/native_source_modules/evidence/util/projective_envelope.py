"""Exact source envelope and transition first tests; author finite evidence."""

import math
from fractions import Fraction as F
from util.exact_offset import native_data, bounded_offset_control
from util.full_conductor import unit_hankel, poly_product
from util.checks import require
from flint import fmpq, fmpq_mat


def ck(condition, message):
    require(message, condition)


def ev(v):
    return sum((q * 2**j for j, q in enumerate(v)))


def norm(v):
    return sum((abs(q) * 2**j for j, q in enumerate(v)))


def basis(data, d):
    n, f, y = (data['source'], data['f'], data['y'])
    m = 2 * d
    mat = [[f[k - j] for j in range(d + 1)] for k in range(d + 1, m)]
    mat += [[F(2**j) for j in range(d + 1)], [y[m - j] for j in range(d + 1)]]
    inv = fmpq_mat(
        [[fmpq(q.numerator, q.denominator) for q in row] for row in mat]
    ).inv()
    out = []
    for col in [d - 1, d]:
        A = [F(str(inv[j, col])) for j in range(d + 1)]
        prod = poly_product(A, f[:m])
        ck(all((prod[k] == 0 for k in range(d + 1, m))), 'contact')
        out.append(A + prod[: d + 1])
    return out


def directions(Q, d):
    out = {}
    for i, (x, y) in enumerate(zip(*Q)):
        if not (x or y):
            continue
        row = [y * p - x * q for p, q in zip(*Q)]
        D = math.lcm(*(v.denominator for v in row))
        v = [int(x * D) for x in row]
        g = math.gcd(*v)
        v = [x // g for x in v]
        if next((x for x in v if x)) < 0:
            v = [-x for x in v]
        key = tuple(v)
        if key in out:
            out[key]['zeros'].append(i)
            continue
        A, P = (v[: d + 1], v[d + 1 :])
        a, b = (ev(A), ev(P))
        H, J = (norm(A), norm(P))
        out[key] = dict(
            zeros=[i], A=A, P=P, a=a, b=b, H=H, J=J, derivative=H * b - J * a
        )
    return list(out.values())


def analyze(data, d, full=False):
    n = data['source']
    T = 4**d
    Q = basis(data, d)
    ds = directions(Q, d)
    candidates = [
        (F(n * r['H'] + r['J'], abs(n * r['a'] + r['b'])), i)
        for i, r in enumerate(ds)
        if n * r['a'] + r['b']
    ]
    rho, idx = min(candidates)
    r = ds[idx]
    roots = {-b / a for a, b in zip(*Q) if a}
    obj = lambda u: (
        n * norm([u * a + b for a, b in zip(Q[0][: d + 1], Q[1][: d + 1])])
        + norm([u * a + b for a, b in zip(Q[0][d + 1 :], Q[1][d + 1 :])])
    )
    nu, u = min(((obj(u), u) for u in roots))
    ck(nu == T * rho, 'projective envelope matches real inverse')
    weights = [n * 2**j for j in range(d + 1)] + [2**j for j in range(d + 1)]
    median_weights = [(F(-b, a), w * abs(a)) for a, b, w in zip(*Q, weights) if a]
    total = sum((w for root, w in median_weights))
    ck(
        2 * sum((w for root, w in median_weights if root < u)) <= total
        and 2 * sum((w for root, w in median_weights if root > u)) <= total,
        'exact weighted median optimality',
    )
    z = n * r['a'] + r['b']
    sgn = 1 if z > 0 else -1
    a0, b0, H, J = (sgn * r['a'], sgn * r['b'], r['H'], r['J'])
    negA = F(H - a0, 2)
    negP = F(J - b0, 2)
    ck(rho - 1 == 2 * F(n * negA + negP, abs(z)), 'negative mass bill')
    lifted = []
    for k in [0, 1, 2, 16, 256]:
        source = n + k * T
        v, j = min(
            (
                (F(source * q['H'] + q['J'], abs(source * q['a'] + q['b'])), j)
                for j, q in enumerate(ds)
                if source * q['a'] + q['b']
            )
        )
        lifted.append(dict(k=k, ratio=str(v), index=j))
    sample_sources = sorted({1, n, n + T, n + 16 * T, n + 256 * T})
    envelope = [
        min(
            (
                F(z * q['H'] + q['J'], abs(z * q['a'] + q['b']))
                for q in ds
                if z * q['a'] + q['b']
            )
        )
        for z in sample_sources
    ]
    ck(
        all(
            (
                envelope[j] >= min(envelope[i], envelope[k])
                for i in range(len(envelope))
                for j in range(i + 1, len(envelope))
                for k in range(j + 1, len(envelope))
            )
        ),
        'source envelope has interval superlevel sets',
    )
    t = [2**j * data['y'][j] for j in range(T.bit_length())]
    out = dict(
        source=n,
        d=d,
        rho=str(rho),
        real_u=str(u),
        chosen=idx,
        directions=len(ds),
        zeros=r['zeros'],
        rho_approx=float(rho),
        normalized_source_image=str(F(u, T)),
        neg_head_fraction=str(F(n * negA, abs(z))),
        neg_tail_fraction=str(F(negP, abs(z))),
        derivative_sign=(H * b0 - J * a0 > 0) - (H * b0 - J * a0 < 0),
        rising=all(
            (F(b['ratio']) >= F(a['ratio']) for a, b in zip(lifted, lifted[1:]))
        ),
        falling=all(
            (F(b['ratio']) <= F(a['ratio']) for a, b in zip(lifted, lifted[1:]))
        ),
        moving_lifts=lifted,
        t_d=str(t[d]),
        t_M=str(t[2 * d]),
        selected=dict(
            a=str(a0),
            b=str(b0),
            H=str(H),
            J=str(J),
            A=[str(sgn * v) for v in r['A']],
            P=[str(sgn * v) for v in r['P']],
        ),
    )
    if full:
        out['all_directions'] = ds
    return out


def run():
    out = []
    for n, a, b, cap in [
        (27, 3, 1, 48),
        (871, 3, 1, 48),
        (63728127, 3, 1, 48),
        (5, 3, -1, 8),
        (17, 3, -1, 10),
        (13, 5, 1, 8),
        (17, 5, 1, 10),
    ]:
        data = native_data(n, a, b, 2 * cap)
        for d in range(2, cap + 1):
            if unit_hankel(data['x'], d):
                r = analyze(data, d, full=d <= 4)
                r['map'] = [a, b]
                out.append(r)
    data = bounded_offset_control(27, 8, 64, 32)
    for d in [8, 12, 16, 24, 32, 40]:
        if unit_hankel(data['x'], d):
            r = analyze(data, d)
            r['control'] = [27, 8, 64]
            out.append(r)
    return out
