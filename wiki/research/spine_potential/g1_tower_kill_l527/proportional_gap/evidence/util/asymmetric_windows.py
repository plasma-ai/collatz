"""Exact asymmetric source forms, normal forms, and weighted integer outputs."""

from __future__ import annotations

import json
import math
import time

from flint import fmpq, fmpz, fmpz_mat

from util.core import bank
from util.field_descent import ONE, ZERO, inv, monomial, mul, power, project, v20


def require(condition, message):
    if not condition:
        raise ValueError(message)


def vp_int(n, p):
    n = abs(int(n))
    if not n:
        return 10**12
    if p == 2:
        return (n & -n).bit_length() - 1
    j = 0
    while n % p == 0:
        n //= p
        j += 1
    return j


def vp_field(x, p):
    return min((vp_int(c.p, p) - vp_int(c.q, p) for c in x if c), default=10**12)


def coords(x):
    return [fmpq(x[i]) for i in range(20)]


def primitive(xs):
    den = math.lcm(*(int(c.q) for x in xs for c in coords(x)))
    ints = [int(c * den) for x in xs for c in coords(x)]
    g = math.gcd(*ints)
    sc = fmpq(den, g)
    return ([x * sc for x in xs], sc)


def forms(h, m, delta, a=3, eta=1):
    require(
        h >= abs(delta) and m - abs(delta) >= 2 * h,
        'Exact obligation: h >= abs(delta) and m - abs(delta) >= 2 * h',
    )
    r = monomial(26, a)
    z = [monomial(295, a**11), monomial(275, a**10)]
    ms = [m - delta, m + delta]
    hs = [h + delta, h - delta]
    H = [ONE]
    for s in range(2):
        for K in range(ms[s] + 1, ms[s] + hs[s] + 1):
            node = mul(power(r, -K), inv(z[s]))
            nxt = [ZERO for _ in range(len(H) + 1)]
            for i, cf in enumerate(H):
                nxt[i] -= mul(node, cf)
                nxt[i + 1] += cf
            H = nxt
    av = [mul(cf, power(r, -i * (i + 1) // 2)) for i, cf in enumerate(H)]
    A = sum(av, ZERO)
    Bs = []
    for s in range(2):
        part = [ZERO]
        for j in range(ms[s] + 1):
            part.append(part[-1] + mul(power(r, j * (j - 1) // 2), power(z[s], j)))
        Bs.append(sum((mul(cf, part[ms[s] - i + 1]) for i, cf in enumerate(av)), ZERO))
    b = fmpq(a, 2) ** 10
    C = (Bs[0] - b * Bs[1] + b * A) * fmpq(eta, a**10)
    return (A, C, Bs, H)


def examine(h, m, delta, a=3):
    A, C, Bs, H = forms(h, m, delta, a)
    pp, sc = primitive([A, C])
    _, _, _, beta, D, _ = expected(h, m, delta)
    safe = fmpq(2) ** ((D + 19) // 20) * fmpq(a) ** (-beta)
    extra = safe / sc
    require(
        extra.q == 1 and math.gcd(int(extra), 2 * a) == 1,
        'Exact obligation: extra.q == 1 and math.gcd(int(extra), 2 * a) == 1',
    )
    k = m + h + 1
    rawV = 26 * (k * (k - 1) // 2 - 2 * h * k) + 275 * (k - 2 * h) - 200
    out = dict(
        h=h,
        m=m,
        delta=delta,
        a=a,
        aorders=[vp_field(x, a) for x in [A, *Bs, C]],
        min2=[v20(x) for x in [A, C]],
        scale_orders=[
            vp_int(sc.p, 2) - vp_int(sc.q, 2),
            vp_int(sc.p, a) - vp_int(sc.q, a),
        ],
        V20=rawV + 20 * (vp_int(sc.p, 2) - vp_int(sc.q, 2)),
        X=max((abs(int(c)) for x in pp for c in coords(x))).bit_length(),
        extra_odd=str(extra),
        extra_odd_bits=int(extra).bit_length(),
    )
    return out


def log2int(n):
    n = int(n)
    if n == 0:
        return float('-inf')
    bl = abs(n).bit_length()
    sh = max(bl - 50, 0)
    return math.log2(abs(n) >> sh) + sh


def covolume(h, m, a=3):
    from util.weighted_source import field_data

    fd = field_data(h, 2, m, a, 1)
    d = (52 * h * m + 26 * h * h + 596 * h + 78 + 19) // 20
    sc = fmpq(2) ** d * fmpq(a) ** (-h * (2 * h + 1))
    E = [3, 8, 11, 15, 16]
    ws = [1, 2, 2, 2, 2]
    rows = []
    for A, C in fd:
        A = A * sc
        require(
            all((c.q == 1 for c in coords(A))),
            'Exact obligation: all((c.q == 1 for c in coords(A)))',
        )
        for j in range(20):
            tA = mul(monomial(j), A)
            rows.append(
                [
                    int(project(mul(tA, monomial(e))) - w * project(tA))
                    for e, w in zip(E, ws)
                ]
            )
    M = fmpz_mat(rows)
    HH = M.hnf()
    image = abs(int(fmpz_mat([[HH[i, j] for j in range(5)] for i in range(5)]).det()))
    gram = int((M.transpose() * M).det())
    require(image and gram > 0, 'Exact obligation: image and gram > 0')
    logcov = log2int(gram) / 2 - log2int(image)
    return dict(
        h=h,
        m=m,
        a=a,
        logcovol=round(logcov, 6),
        image_bits=image.bit_length(),
        log_lambda55_lower=round(logcov / 55 - math.log2(60) / 2, 6),
        leading=5 * math.log2(a) * (2 * h * m - h * h),
    )


def expected(h, m, delta):
    L = m - 2 * h
    u = max(-delta, delta - 1)
    alpha = h * (2 * h + 1)
    b0 = alpha - (L - delta) * (L - delta + 21) // 2
    b1 = alpha - (L + delta) * (L + delta + 19) // 2
    if delta <= 0:
        b0 -= delta * (2 * delta - 1)
    if delta >= 1:
        b1 -= (delta - 1) * (2 * delta - 1)
    beta = alpha - L * (L + 21) // 2 - 10 - (u * (2 * L + 23) + 5 * u * u) // 2
    D = 52 * h * m + 26 * h * h + 596 * h + 20 * delta - 26 * delta * delta
    require(beta == min(b0 - 10, b1), 'Exact obligation: beta == min(b0 - 10, b1)')
    exponent = h * h + m * (m + 21) // 2 + 10 + (u * (2 * L + 21) + 3 * u * u) // 2
    return (alpha, b0, b1, beta, D, exponent)


def polymul(xs, ys):
    zz = [ZERO for _ in range(len(xs) + len(ys) - 1)]
    for i, x in enumerate(xs):
        for j, y in enumerate(ys):
            zz[i + j] += mul(x, y)
    return zz


def polyeval(xs, v):
    out = ZERO
    for c in xs[::-1]:
        out = mul(out, v) + c
    return out


def local_relation(h, m, d, a=3):
    require(
        min(d, d + 3) > -h and max(d, d + 3) < h,
        'Exact obligation: min(d, d + 3) > -h and max(d, d + 3) < h',
    )
    r = monomial(26, a)
    z = [monomial(295, a**11), monomial(275, a**10)]
    us = [mul(power(r, -(m - d - j)), inv(z[0])) for j in range(3)]
    vs = [mul(power(r, -(m + d + j + 1)), inv(z[1])) for j in range(3)]
    ws = [mul(power(r, -(m + h + 1)), inv(z[s])) for s in range(2)]
    em = polymul([-us[0], ONE], [-vs[2], ONE])
    ep = polymul([-ws[0], ONE], [-ws[1], ONE])
    rn = power(r, 2 * h)
    RR = em + [ZERO]
    for j in range(3):
        RR[j + 1] -= mul(rn, ep[j])
    U = []
    for j in range(4):
        pp = [ONE]
        for x in us[:j] + vs[j:]:
            pp = polymul(pp, [-x, ONE])
        U.append(pp)
    c0 = mul(polyeval(RR, us[0]), inv(polyeval(U[0], us[0])))
    c3 = mul(polyeval(RR, vs[2]), inv(polyeval(U[3], vs[2])))
    c1 = mul(
        polyeval(RR, us[1]) - mul(c0, polyeval(U[0], us[1])), inv(polyeval(U[1], us[1]))
    )
    c2 = -rn - c0 - c1 - c3
    cc = [c0, c1, c2, c3]
    require(c0 and c3, 'Exact obligation: c0 and c3')
    for j in range(4):
        require(
            sum((mul(cc[i], U[i][j]) for i in range(4)), ZERO) == RR[j],
            'Exact obligation: sum((mul(cc[i], U[i][j]) for i in range(4)), ZERO) == RR[j]',
        )
    fs = [forms(h, m, d + j, a) for j in range(4)]
    for k in [0, 1]:
        require(
            sum((mul(cc[j], fs[j][k]) for j in range(4)), ZERO) == ZERO,
            'Exact obligation: sum((mul(cc[j], fs[j][k]) for j in range(4)), ZERO) == ZERO',
        )
    for s in [0, 1]:
        require(
            sum((mul(cc[j], fs[j][2][s]) for j in range(4)), ZERO) == ZERO,
            'Exact obligation: sum((mul(cc[j], fs[j][2][s]) for j in range(4)), ZERO) == ZERO',
        )
    pp, sc = primitive(cc)
    rawbits = max((abs(int(x)) for c in pp for x in coords(c))).bit_length()
    scales = [primitive([f[0], f[1]])[1] for f in fs]
    cc1 = [c * scales[0] / scj for c, scj in zip(cc, scales)]
    pp1, ss = primitive(cc1)
    primbits = max((abs(int(x)) for c in pp1 for x in coords(c))).bit_length()
    return dict(
        h=h, m=m, d=d, a=a, raw_relation_bits=rawbits, primitive_relation_bits=primbits
    )


def normal_form(h, m, D, delta, a=3):
    r = monomial(26, a)
    z = [monomial(295, a**11), monomial(275, a**10)]
    U = [ONE]
    for s, ms in enumerate([m - delta, m + delta]):
        for K in range(ms + 1, m + D + 1):
            U = polymul(U, [-mul(power(r, -K), inv(z[s])), ONE])
    require(len(U) == 2 * D + 1, 'Exact obligation: len(U) == 2 * D + 1')
    em = polymul(
        [-mul(power(r, -m - D), inv(z[0])), ONE],
        [-mul(power(r, -m - D), inv(z[1])), ONE],
    )
    ep = polymul(
        [-mul(power(r, -m - h - 1), inv(z[0])), ONE],
        [-mul(power(r, -m - h - 1), inv(z[1])), ONE],
    )
    N = 2 * (h - D)
    for degree in range(len(U) - 1, 2, -1):
        j = degree - 3
        rp = power(r, N + j + 3)
        cf = -mul(U[degree], inv(rp))
        for i in range(3):
            U[j + i] -= mul(cf, em[i])
            U[j + i + 1] += mul(mul(cf, rp), ep[i])
        require(not U[degree], 'Exact obligation: not U[degree]')
    return U[:3]


def det3(vs):
    x, y, z = vs
    return (
        mul(x[0], mul(y[1], z[2]) - mul(y[2], z[1]))
        - mul(x[1], mul(y[0], z[2]) - mul(y[2], z[0]))
        + mul(x[2], mul(y[0], z[1]) - mul(y[1], z[0]))
    )


def check_normal(h, m, D=2, a=3):
    from util.weighted_source import field_data

    require(h > D and m - D >= 2 * h, 'Exact obligation: h > D and m - D >= 2 * h')
    ds = list(range(-D, D + 1))
    fd = field_data(h - D, 2, m + D, a, 1)
    ns = [normal_form(h, m, D, d, a) for d in ds]
    originals = [forms(h, m, d, a) for d in ds]
    for nf, (A, C, Bs, H) in zip(ns, originals):
        require(
            sum((mul(nf[i], fd[i][0]) for i in range(3)), ZERO) == A,
            'Exact obligation: sum((mul(nf[i], fd[i][0]) for i in range(3)), ZERO) == A',
        )
        require(
            sum((mul(nf[i], fd[i][1]) for i in range(3)), ZERO) == C,
            'Exact obligation: sum((mul(nf[i], fd[i][1]) for i in range(3)), ZERO) == C',
        )
    piv = det3(ns[:3])
    require(piv, 'Exact obligation: piv')
    relbits = []
    for j in range(3, len(ds)):
        v = [ns[0], ns[1], ns[2], ns[j]]
        cf = [(-1) ** i * det3(v[:i] + v[i + 1 :]) for i in range(4)]
        cf, scale = primitive(cf)
        require(
            all(
                (
                    sum((mul(cf[j], v[j][i]) for j in range(4)), ZERO) == ZERO
                    for i in range(3)
                )
            ),
            'Exact obligation: all((sum((mul(cf[j], v[j][i]) for j in range(4)), ZERO) == ZERO for i in range(3)))',
        )
        chosen = [originals[0], originals[1], originals[2], originals[j]]
        require(
            sum((mul(cf[i], chosen[i][0]) for i in range(4)), ZERO) == ZERO,
            'Exact obligation: sum((mul(cf[i], chosen[i][0]) for i in range(4)), ZERO) == ZERO',
        )
        require(
            sum((mul(cf[i], chosen[i][1]) for i in range(4)), ZERO) == ZERO,
            'Exact obligation: sum((mul(cf[i], chosen[i][1]) for i in range(4)), ZERO) == ZERO',
        )
        relbits.append(max((abs(int(x)) for c in cf for x in coords(c))).bit_length())
    return dict(
        h=h,
        m=m,
        D=D,
        a=a,
        checked=len(ds),
        relation_bits=relbits,
        normal_form_bits=max(
            (
                max(abs(int(c.p)).bit_length(), int(c.q).bit_length())
                for nf in ns
                for x in nf
                for c in coords(x)
            )
        ),
    )


def lattice(h, m, ds, a=3, eta=1, capture=False):
    started = time.monotonic()
    fs = []
    for d in ds:
        A, C, _, _ = forms(h, m, d, a, eta)
        (A, C), sc = primitive([A, C])
        k = m + h + 1
        V = 26 * (k * (k - 1) // 2 - 2 * h * k) + 275 * (k - 2 * h) - 200
        V += 20 * (vp_int(sc.p, 2) - vp_int(sc.q, 2))
        X = max((abs(int(c)) for x in [A, C] for c in coords(x))).bit_length()
        fs.append((A, C, V, X))
    E = [3, 8, 11, 15, 16]
    ws = [1, 2, 2, 2, 2]
    cols = []
    outcols = []
    for A, C, V, X in fs:
        for j in range(20):
            tA = mul(monomial(j), A)
            cols.append(
                [
                    int(project(mul(tA, monomial(e))) - w * project(tA))
                    for e, w in zip(E, ws)
                ]
            )
            outcols.append((int(project(tA)), int(project(mul(monomial(j), C)))))
    n = 20 * len(ds)
    X0 = min((f[3] for f in fs))
    wt = [1 << fs[i // 20][3] - X0 for i in range(n)]
    penalty = fmpz(1) << max((f[3] for f in fs)) + 300
    B = fmpz_mat(
        n,
        n + 5,
        [
            (wt[i] if j == i else 0) if j < n else cols[i][j - n] * penalty
            for i in range(n)
            for j in range(n + 5)
        ],
    )
    print(
        json.dumps(
            dict(
                stage='lll',
                h=h,
                m=m,
                ds=ds,
                n=n,
                elapsed=round(time.monotonic() - started, 2),
            )
        ),
        flush=True,
    )
    # The evidence consumes actual input vectors, not a generating-basis claim.
    # Reconstruct and check their integrality, descent, output and independence
    # directly; retaining the full ambient change matrix is unnecessary.
    L = B.lll()
    require(
        all(int(L[i, j]) % wt[j] == 0 for i in range(n) for j in range(n)),
        'weighted coordinates have integral preimages',
    )
    ker = [
        [int(L[i, j]) // wt[j] for j in range(n)]
        for i in range(n)
        if all((L[i, j] == 0 for j in range(n, n + 5)))
    ]
    require(len(ker) == n - 5, 'Exact obligation: len(ker) == n - 5')
    require(fmpz_mat(ker).rank() == n - 5, 'full rational span of the descent kernel')
    prec = max(4096, max((f[2] for f in fs)) // 20 + 1000)
    rho = bank(a, eta, 10, prec)
    outs = []
    nulls = 0
    certified = []
    weighted = []
    witnesses = []
    for y in ker:
        require(
            all(sum(yj * col[e] for yj, col in zip(y, cols)) == 0 for e in range(5)),
            'all five descent constraints',
        )
        c1 = sum((yj * oc[0] for yj, oc in zip(y, outcols)))
        c0 = sum((yj * oc[1] for yj, oc in zip(y, outcols)))
        weighted.append(max((abs(yj) * wj for yj, wj in zip(y, wt))).bit_length())
        if not (c1 or c0):
            nulls += 1
            continue
        g = math.gcd(c1, c0)
        n1, n0 = (c1 // g, c0 // g)
        ev = (n1 * rho - n0) % (1 << prec)
        require(ev, 'Exact obligation: ev')
        V = vp_int(ev, 2)
        require(V < prec - 100, 'Exact obligation: V < prec - 100')
        H = (abs(n1) + abs(n0)).bit_length()
        Hmax = max(abs(n1), abs(n0)).bit_length()
        Vlow = min(
            (
                fs[i][2]
                + v20(sum((fmpq(y[20 * i + j]) * monomial(j) for j in range(20)), ZERO))
                for i in range(len(ds))
                if any(y[20 * i : 20 * i + 20])
            )
        ) // 20 - vp_int(g, 2)
        require(V >= Vlow, 'Exact obligation: V >= Vlow')
        tri = sum((abs(yj) * (abs(oc[0]) + abs(oc[1])) for yj, oc in zip(y, outcols)))
        Htri = (tri // g).bit_length()
        certified.append(Vlow - Htri)
        outs.append((V - Hmax, V, Hmax, n1, n0, Vlow - Htri))
        if capture and Vlow > Htri:
            if not witnesses or (
                len(witnesses) == 1
                and n1 * int(witnesses[0]['c0']) != n0 * int(witnesses[0]['c1'])
            ):
                witnesses.append(
                    dict(
                        input=[str(x) for x in y],
                        c1=str(n1),
                        c0=str(n0),
                        value=V,
                        one_norm_bits=H,
                        lower_value=Vlow,
                        triangle_bits=Htri,
                    )
                )
    outs.sort(reverse=True)
    pos = [o for o in outs if o[0] > 0]
    rank = int(bool(pos))
    if pos and any((o[3] * pos[0][4] != o[4] * pos[0][3] for o in pos[1:])):
        rank = 2
    result = dict(
        h=h,
        m=m,
        ds=ds,
        a=a,
        eta=eta,
        rank=len(ker),
        nulls=nulls,
        V20=[f[2] for f in fs],
        X=[f[3] for f in fs],
        weighted_bits=[min(weighted), max(weighted)],
        best=[list(o[:3]) + [o[5]] for o in outs[:3]],
        npos=len(pos),
        posrank=rank,
        triangle_certificate_range=[min(certified), max(certified)],
        uniform_margin=min((f[2] for f in fs)) // 20
        - X0
        - max(weighted)
        - (800 * len(ds)).bit_length(),
        seconds=round(time.monotonic() - started, 2),
    )
    if capture:
        result['pair_witness'] = witnesses
    return result
