"""Exact owned arithmetic checks; finite scope is stated on the evidence page."""

from __future__ import annotations

import math

import gmpy2 as g
from gmpy2 import mpq, mpz

from .history_common import build, lg, out23, three_term, v2
from .history_support import check as _check


def prefix_data(M, edges):
    m, B, E = build(M, edges)
    p = [None]
    for j in range(1, len(m)):
        q = mpz(3) ** E[j] - (mpz(1) << B[j])
        T = (m[j] << B[j]) - mpz(3) ** E[j] * M
        d = g.gcd(q, T)
        n = (m[j] - M) // d
        qr, pr = (q // d, T // d)
        _check(qr * M + pr == n << B[j], 'history_pairs: qr * M + pr == n << B[j]')
        _check(g.gcd(qr, n) == 1, 'history_pairs: g.gcd(qr, n) == 1')
        p.append(dict(q=q, T=T, g=d, n=n, qr=qr, pr=pr))
    return (m, B, E, p)


def pair_info(M, m, B, E, p, i, j):
    a, b = (p[i], p[j])
    beta, eps = (B[j] - B[i], E[j] - E[i])
    u = a['qr'] * (b['n'] << beta)
    v = -b['qr'] * a['n']
    w = -u - v
    if u * v * w == 0:
        return dict(i=i, j=j, zero=True)
    G = g.gcd(u, v)
    Gq = g.gcd(a['qr'], b['qr'])
    Gn = g.gcd(a['n'], b['n'])
    oddG = G >> v2(G)
    oddGn = Gn >> v2(Gn)
    _check(oddG == Gq * oddGn, 'history_pairs: oddG == Gq * oddGn')
    blockq = mpz(3) ** eps - (mpz(1) << beta)
    _check(blockq % Gq == 0, 'history_pairs: blockq % Gq == 0')
    z = [u // G, v // G, w // G]
    H = max((abs(x) for x in z))
    outs = [out23(x) for x in z]
    Qall = math.prod(outs)
    products = []
    for oi in range(3):
        for o2 in range(3):
            for o3 in range(3):
                v3 = int(g.remove(abs(z[o3]), 3)[1])
                value = mpq(Qall * (mpz(1) << v2(z[o2])) * mpz(3) ** v3, abs(z[oi]))
                products.append(value)
    _check(
        min(products) == mpq(Qall, H), 'history_pairs: min(products) == mpq(Qall, H)'
    )
    all_gain = mpz(H) ** 99 > mpz(Qall) ** 100
    cert = three_term(u, v, w)
    generic = v2(a['n']) < beta + v2(b['n'])
    Lsrc = mpq(abs(b['n'] << B[j]), abs(b['qr']))
    if generic:
        sigma = beta + v2(b['n']) - v2(a['n'])
        _check(
            v2(z[0]) == sigma and v2(z[1]) == v2(z[2]) == 0,
            'history_pairs: v2(z[0]) == sigma and v2(z[1]) == v2(z[2]) == 0',
        )
        Q = outs[1] * outs[2]
        Hdy = max(abs(z[1]), abs(z[2]))
        v3n = int(g.remove(abs(a['n']), 3)[1])
        v3G = int(g.remove(G, 3)[1])
        rhs = (
            mpq(mpz(1) << B[i], Lsrc)
            * mpq(abs(b['n']), mpz(1) << v2(b['n']))
            * mpq(abs(a['n']), mpz(3) ** v3n)
            * mpq(mpz(3) ** v3G, oddG)
            * outs[2]
        )
        _check(
            mpq(Q, mpz(1) << sigma) == rhs,
            'history_pairs: mpq(Q, mpz(1) << sigma) == rhs',
        )
        lower = mpq(mpz(1) << B[i], Lsrc * Gq)
        _check(
            mpq(Q, mpz(1) << sigma) >= lower,
            'history_pairs: mpq(Q, mpz(1) << sigma) >= lower',
        )
        _check(
            cert['positive_exact'] == (mpz(1) << 100 * sigma > Q**100 * Hdy),
            "history_pairs: cert['positive_exact'] == (mpz(1) << 100 * sigma > Q ** 100 * Hdy)",
        )
    else:
        lower = None
        if v2(a['n']) > beta + v2(b['n']):
            Li = mpq(abs(a['n'] << B[i]), abs(a['qr']))
            sigma = v2(a['n']) - beta - v2(b['n'])
            _check(
                v2(z[1]) == sigma and v2(z[0]) == v2(z[2]) == 0,
                'history_pairs: v2(z[1]) == sigma and v2(z[0]) == v2(z[2]) == 0',
            )
            Q = outs[0] * outs[2]
            lower = mpq(mpz(1) << B[j], Li * Gq)
            _check(
                mpq(Q, mpz(1) << sigma) >= lower,
                'history_pairs: mpq(Q, mpz(1) << sigma) >= lower',
            )
    return dict(
        i=i,
        j=j,
        zero=False,
        generic=generic,
        logGq=lg(Gq),
        logGn=lg(Gn),
        logG=lg(G),
        dyadic_gain=cert['gain'],
        dyadic_positive=cert['positive_exact'],
        all_place_gain=0.99 * lg(H) - lg(Qall),
        all_place_positive=bool(all_gain),
        lower_bound=lg(lower.numerator) - lg(lower.denominator)
        if lower is not None
        else None,
        log_source_value=lg(Lsrc.numerator) - lg(Lsrc.denominator),
        local_bound=B[i] - (lg(Lsrc.numerator) - lg(Lsrc.denominator)) - lg(blockq),
    )


def run_path(name, M, edges):
    M = mpz(M)
    m, B, E, p = prefix_data(M, edges)
    floor = [
        i for i, (d, k, c) in enumerate(edges) if mpz(c) ** 1000 > mpz(1) << 951 * k
    ]
    cenv = max(
        0,
        math.ceil(
            max((lg(m[j]) - lg(M) - (math.log2(3) - 1) * B[j] for j in range(len(m))))
        ),
    )

    def envelope(c):
        return all((m[j] << B[j] <= M * mpz(3) ** B[j] << c for j in range(len(m))))

    while not envelope(cenv):
        cenv += 1
    while cenv > 0 and envelope(cenv - 1):
        cenv -= 1
    pairs = {(i, i + 1) for i in range(1, len(m) - 1)}
    pairs |= {(1, j) for j in range(2, len(m))}
    chain = [1]
    for j in range(2, len(m)):
        if B[j] >= 2 * B[chain[-1]]:
            chain.append(j)
    if chain[-1] != len(edges):
        chain.append(len(edges))
    pairs |= set(zip(chain, chain[1:]))
    rows = [pair_info(M, m, B, E, p, i, j) for i, j in sorted(pairs)]
    live = [r for r in rows if not r['zero']]
    return dict(
        name=name,
        edges=len(edges),
        N=B[-1],
        E=E[-1],
        floor_failures=floor,
        exact_integer_envelope=cenv,
        pairs=len(rows),
        zero=sum((r['zero'] for r in rows)),
        positive_dyadic=sum((r['dyadic_positive'] for r in live)),
        positive_all_place=sum((r['all_place_positive'] for r in live)),
        generic=sum((r['generic'] for r in live)),
        best_dyadic=max(live, key=lambda r: r['dyadic_gain']) if live else None,
        best_all_place=max(live, key=lambda r: r['all_place_gain']) if live else None,
        consecutive_certified_nonprofitable=sum(
            (
                r['j'] == r['i'] + 1
                and r['lower_bound'] is not None
                and (r['lower_bound'] >= 0)
                for r in live
            )
        ),
        local_bound_certified=sum(
            (
                r['j'] == r['i'] + 1 and r['generic'] and (r['local_bound'] >= 0)
                for r in live
            )
        ),
        max_logGq=max((r['logGq'] for r in live), default=0),
        rows=rows,
    )
