"""First tests of local-cycle secants and the non-ternary fork cofactor.

Completed positive orbits give globally pd starts.  No finite orbit is
represented as a divergent realization, and every certificate keeps its
original seed, denominator, and full gcd.
"""

from __future__ import annotations

import math
from fractions import Fraction as Q

from .common import need
from .source_orbits import certificate, orbit, pd_times, prefix, v2


def away(n, p):
    n = abs(n)
    need(n, 'source_cofactors: n')
    while n % p == 0:
        n //= p
    return n


def secant(z, P, E, a, b):
    ell = b - a
    pp = P[b] // P[a]
    qq = 2**ell
    EE = qq * z[b] - pp * z[a]
    MM = qq - pp
    delta = z[a] - z[b]
    need(delta and MM and (EE >= 0), 'source_cofactors: delta and MM and (EE >= 0)')
    Ca = Q(2**a * z[a], P[a])
    Cb = Q(2**b * z[b], P[b])
    h = (Q(P[a], 2**a) - Q(P[b], 2**b)) / delta
    eta = Ca * h - 1
    need(eta == Q(EE, qq * delta), 'source_cofactors: eta == Q(EE, qq * delta)')
    need(
        eta == Q(z[b], delta) * (Cb - Ca) / Cb,
        'source_cofactors: eta == Q(z[b], delta) * (Cb - Ca) / Cb',
    )
    if pp > qq:
        need(
            z[b] > z[a] and 0 < Ca * h <= 1,
            'source_cofactors: z[b] > z[a] and 0 < Ca * h <= 1',
        )
    if pp < qq:
        need(
            Ca * h > 1 if delta > 0 else Ca * h <= 0,
            'source_cofactors: Ca * h > 1 if delta > 0 else Ca * h <= 0',
        )
    GG = math.gcd(MM, EE)
    need(math.gcd(MM, delta) == GG, 'source_cofactors: GG == math.gcd(MM, delta)')
    center = Q(EE, MM)
    need(
        z[a] - center == Q(qq * delta, MM),
        'source_cofactors: z[a] - center == Q(qq * delta, MM)',
    )
    return dict(
        a=a,
        b=b,
        z=[str(z[a]), str(z[b])],
        gap=ell,
        pp=pp,
        qq=qq,
        EE=EE,
        MM=MM,
        delta=delta,
        G=GG,
        relative_deposit=str((Cb - Ca) / Cb),
        eta=str(eta),
        cycle_center=str(center),
        h=str(h),
        Ca=str(Ca),
    )


def run(seed):
    xs = orbit(seed)
    z = [x + 1 for x in xs]
    P, E = prefix(xs)
    pd = pd_times(xs)
    results = []
    secants = []
    fork_count = 0
    tight = 0
    lower_nontrivial = 0
    for d in range(0, 7):
        starts = [
            a
            for a in sorted(pd)
            if a + 1 in pd
            and v2(z[a]) == d + 1
            and (v2(z[a + 1]) == d)
            and (a + d + 3 < len(z) - 6)
        ]
        for i, a in enumerate(starts):
            for b in starts[i + 1 :]:
                rec = secant(z, P, E, a + d, b + d)
                rec['d'] = d
                rec['original_starts'] = [a, b]
                secants.append(rec)
        seen = 0
        for i, a in enumerate(starts):
            for j, b in enumerate(starts[i + 1 :], i + 1):
                de = z[a + d] - z[b + d]
                r = v2(de)
                for c in starts[j + 1 :]:
                    dd = z[b + d] - z[c + d]
                    s = v2(dd)
                    if s < r + 2:
                        continue
                    do = 3 * dd // 2
                    gg = math.gcd(de, do)
                    gamma = [do // gg, -do // gg, -de // gg, de // gg]
                    F = certificate(xs, P, E, [a, b, b + 1, c + 1], gamma, d + 1)
                    aa, bb, cc = (a + d, b + d, c + d)
                    e1 = secant(z, P, E, aa, bb)
                    e2 = secant(z, P, E, bb, cc)
                    u = de // 2**r
                    v = dd // 2**s
                    g = math.gcd(u, 3 * v)
                    U, V = (u // g, 3 * v // g)
                    need(math.gcd(U, V) == 1, 'source_cofactors: math.gcd(U, V) == 1')
                    localA = 3 * (
                        2 ** (s - r) * V * e2['qq'] * e1['MM'] - U * e1['pp'] * e2['MM']
                    )
                    need(
                        F['A'] == P[aa] * localA,
                        "source_cofactors: F['A'] == P[aa] * localA",
                    )
                    M = g * U * V
                    need(
                        abs(M) == abs(F['V']) // 2 ** v2(F['V']),
                        "source_cofactors: abs(M) == abs(F['V']) // 2 ** v2(F['V'])",
                    )
                    K = away(F['kappa'], 3)
                    exact = away(abs(M) // math.gcd(M, localA), 3)
                    need(exact == K, 'source_cofactors: K == exact')
                    U0, V0 = (away(U, 3), away(V, 3))
                    G1 = math.gcd(U0, e1['MM'])
                    G2 = math.gcd(V0, e2['MM'])
                    lower = U0 // G1 * (V0 // G2)
                    need(K % lower == 0, 'source_cofactors: K % lower == 0')
                    need(
                        math.gcd(G1, e1['EE']) == G1,
                        "source_cofactors: G1 == math.gcd(G1, e1['EE'])",
                    )
                    need(
                        math.gcd(G2, e2['EE']) == G2,
                        "source_cofactors: G2 == math.gcd(G2, e2['EE'])",
                    )
                    h1, h2 = (Q(e1['h']), Q(e2['h']))
                    source = Q(F['A'], 2 ** F['T'])
                    q = (3 * h1 - h2) / 2
                    need(source / F['V'] == q, "source_cofactors: source / F['V'] == q")
                    rho = Q(abs(F['V']), 1) / (
                        abs(source) + abs(Q(F['B'], 2 ** F['T']))
                    )
                    need(
                        rho == 1 / (abs(q) + abs(1 - z[0] * q)),
                        'source_cofactors: rho == 1 / (abs(q) + abs(1 - z[0] * q))',
                    )
                    fork_count += 1
                    tight += lower == K
                    lower_nontrivial += lower > 1
                    results.append(
                        dict(
                            cuts=[a, b, b + 1, c + 1],
                            d=d,
                            r=r,
                            s=s,
                            coefficients=gamma,
                            values=list(map(str, [z[aa], z[bb], z[cc]])),
                            eta=[e1['eta'], e2['eta']],
                            local_word_gcd=[str(e1['G']), str(e2['G'])],
                            kappa=str(F['kappa']),
                            kappa_away3=str(K),
                            lower=str(lower),
                            ratio=str(rho),
                            surplus=F['sigma'],
                            primitive=[str(F['A'] // F['h']), str(F['B'] // F['h'])],
                        )
                    )
                    seen += 1
                    if seen >= 80:
                        break
                if seen >= 80:
                    break
            if seen >= 80:
                break
    nonzero = [e for e in secants if e['EE']]
    contracting = [e for e in nonzero if e['pp'] < e['qq']]
    near = sorted(contracting, key=lambda e: abs(Q(e['eta'])), reverse=True)
    positive_near = [e for e in near if Q(e['eta']) > 0]
    negative_near = [e for e in near if Q(e['eta']) <= -1]
    small_deposit = sorted(near, key=lambda e: Q(e['relative_deposit']))
    nontrivial = [e for e in secants if e['G'] > 1]
    return dict(
        seed=str(seed),
        steps=len(xs) - 7,
        secants=len(secants),
        contracting=len(contracting),
        max_positive_anomaly=positive_near[:1],
        max_negative_anomaly=negative_near[:1],
        smallest_deposit_near=[e for e in small_deposit if abs(Q(e['eta'])) >= Q(1, 4)][
            :1
        ],
        nonunit_cycle_gcd=nontrivial[:1],
        forks=fork_count,
        lower_tight=tight,
        lower_nontrivial=lower_nontrivial,
        extreme_forks=sorted(
            results, key=lambda e: max(abs(Q(x)) for x in e['eta']), reverse=True
        )[:2],
        best_forks=sorted(results, key=lambda e: e['surplus'], reverse=True)[:2],
    )
