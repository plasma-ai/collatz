"""Two-term full-prefix contact, endpoint refund and balanced projection."""

import math
from fractions import Fraction as F
from util.projective_envelope import basis, norm, ev, ck, directions
from util.exact_offset import native_data, bounded_offset_control
from util.full_conductor import unit_hankel, poly_product


def integer_bill(n, A, P):
    D = math.lcm(*(q.denominator for q in A + P))
    rawA = [int(D * q) for q in A]
    rawP = [int(D * q) for q in P]
    a, b = (ev(rawA), ev(rawP))
    h = math.gcd(a, b)
    V = n * a + b
    ck(V != 0, 'nonzero ordinary form')
    K = (abs(V // h) & -abs(V // h)).bit_length() - 1
    W = n * norm(rawA) + norm(rawP)
    return dict(
        D=str(D),
        content=str(h),
        pair=[str(a // h), str(b // h)],
        K=K,
        value=str(V // h),
        value_odd=str(abs(V // h) // 2**K),
        paid_to_divisor=str(F(W, h * 2**K)),
        paid_to_value=str(F(W, abs(V))),
    )


def one(data, d):
    n = data['source']
    m = 2 * d
    f = data['f']
    y = data['y']
    t = [2**j * q for j, q in enumerate(y)]
    i = next((i for i in range(1, m - 1) if f[i]))
    j = m - 1 - i
    lam = 2**j * f[m - 1] / f[i]
    A = [F(0)] * (m - 1)
    A[0] = 1
    A[j] = -f[m - 1] / f[i]
    prod = poly_product(A, f[:m])
    P = prod[: m - 1]
    ck(prod[m - 1] == 0, 'last high equation exactly killed')
    Z = n * ev(A) + ev(P)
    W = n * norm(A) + norm(P)
    ck(Z == t[m - 1] - lam * t[i], 'full original endpoint')
    abs_t = [F(n)]
    for k in range(m):
        abs_t.append(abs_t[-1] + abs(f[k]) * 2**k)
    ck(W <= abs_t[m - 1] + abs(lam) * abs_t[i], 'signed two-term norm ceiling')
    if data['b'] == 1:
        ck(W <= t[m - 1] + lam * t[i], 'positive two-term norm ceiling')
    result = dict(
        source=n,
        map=[data['a'], data['b']],
        d=d,
        m=m,
        i=i,
        j=j,
        lam=str(lam),
        Z=str(Z),
        W=str(W),
        positive=Z > 0,
        near_floor=str(F(W, abs(Z))) if Z else None,
    )
    if not Z:
        return result
    result['primitive'] = integer_bill(n, A, P)
    if data['a'] == 3 and data['b'] == 1 and f[m - 1]:
        diff = data['x'][m] - data['x'][i + 1]
        rawalpha = 3 ** data['o'][m] - 2**j * 3 ** data['o'][i + 1]
        h = math.gcd(rawalpha, diff)
        v2diff = (abs(diff) & -abs(diff)).bit_length() - 1
        ck(result['primitive']['K'] == m + v2diff, 'full conductor after content')
        ck(
            F(result['primitive']['value_odd']) == F(abs(diff) // 2**v2diff, h),
            'endpoint odd refund',
        )
        result['endpoint_difference'] = str(diff)
        result['safe_content'] = str(h)
    if not unit_hankel(data['x'], d):
        return result
    Q = basis(data, d)
    u = 4**d * ev(A) / Z
    row = [u * a + b for a, b in zip(*Q)]
    projected = n * norm(row[: d + 1]) + norm(row[d + 1 :])
    ck(
        n * ev(row[: d + 1]) + ev(row[d + 1 :]) == 4**d,
        'projected complete source value',
    )
    ck(ev(row[: d + 1]) == u, 'projected head')
    source_poly = [4**d * x / Z for x in A + P]
    projected_bill = integer_bill(n, row[: d + 1], row[d + 1 :])
    source_bill = integer_bill(n, [4**d * x / Z for x in A], [4**d * x / Z for x in P])
    ck(
        projected_bill['pair'] == source_bill['pair']
        and projected_bill['K'] == source_bill['K'],
        'same complete primitive original pair and actual conductor',
    )
    ds = directions(Q, d)
    head_rows = [q for q in ds if any((k <= d for k in q['zeros']))]
    kappa = min(
        (
            F(
                sum((abs(q['A'][j]) * 2**j * abs_t[d + 1 - j] for j in range(d + 1))),
                abs(n * q['a'] + q['b']),
            )
            for q in head_rows
            if n * q['a'] + q['b']
        )
    )
    rho = min(
        (
            F(n * q['H'] + q['J'], abs(n * q['a'] + q['b']))
            for q in ds
            if n * q['a'] + q['b']
        )
    )
    ck(kappa >= rho >= 1, 'head-only triangle construction is an upper')
    roots = sorted({-a / b for a, b in zip(Q[1][: d + 1], Q[0][: d + 1]) if b})
    vals = (
        roots
        + [roots[0] - 1, roots[-1] + 1]
        + [(a + b) / 2 for a, b in zip(roots, roots[1:])]
    )
    pos = [
        sum((u * q + r > 0 for q, r in zip(Q[0][: d + 1], Q[1][: d + 1]))) for u in vals
    ]
    result.update(
        projected_ratio=str(projected / 4**d),
        projection_inflation=str(projected * abs(Z) / (4**d * W)),
        balanced_min=str(rho),
        head_triangle_min=str(kappa),
        min_positive_head_terms=min(pos),
        normalized_u=str(u / 4**d),
        projected_primitive=projected_bill,
    )
    return result


def run():
    out = []
    for n, a, b, cap in [
        (27, 3, 1, 48),
        (871, 3, 1, 48),
        (63728127, 3, 1, 48),
        (5, 3, -1, 9),
        (17, 3, -1, 10),
        (13, 5, 1, 9),
        (17, 5, 1, 10),
    ]:
        data = native_data(n, a, b, 2 * cap)
        for d in range(2, cap + 1):
            if not unit_hankel(data['x'], d):
                continue
            r = one(data, d)
            out.append(r)
    return out
