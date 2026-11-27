"""Exact fork content and cost tests; all sources and horizons are explicit."""

import itertools
from fractions import Fraction
from math import gcd

from histories import history, image, pd_times, prime_to_6, segment_content, v2
from histories import odd as odd


def vp(n, p):
    if n == 0:
        return 10**8
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def xgcd(a, b):
    r, s, u, v = (1, 0, 0, 1)
    aa, bb = (a, b)
    while bb:
        q = aa // bb
        aa, bb, r, u, s, v = (bb, aa - q * bb, u, r - q * u, v, s - q * v)
    if aa < 0:
        aa, r, s = (-aa, -r, -s)
    if not r * a + s * b == aa:
        raise AssertionError('Exact obligation: r * a + s * b == aa')
    return (aa, r, s)


def fork_data(H, p, d, a, b, c):
    zs, bs, A, E = H
    ea, eb, ec = (zs[t + d] for t in (a, b, c))
    if len({ea, eb, ec}) < 3:
        return None
    r, s = (v2(ea - eb), v2(eb - ec))
    if s < r + 2 or v2(ea - ec) != r:
        return None
    M = c + 1 + d
    if M + r + 1 >= len(zs):
        return None
    ts = [a, b, b + 1, c + 1]
    de, do = (ea - eb, p * (eb - ec) // 2)
    g = gcd(de, do)
    al, be = (do // g, de // g)
    cc = [al, -al, -be, be]
    F = image(H, ts, cc, d + 1)
    G = image(H, ts, cc, d + r + 1)
    U = [X[a + d] * 2 ** (M - a - d) - X[b + d] * 2 ** (M - b - d) for X in (A, E)]
    V = [
        X[b + d + 1] * 2 ** (M - b - d - 1) - X[c + d + 1] * 2 ** (M - c - d - 1)
        for X in (A, E)
    ]
    if not F == [p * al * u - be * v for u, v in zip(U, V)]:
        raise AssertionError(
            'Exact obligation: F == [p * al * u - be * v for u, v in zip(U, V)]'
        )
    gw1 = segment_content(H, a + d, b + d)
    gw2 = segment_content(H, b + d + 1, c + d + 1)
    cf = gcd(*F)
    gp = prime_to_6(cf, p)
    base = prime_to_6(gcd(be, gw1) * gcd(al, gw2), p)
    if not (gp % base == 0 and prime_to_6(g, p) % (gp // base) == 0):
        raise AssertionError(
            'Exact obligation: gp % base == 0 and prime_to_6(g, p) % (gp // base) == 0'
        )
    ef, eg = (F[0] * zs[0] + F[1], G[0] * zs[0] + G[1])
    if not v2(ef) == M + s + v2(p - 1) - 1:
        raise AssertionError('Exact obligation: v2(ef) == M + s + v2(p - 1) - 1')
    if not v2(eg) == M + s - 1:
        raise AssertionError('Exact obligation: v2(eg) == M + s - 1')
    det = F[0] * G[1] - F[1] * G[0]
    if not v2(det) == M + s - 1:
        raise AssertionError('Exact obligation: v2(det) == M + s - 1')
    return dict(
        seed=zs[0],
        p=p,
        d=d,
        starts=[a, b, c],
        contacts=[r, s],
        M=M,
        alpha=al,
        beta=be,
        g=g,
        U=U,
        V=V,
        F=F,
        G=G,
        gw1=gw1,
        gw2=gw2,
        content=cf,
        content_base=base,
        content_residual=gp // base,
        evaluations=[ef, eg],
        det=det,
    )


def all_forks(H, p, dmax=3, cutoff=None, max_starts=100):
    zs = H[0]
    ds, pd = pd_times(zs, len(zs) - 1)
    if cutoff is None:
        cutoff = len(zs) - 2
    for d in range(dmax + 1):
        starts = [
            t
            for t in range(min(cutoff, len(zs) - 2))
            if pd[t] and pd[t + 1] and (ds[t] == d + 1) and (ds[t + 1] == d)
        ][:max_starts]
        for a, b, c in itertools.combinations(starts, 3):
            R = fork_data(H, p, d, a, b, c)
            if R:
                yield R


def content_tests():
    out = dict(tested=0, valuation_counterexamples=[])
    for p, z0 in [(3, z) for z in (28, 704, 4092, 5120, 837800, 63728128)] + [(5, 22)]:
        H = history(z0, p, 1200)
        if p == 3:
            if not H[0][-1] in (2, 3):
                raise AssertionError('Exact obligation: H[0][-1] in (2, 3)')
        count = 0
        for R in all_forks(H, p, max_starts=65):
            count += 1
            for q in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
                if q == p:
                    continue
                for side, w, C in [
                    ('beta', R['beta'], R['U']),
                    ('alpha', R['alpha'], R['V']),
                ]:
                    if w % q == 0 and vp(R['content'], q) > min(
                        vp(w, q), vp(gcd(*C), q)
                    ):
                        if len(out['valuation_counterexamples']) < 4:
                            out['valuation_counterexamples'].append(
                                dict(
                                    prime=q,
                                    side=side,
                                    value_exponents=[
                                        vp(R['content'], q),
                                        vp(w, q),
                                        vp(gcd(*C), q),
                                    ],
                                    fork=R,
                                )
                            )
            if count <= 25:
                F, G, D = (R['F'], R['G'], R['det'])
                for u in range(9):
                    for v in range(-8, 9):
                        if gcd(u, v) != 1 or not 1 <= u + abs(v) <= 8:
                            continue
                        C = [u * x + v * y for x, y in zip(F, G)]
                        h = gcd(*C)
                        f = [x // h for x in C]
                        if not D % h == 0:
                            raise AssertionError('Exact obligation: D % h == 0')
                        pre = [f[0] * G[1] - f[1] * G[0], -f[0] * F[1] + f[1] * F[0]]
                        gg = gcd(*pre)
                        reduced = [x // gg for x in pre]
                        if not reduced in ([u, v], [-u, -v]):
                            raise AssertionError(
                                'Exact obligation: reduced in ([u, v], [-u, -v])'
                            )
                        if not sum(map(abs, pre)) // gg == u + abs(v):
                            raise AssertionError(
                                'Exact obligation: sum(map(abs, pre)) // gg == u + abs(v)'
                            )
        out['tested'] += count
        print('content', p, z0, count, flush=True)
    return out


def mixture_state(R, weights):
    z0 = R['seed']
    F, G = (R['F'], R['G'])
    C = [weights[0] * x + weights[1] * y for x, y in zip(F, G)]
    g = gcd(*C)
    f = [x // g for x in C]
    e = z0 * f[0] + f[1]
    return dict(
        weights=weights,
        content=g,
        primitive=f,
        value=e,
        Q=str(Fraction(2 ** v2(e), sum(map(abs, f)))) if e else None,
    )


def evaluation_basis(R):
    F, G = (R['F'], R['G'])
    e1, e2 = R['evaluations']
    E, u, v = xgcd(e1, e2)
    a, b = (e1 // E, e2 // E)
    lam = R['det'] // E
    A0 = u * F[0] + v * G[0]
    if not b * F[0] - a * G[0] == lam:
        raise AssertionError('Exact obligation: b * F[0] - a * G[0] == lam')
    options = []
    if lam:
        q = -A0 // lam
        for k in (q, q + 1):
            uu, vv = (u + k * b, v - k * a)
            options.append((abs(uu) + abs(vv), uu, vv, A0 + k * lam))
    _, u, v, A0 = min(options)
    out = dict(
        eval_gcd=E,
        eval_primitive=[a, b],
        bezout=[u, v],
        kernel_multiplier=lam,
        leading_residue=A0,
        kernel_cost=abs(a) + abs(b),
    )
    for t in range(-5, 6):
        for k in range(-5, 6):
            if gcd(t, k) != 1:
                continue
            w = [t * b + k * u, -t * a + k * v]
            C = [w[0] * x + w[1] * y for x, y in zip(F, G)]
            if not C == [lam * t + A0 * k, E * k - R['seed'] * (lam * t + A0 * k)]:
                raise AssertionError(
                    "Exact obligation: C == [lam * t + A0 * k, E * k - R['seed'] * (lam * t + A0 * k)]"
                )
            if not gcd(*C) == gcd(lam * t + A0 * k, E * k):
                raise AssertionError(
                    'Exact obligation: gcd(*C) == gcd(lam * t + A0 * k, E * k)'
                )
            if k % 2 == 0:
                if not gcd(*C) % 2 == 1:
                    raise AssertionError('Exact obligation: gcd(*C) % 2 == 1')
    return out


def cost_fixture():
    out = []
    for z0, d, abc in [
        (28, 1, (20, 43, 60)),
        (704, 1, (13, 22, 46)),
        (28, 1, (6, 43, 60)),
    ]:
        H = history(z0, 3, 5000)
        R = fork_data(H, 3, d, *abc)
        out.append(dict(fork=R, basis=evaluation_basis(R)))
    return out


def commutator_checks():
    out = []
    for p in (3, 5):
        for d in (8, 9, 12):

            def deposit(order):
                word = ''.join(('1' * k + '0' for k in order)) + '110' * (d + 1)
                E = 0
                for t, b in enumerate(word):
                    E = p * E if b == '1' else E + 2**t
                return E

            delta = deposit((d, d + 2, d + 1, d + 3)) - deposit(
                (d, d + 1, d + 2, d + 3)
            )
            if not delta == -(p - 2) * 2 ** (2 * d + 2) * p ** (4 * d + 6):
                raise AssertionError(
                    'Exact obligation: delta == -(p - 2) * 2 ** (2 * d + 2) * p ** (4 * d + 6)'
                )
            out.append(dict(p=p, d=d, delta=delta))
    return out
