"""Exact deletion, primitive-pullback and ordered-direction checks."""

from __future__ import annotations

from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, prod

from .checks import require
from .cosets import image
from .local_limits import hist, vp
from .nested_banks import actual_trace, data
from .singleton import split_basis


def longest_comb(h, cuts):

    @lru_cache(None)
    def best(i, old):
        candidates = [(cuts[i],)]
        for j in range(i + 1, len(cuts)):
            k = vp(h[0][cuts[i]] - h[0][cuts[j]], 2)
            if k > old:
                candidates.append((cuts[i],) + best(j, k))
        return max(candidates, key=len)

    return list(max((best(i, -1) for i in range(len(cuts))), key=len))


def deletion_chains():
    results = []
    for z0 in (28, 704, 77672, 837800, 63728128):
        h, pd = actual_trace(z0)
        ts = longest_comb(h, pd)
        require(len(ts) >= 4, 'exact check: len(ts) >= 4')
        N = max(ts)
        records = []
        for j in range(len(ts) - 2):
            bank = ts[j:]
            row = data(h, bank)
            t = bank[0]
            local = hist(h[0][t], N - t + 3)
            loc = data(local, [s - t for s in bank])
            require(
                row['d'] == h[2][t] * loc['d'],
                "exact check: row['d'] == h[2][t] * loc['d']",
            )
            require(row['g'] == loc['g'], "exact check: row['g'] == loc['g']")
            require(row['d'] % 2 == 1, "exact check: row['d'] % 2 == 1")
            record = dict(
                cut=t,
                value=h[0][t],
                d=row['d'],
                g=row['g'],
                local_d=loc['d'],
                prefix_multiplier=h[2][t],
            )
            common = vp(h[0][bank[0]] - h[0][bank[1]], 2)
            shift = common + 1
            gh = hist(z0, N + shift + 1)
            lh = hist(h[0][t], N - t + shift + 1)
            dg, basis = split_basis(gh, bank)
            dl, local_basis = split_basis(lh, [s - t for s in bank])
            require(dg == h[2][t] * dl, 'exact check: dg == h[2][t] * dl')
            samples = [basis[0]]
            for v in basis[1:]:
                samples += [
                    [c + m * x for c, x in zip(basis[0], v)] for m in (-2, -1, 1, 2)
                ]
            checked = 0
            for c in samples:
                glob = image(gh, bank, c, shift)
                loc = image(lh, [s - t for s in bank], c, shift)
                A, E = (h[2][t], h[3][t])
                require(
                    glob == [A * loc[0], E * loc[0] + 2**t * loc[1]],
                    'exact check: glob == [A * loc[0], E * loc[0] + 2 ** t * loc[1]]',
                )
                gl = gcd(*loc)
                u, v = (loc[0] // gl, loc[1] // gl)
                L = u * h[0][t] + v
                e2 = min(t, vp(u, 2)) if u else t
                ep = min(vp(A, 3), vp(L, 3)) if L else vp(A, 3)
                require(
                    gcd(*glob) == gl * 2**e2 * 3**ep,
                    'exact check: gcd(*glob) == gl * 2 ** e2 * 3 ** ep',
                )
                checked += 1
            record['coset_transport_samples'] = checked
            if len(bank) > 3:
                nxt = data(h, bank[1:])
                q = nxt['g'] * nxt['d'] // (row['g'] * row['d'])
                require(
                    nxt['g'] * nxt['d'] == q * row['g'] * row['d'],
                    "exact check: nxt['g'] * nxt['d'] == q * row['g'] * row['d']",
                )
                d, basis = split_basis(h, bank)
                r = basis[0][0] % q
                require(
                    q == gcd(*(c[0] for c in basis[1:])),
                    'exact check: q == gcd(*(c[0] for c in basis[1:]))',
                )
                require(
                    q == gcd(*(c[0] for c in local_basis[1:])),
                    'exact check: q == gcd(*(c[0] for c in local_basis[1:]))',
                )
                require(
                    (basis[0][0] - local_basis[0][0]) % q == 0,
                    'exact check: (basis[0][0] - local_basis[0][0]) % q == 0',
                )
                I = nxt['d'] // d
                require(
                    nxt['d'] == I * d and I == q // gcd(q, r),
                    "exact check: nxt['d'] == I * d and I == q // gcd(q, r)",
                )
                record.update(q=q, r=r, I=I)
            records.append(record)
        require(
            prod((row['q'] for row in records[:-1]))
            == records[-1]['g']
            * records[-1]['d']
            // (records[0]['g'] * records[0]['d']),
            "exact check: prod((row['q'] for row in records[:-1])) == records[-1]['g'] * records[-1]['d'] // (records[0]['g'] * records[0]['d'])",
        )
        require(
            prod((row['I'] for row in records[:-1]))
            == records[-1]['d'] // records[0]['d'],
            "exact check: prod((row['I'] for row in records[:-1])) == records[-1]['d'] // records[0]['d']",
        )
        results.append(dict(z0=z0, cuts=ts, records=records))
    return results


def pullback():
    cases = 0
    extremes = {}
    for p, sig, starts in [
        (3, 1, (4, 28, 704)),
        (3, -1, (4, 8, 10)),
        (5, 1, (4, 10, 22)),
    ]:
        for z0 in starts:
            h = hist(z0, 24, p, sig)
            for t in (0, 1, 2, 4, 8, 16, 24):
                A, E, z = (h[2][t], h[3][t], h[0][t])
                O = vp(A, p)
                for u, v in product(range(-7, 8), repeat=2):
                    if gcd(u, v) != 1:
                        continue
                    L = u * z + v
                    F = (A * u, E * u + 2**t * v)
                    g = gcd(*F)
                    e2 = min(t, vp(u, 2)) if u else t
                    ep = min(O, vp(L, p)) if L else O
                    require(g == 2**e2 * p**ep, 'exact check: g == 2 ** e2 * p ** ep')
                    if not L:
                        require(
                            u in (-1, 1) and F == (A * u, -A * u * z0),
                            'exact check: u in (-1, 1) and F == (A * u, -A * u * z0)',
                        )
                        continue
                    require(
                        vp(F[0] * z0 + F[1], 2) - vp(g, 2) == t + vp(L, 2) - e2,
                        'exact check: vp(F[0] * z0 + F[1], 2) - vp(g, 2) == t + vp(L, 2) - e2',
                    )
                    primitive = (F[0] // g, F[1] // g)
                    ratio = Q(
                        2 ** vp(primitive[0] * z0 + primitive[1], 2),
                        abs(primitive[0]) + abs(primitive[1]),
                    )
                    exact = Q(p**ep * 2 ** vp(L, 2), 1) / (
                        Q(A, 2**t) * abs(u) + abs(Q(E, 2**t) * u + v)
                    )
                    require(ratio == exact, 'exact check: ratio == exact')
                    local_ratio = Q(2 ** vp(L, 2), abs(u) + abs(v))
                    amplification = ratio / local_ratio
                    key = f'{p},{sig}'
                    record = dict(
                        z0=z0,
                        t=t,
                        z=z,
                        u=u,
                        v=v,
                        local_eval=L,
                        content=g,
                        p_adic_content_exponent=ep,
                        source_ratio=ratio,
                        local_ratio=local_ratio,
                        amplification=amplification,
                    )
                    if (
                        key not in extremes
                        or amplification > extremes[key]['amplification']
                    ):
                        extremes[key] = record
                    cases += 1
    return dict(cases=cases, max_amplifications=extremes)


def slopes():
    cases = 0
    for p, sig, starts in [
        (3, 1, (4, 28, 704)),
        (3, -1, (4, 8, 10)),
        (5, 1, (4, 10, 22)),
    ]:
        for z0 in starts:
            h = hist(z0, 24, p, sig)
            beta = [
                Q(h[3][t], h[2][t]) - Q(sig * 2**t, (p - 1) * h[2][t])
                for t in range(25)
            ]
            for t, b in enumerate(h[1]):
                P = Q(h[2][t], 2**t)
                gain = Q(sig * (p - 2), (p - 1) * P * p**b)
                require(
                    beta[t + 1] - beta[t] == gain,
                    'exact check: beta[t + 1] - beta[t] == gain',
                )
                require(
                    (beta[t + 1] - beta[t]) * sig > 0,
                    'exact check: (beta[t + 1] - beta[t]) * sig > 0',
                )
            for s in range(24):
                for t in range(s + 1, 25):
                    r = vp(h[2][t] // h[2][s], p)
                    ell = t - s
                    e = (h[3][t] - p**r * h[3][s]) // 2**s
                    J = (p - 1) * e + sig * (p**r - 2**ell)
                    vs = ((p - 1) * h[2][s], (p - 1) * h[3][s] - sig * 2**s)
                    vt = ((p - 1) * h[2][t], (p - 1) * h[3][t] - sig * 2**t)
                    det = vs[0] * vt[1] - vt[0] * vs[1]
                    require(
                        det == (p - 1) * h[2][s] * 2**s * J,
                        'exact check: det == (p - 1) * h[2][s] * 2 ** s * J',
                    )
                    require(det * sig > 0, 'exact check: det * sig > 0')
                    cases += 1
    word_cases = 0
    for p, sig in ((3, 1), (3, -1), (5, 1)):
        for ell in range(1, 9):
            for bits in product((0, 1), repeat=ell):
                a, e = (1, 0)
                for t, b in enumerate(bits):
                    if b:
                        a, e = (p * a, p * e)
                    else:
                        e += sig * 2**t
                require(
                    ((p - 1) * e + sig * (a - 2**ell)) * sig > 0,
                    'exact check: ((p - 1) * e + sig * (a - 2 ** ell)) * sig > 0',
                )
                word_cases += 1
    return dict(intervals=cases, arbitrary_words=word_cases)
