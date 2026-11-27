"""Exact bounded endpoint selection from two full-prefix anchor rows."""

import math
from fractions import Fraction as F
from flint import fmpz
from util.projective_envelope import basis, norm, ev, ck
from util.wide_contact import integer_bill
from util.exact_offset import native_data
from util.full_conductor import unit_hankel, poly_product


def egcd(a, b):
    aa, bb = (abs(a), abs(b))
    x0, x1, y0, y1 = (1, 0, 0, 1)
    while bb:
        q, aa, bb = (aa // bb, bb, aa % bb)
        x0, x1 = (x1, x0 - q * x1)
        y0, y1 = (y1, y0 - q * y1)
    return (aa, x0 * (1 if a >= 0 else -1), y0 * (1 if b >= 0 else -1))


def rows(data, m, i):
    a, o, f = (data['a'], data['o'], data['f'])
    D = a ** o[m]
    j = m - 1 - i
    A = [F(0)] * (m - 1)
    A[0] = D
    A[j] = -(a ** o[i + 1])
    prod = poly_product(A, f[:m])
    P = prod[: m - 1]
    ck(
        prod[m - 1] == 0 and all((v.denominator == 1 for v in A + P)),
        'integer last-row exact contact',
    )
    ck(
        data['source'] * ev(A) + ev(P) == 2**m * (data['x'][m] - data['x'][i + 1]),
        'full raw endpoint',
    )
    return A + P


def projected_minimum(Q, alpha0, alphastep, g, n, m):
    ck(
        F(alpha0).denominator == F(alphastep).denominator == 1,
        'original integer affine grid',
    )
    alpha0, alphastep = (int(alpha0), int(alphastep))
    oddg = g // (g & -g)
    divisors = [1]
    for p, e in fmpz(oddg).factor():
        p, e = (int(p), int(e))
        divisors = [d * p**k for d in divisors for k in range(e + 1)]
    weights = [n * 2**j for j in range(m // 2 + 1)] + [2**j for j in range(m // 2 + 1)]
    roots = {F(-alpha0 * q - g * r, alphastep * q) for q, r in zip(*Q) if alphastep * q}
    if not roots:
        roots = {F(0)}
    cand = set()
    for h in divisors:
        gg = math.gcd(alphastep, h)
        if alpha0 % gg:
            continue
        period = h // gg
        residue = (
            -alpha0 // gg * pow(alphastep // gg, -1, period) % period
            if period > 1
            else 0
        )
        for root in roots:
            k = residue + period * ((root - residue) // period)
            cand.update([k, k + period])

    def value(k):
        alpha = alpha0 + k * alphastep
        row = [alpha * q + g * r for q, r in zip(*Q)]
        W = sum((w * abs(q) for w, q in zip(weights, row)))
        return W / F(math.gcd(alpha, oddg) * 2**m * (g & -g))

    ratio, k = min(((value(k), k) for k in cand))
    alpha = alpha0 + k * alphastep
    row = [alpha * q + g * r for q, r in zip(*Q)]
    result = integer_bill(n, row[: m // 2 + 1], row[m // 2 + 1 :])
    ck(
        F(result['paid_to_divisor']) == ratio,
        'full congruence-priced projected minimum',
    )
    return (result, k, len(cand))


def fixed_case(data, m, anchors, Q=None):
    n, a, o, x = (data['source'], data['a'], data['o'], data['x'])
    d = m // 2
    T = 2**m
    i, j = anchors
    R, S = (rows(data, m, i), rows(data, m, j))
    z1, z2 = (x[m] - x[i + 1], x[m] - x[j + 1])
    g, c1, c2 = egcd(z1, z2)
    if not g:
        return None
    ck(g <= abs(x[i + 1] - x[j + 1]), 'bounded fixed-anchor image')
    v = [c1 * r + c2 * s for r, s in zip(R, S)]
    step = [z2 // g * r - z1 // g * s for r, s in zip(R, S)]
    roots = {F(-v0, s0) for v0, s0 in zip(v, step) if s0}
    cand = {0}
    for q in roots:
        cand.update([q.numerator // q.denominator, q.numerator // q.denominator + 1])
    weights = [n * 2**k for k in range(m - 1)] + [2**k for k in range(m - 1)]
    W, k = min(
        (
            (sum((w * abs(v0 + t * s0) for w, v0, s0 in zip(weights, v, step))), t)
            for t in cand
        )
    )
    base_c1, base_c2 = (c1, c2)
    alpha0, alphastep = (ev(v[: m - 1]), ev(step[: m - 1]))
    c1 += k * (z2 // g)
    c2 -= k * (z1 // g)
    v = [c1 * r + c2 * s for r, s in zip(R, S)]
    C = c1 + c2
    A, P = (v[: m - 1], v[m - 1 :])
    bill = integer_bill(n, A, P)
    ck(n * ev(A) + ev(P) == T * g, 'bounded endpoint solve')
    lower = F(n * a ** o[m] * abs(C), T * g)
    ck(
        F(bill['paid_to_divisor']) >= F(bill['paid_to_value']) >= lower,
        'constant head paid lower bound',
    )
    if C == 0:
        shift = m - 1 - max(anchors)
        ck(
            all((v0 == 0 for v0 in A[:shift] + P[:shift])),
            'whole polynomial common shift',
        )
        ck(
            bill['K'] <= max(anchors) + 1 + (g & -g).bit_length() - 1,
            'primitive shift refunds long precision',
        )
    rec = dict(
        source=n,
        map=[data['a'], data['b']],
        m=m,
        anchors=list(anchors),
        g=g,
        coeff=[c1, c2],
        sum_coeff=C,
        raw_price=str(W),
        lower=str(lower),
        primitive=bill,
    )
    if Q is not None:
        u = F(ev(A), g)
        row = [u * r + s for r, s in zip(*Q)]
        bp = integer_bill(n, row[: d + 1], row[d + 1 :])
        ck(
            bp['pair'] == bill['pair'] and bp['K'] == bill['K'],
            'complete projected bank pair',
        )
        rec['balanced_primitive'] = bp
        exact, kk, trials = projected_minimum(Q, alpha0, alphastep, g, n, m)
        rec['balanced_exact'] = exact
        rec['balanced_coeff'] = [base_c1 + kk * (z2 // g), base_c2 - kk * (z1 // g)]
        rec['balanced_trials'] = trials
        ck(
            F(exact['paid_to_divisor']) <= F(bp['paid_to_divisor']),
            'projected optimum improves raw-optimal projection',
        )
    return rec


def run():
    fixed = []
    adaptive = []
    for n, a, b in [
        (27, 3, 1),
        (871, 3, 1),
        (63728127, 3, 1),
        (5, 3, -1),
        (17, 3, -1),
        (13, 5, 1),
        (17, 5, 1),
    ]:
        data = native_data(n, a, b, 100)
        early = [i for i in range(1, 12) if data['e'][i]]
        pair = next(
            (
                (i, j)
                for h, i in enumerate(early)
                for j in early[h + 1 :]
                if data['x'][i + 1] != data['x'][j + 1]
            ),
            None,
        )
        if pair is None:
            continue
        for m in range(max(pair) + 3, 97):
            if not data['e'][m - 1]:
                continue
            r = fixed_case(data, m, pair)
            if r:
                fixed.append(r)
        for d in [8, 16, 24, 32, 40, 48]:
            m = 2 * d
            if not unit_hankel(data['x'], d) or not data['e'][m - 1]:
                continue
            Q = basis(data, d)
            late = [i for i in range(d - 1, m - 1) if data['e'][i]]
            cases = []
            for at, i in enumerate(late):
                for j in late[at + 1 :]:
                    if data['x'][i + 1] == data['x'][j + 1]:
                        continue
                    r = fixed_case(data, m, (i, j), Q)
                    if r:
                        cases.append(r)
            if not cases:
                continue
            best = min(cases, key=lambda z: F(z['balanced_exact']['paid_to_divisor']))
            best['pairs_tested'] = len(cases)
            adaptive.append(best)
    out = dict(fixed=fixed, adaptive=adaptive)
    return out
