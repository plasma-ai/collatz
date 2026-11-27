"""Exact conductor, polynomial and source-first arithmetic probes."""

from __future__ import annotations

import itertools
import json
from collections import Counter
from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path

from sympy import QQ, Poly, factorint, invert, symbols

from .common import need
from .convolution import literal, numerator, period, prefixes

EVIDENCE = Path(__file__).resolve().parents[1]
CONTROLS = [
    ('minus5', (1, 2), 3, -1),
    ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1),
    ('negative5', (1, 2), 3, 1),
    ('negative17', (1, 1, 1, 2, 1, 1, 4), 3, 1),
    ('five13', (1, 1, 5), 5, 1),
    ('five17', (1, 3, 3), 5, 1),
    ('five1', (1, 4), 5, 1),
    ('offset59', (1, 2, 1, 2, 1, 3), 3, 59),
    ('eight', (1, 1, 3, 1, 1, 2, 1, 3), 3, 1),
    ('retained', (1,) * 12 + (2, 3, 7), 3, 1),
]


def modq(z, n):
    z = Q(z)
    return z.numerator * pow(z.denominator, -1, n) % n


def conductor():
    rows = []
    examples = [
        (name, w, w, (0,) * len(w), m, b, [Q(1)] + [Q(0)] * (len(w) - 1))
        for name, w, m, b in CONTROLS
    ]
    examples += [
        (
            'five13 changed',
            (1, 1, 5),
            (1, 3, 3),
            (1, 1, 1),
            5,
            1,
            [Q(1, 2), Q(4), Q(0)],
        ),
        (
            'five17 nonlocal',
            (1, 3, 3),
            (2, 2, 3),
            (0, 0, 0),
            5,
            1,
            [Q(2, 3), Q(8, 3), Q(0)],
        ),
        (
            'eight changed',
            (1, 1, 3, 1, 1, 2, 1, 3),
            (1, 2, 2, 2, 1, 2, 1, 2),
            (3, 0, 6, 3, 5, 7, 4, 4),
            3,
            1,
            list(
                map(
                    Q,
                    (
                        '177/3968',
                        '1731/7936',
                        '6957/1984',
                        '1603/496',
                        '83/62',
                        '1437/62',
                        '507/31',
                        '49932/31',
                    ),
                )
            ),
        ),
        (
            'retained changed',
            (1,) * 12 + (2, 3, 7),
            (1, 1, 2, 2, 2) * 3,
            (0, 2, 1, 0, 2) * 3,
            3,
            1,
            [
                Q(
                    (
                        52843054016,
                        17645523296,
                        108799422656,
                        286994606336,
                        212204507136,
                    )[r]
                    * 256**lap,
                    72589770787,
                )
                for lap in range(3)
                for r in range(5)
            ],
        ),
        (
            'rank rational',
            (2, 2, 3),
            (1, 3, 3),
            (1, 0, 2),
            3,
            1,
            [Q(3, 16), Q(1), Q(2)],
        ),
        (
            'rank offset',
            (2, 2, 3),
            (1, 3, 3),
            (1, 0, 2),
            3,
            101,
            [Q(3, 16), Q(1), Q(2)],
        ),
    ]
    for name, w, v, cs, m, b, B in examples:
        K, A = (len(w), sum(w))
        D = 2**A - m**K
        n = abs(D)
        S, H = (prefixes(w), prefixes(v))
        X, Y = (literal(w, m, b), literal(v, m, b))
        U = [Q(m) ** cs[j] * Q(2) ** H(j - cs[j]) for j in range(K)]
        for j in range(K):
            need(
                sum((B[t] * Q(2) ** S(j - t) for t in range(K))) == U[j],
                name + ' windows',
            )
        need(len({(j - cs[j]) % K for j in range(K)}) == K, name + ' labels')
        mods = []
        for d in sorted(set([n] + [int(p) ** int(a) for p, a in factorint(n).items()])):
            if d == 1:
                continue
            nw, nt = (numerator(w, m), numerator(v, m))
            ellM = [
                sum((Q(m) ** (-j) * Q(2) ** S(j - t) for j in range(K)))
                for t in range(K)
            ]
            need(
                all(
                    (
                        modq(ellM[t] - Q(m) ** (-t - K + 1) * nw, d) == 0
                        for t in range(K)
                    )
                ),
                name + ' left identity',
            )
            need(
                modq(
                    sum((Q(m) ** (-j) * U[j] for j in range(K)))
                    - Q(m) ** (-K + 1) * nt,
                    d,
                )
                == 0,
                name + ' target identity',
            )
            local = all((gcd(z.denominator, d) == 1 for z in B))
            lam = sum((Q(m) ** (-t) * B[t] for t in range(K)))
            if local:
                need(modq(Q(nt) - lam * nw, d) == 0, name + ' full CTI')
                need(modq(Q(b * nt) - lam * b * nw, d) == 0, name + ' native CTI')
            mods.append(dict(modulus=d, local=local, source_N=nw % d, target_N=nt % d))
        rows.append(
            dict(
                name=name,
                source_q=X[0].denominator,
                target_q=Y[0].denominator,
                checks=mods,
            )
        )
    return rows


def retained_conductor():
    rows = []
    tvar = symbols('t')
    data = json.loads((EVIDENCE / 'assets/convolutions.json').read_text())
    for rec in data:
        w, v, cs = (tuple(rec['source']), tuple(rec['target']), rec['carries'])
        m = rec['m']
        K, A = (len(w), sum(w))
        D = abs(2**A - m**K)
        S, H = (prefixes(w), prefixes(v))
        F = Poly(sum((2 ** S(j) * tvar**j for j in range(K))), tvar, domain=QQ)
        modulus = Poly(tvar**K - Q(1, 2**A), tvar, domain=QQ)
        inv = invert(F, modulus)
        U = [Q(m) ** cs[j] * Q(2) ** H(j - cs[j]) for j in range(K)]
        Bpoly = (
            inv * Poly(sum((U[j] * tvar**j for j in range(K))), tvar, domain=QQ)
        ).rem(modulus)
        B = [Q(Bpoly.nth(j)) for j in range(K)]
        need(
            (F * Bpoly).rem(modulus)
            == Poly(sum((U[j] * tvar**j for j in range(K))), tvar, domain=QQ),
            'all large exact windows',
        )
        den = lcm(*(z.denominator for z in B))
        good = D
        while gcd(good, den) > 1:
            good //= gcd(good, den)
        lam = sum((B[j] * Q(m) ** (-j) for j in range(K)))
        if good > 1:
            need(
                modq(Q(numerator(v, m)) - lam * numerator(w, m), good) == 0,
                'CTI at every coefficient-local prime power',
            )
        row = dict(
            name=rec['name'],
            coefficient_bad=gcd(D, den),
            tested_modulus=good,
            excluded_prime_power_part=D // good,
        )
        rows.append(row)
    return rows


def resonances():
    w = (1,) * 12 + (2, 3, 7)
    X = literal(w, 3, 1)
    q = X[0].denominator
    S = prefixes(w)
    ns = [int(x * q) for x in X]
    out = []
    from collections import defaultdict

    for degree in (2, 3):
        buckets = defaultdict(list)
        pairs = 0
        genuine = []
        deep = []
        for inds in itertools.combinations_with_replacement(range(15), degree):
            n = 1
            for i in inds:
                n *= ns[i]
            lead = Q(3) ** sum(inds) * Q(2) ** (-sum((S(i) for i in inds)))
            for n0, l0, i0 in buckets[n % q]:
                pairs += 1
                if lead != l0:
                    example = dict(
                        positive=inds, negative=i0, conductor_gcd=gcd(n - n0, q**degree)
                    )
                    genuine.append(example)
                    if (n - n0) % q ** (degree - 1) == 0:
                        deep.append(example)
            buckets[n % q].append((n, lead, inds))
        need(
            (pairs, len(genuine), len(deep))
            == ((161, 0, 0) if degree == 2 else (4210, 12, 0)),
            'exact complete product-resonance counts',
        )
        out.append(
            dict(
                degree=degree,
                pairs=pairs,
                genuine=genuine,
                reduced_to_source_conductor=deep,
            )
        )
    return out


def smooth_ratio(z, m):
    z = Q(z)
    if z <= 0:
        return None
    n, d = (z.numerator, z.denominator)
    h = c = 0
    while n % 2 == 0:
        n //= 2
        h += 1
    while d % 2 == 0:
        d //= 2
        h -= 1
    while n % m == 0:
        n //= m
        c += 1
    while d % m == 0:
        d //= m
        c -= 1
    return (h, c) if n == d == 1 else None


def decode(w, m, b, B, Ws, stats):
    K, A = (len(w), sum(w))
    smooth = [smooth_ratio(z / Ws[0], m) for z in Ws]
    if any((z is None for z in smooth)):
        stats['unequal_core'] += 1
        return None
    hs = [z[0] for z in smooth]
    cs = [z[1] for z in smooth]
    stats['smooth'] += 1
    if len({(j - cs[j]) % K for j in range(K)}) != K:
        stats['label_collision'] += 1
        return None
    H = [0] * K
    for j in range(K):
        label = j - cs[j]
        H[label % K] = hs[j] - label // K * A
    v = tuple((H[(j + 1) % K] - H[j] + (A if j == K - 1 else 0) for j in range(K)))
    if min(v) < 1:
        stats['nonpositive_edge'] += 1
        return None
    stats['literal'] += 1
    X, Y = (literal(w, m, b), literal(v, m, b))
    DD = abs(2**A - m**K)
    BB = [bt / Ws[0] * Q(2) ** (-H[0]) for bt in B]
    Hn = prefixes(v)
    S = prefixes(w)
    for j in range(K):
        need(
            sum((BB[t] * Q(2) ** S(j - t) for t in range(K)))
            == Q(m) ** cs[j] * Q(2) ** Hn(j - cs[j]),
            'normalized decoder',
        )
    local = all((gcd(z.denominator, DD) == 1 for z in BB))
    compatible = X[0].denominator % Y[0].denominator == 0
    if local:
        need(compatible, 'CTI denominator inheritance')
    changed = v not in {w[i:] + w[:i] for i in range(K)}
    down = (period(v), max(map(abs, Y))) < (period(w), max(map(abs, X)))
    stats['changed'] += changed
    stats['local'] += local
    stats['accepted'] += changed and down and compatible
    return dict(
        target=v,
        carries=cs,
        B=list(map(str, BB)),
        local=local,
        compatible=compatible,
        source_q=X[0].denominator,
        target_q=Y[0].denominator,
        changed=changed,
        rank_down=down,
        source_max=str(max(map(abs, X))),
        target_max=str(max(map(abs, Y))),
        span=max(cs) - min(cs),
    )


def pencils():
    results = []
    for name, w, m, b in CONTROLS:
        K, A = (len(w), sum(w))
        S = prefixes(w)
        X = literal(w, m, b)
        cols = [[Q(2) ** S(j - t) for j in range(K)] for t in range(K)]
        s = [Q(m ** (K - 1), 2**A)] + [Q(m ** (t - 1)) for t in range(1, K)]
        V = [sum((s[t] * cols[t][j] for t in range(K))) for j in range(K)]
        need(
            all(
                (
                    V[j] == Q(2**A - m**K, b) * X[j] * Q(2) ** (S(j) - A)
                    for j in range(K)
                )
            ),
            'actual source self-line',
        )
        stats = Counter()
        witnesses = {}
        seen = set()
        ratios = sorted(
            {Q(2) ** h * Q(m) ** c for h in range(-A, A + 1) for c in range(-9, 10)}
        )
        for t in range(K):
            pivot = next(
                (j for j in range(1, K) if V[j] * cols[t][0] != V[0] * cols[t][j]), None
            )
            if pivot is None:
                continue
            for r in ratios:
                d = cols[t][pivot] - r * cols[t][0]
                if d == 0:
                    continue
                lam = (r * V[0] - V[pivot]) / d
                if s[t] + lam < 0:
                    continue
                key = (t, lam)
                if key in seen:
                    continue
                seen.add(key)
                stats['candidates'] += 1
                B = s.copy()
                B[t] += lam
                Ws = [V[j] + lam * cols[t][j] for j in range(K)]
                out = decode(w, m, b, B, Ws, stats)
                if out:
                    out.update(shift=t, parameter=str(lam))
                    key = (tuple(out['target']), out['local'], out['compatible'])
                    witnesses.setdefault(key, out)
        rec = dict(
            name=name,
            source=w,
            m=m,
            b=b,
            statistics=dict(stats),
            witnesses=list(witnesses.values()),
        )
        results.append(rec)
    return results


def planes():
    results = []
    for name, w, m, b in CONTROLS:
        K, A = (len(w), sum(w))
        S = prefixes(w)
        cols = [[Q(2) ** S(j - t) for j in range(K)] for t in range(K)]
        s = [Q(m ** (K - 1), 2**A)] + [Q(m ** (t - 1)) for t in range(1, K)]
        V = [sum((s[t] * cols[t][j] for t in range(K))) for j in range(K)]
        ratios = sorted(
            {Q(2) ** h * Q(m) ** c for h in range(-A, A + 1) for c in range(-9, 10)}
        )
        stats = Counter()
        witnesses = {}
        if K < 3:
            continue
        for t, u in itertools.combinations(range(K), 2):
            C = [V[j] - s[t] * cols[t][j] - s[u] * cols[u][j] for j in range(K)]
            pivots = None
            for j, k in itertools.combinations(range(1, K), 2):
                vals = [[C[i], cols[t][i], cols[u][i]] for i in (0, j, k)]
                det = (
                    vals[0][0] * (vals[1][1] * vals[2][2] - vals[1][2] * vals[2][1])
                    - vals[0][1] * (vals[1][0] * vals[2][2] - vals[1][2] * vals[2][0])
                    + vals[0][2] * (vals[1][0] * vals[2][1] - vals[1][1] * vals[2][0])
                )
                if det:
                    pivots = (j, k)
                    break
            if pivots is None:
                stats['rank_deficient_coordinate_pairs'] += 1
                continue
            j, k = pivots
            choices = []
            for row in pivots:
                slopes = [
                    C[row] / C[0],
                    cols[t][row] / cols[t][0],
                    cols[u][row] / cols[u][0],
                ]
                choices.append([r for r in ratios if min(slopes) <= r <= max(slopes)])
            for r1, r2 in itertools.product(*choices):
                aa, bb = (cols[t][j] - r1 * cols[t][0], cols[u][j] - r1 * cols[u][0])
                cc, dd = (cols[t][k] - r2 * cols[t][0], cols[u][k] - r2 * cols[u][0])
                ee, ff = (r1 * C[0] - C[j], r2 * C[0] - C[k])
                det = aa * dd - bb * cc
                if not det:
                    need(
                        aa * ff != cc * ee or bb * ff != dd * ee,
                        'independent source columns make singular ratio system inconsistent',
                    )
                    stats['singular_ratio_pairs'] += 1
                    continue
                vt, vu = ((ee * dd - bb * ff) / det, (aa * ff - ee * cc) / det)
                if min(vt, vu) < 0:
                    continue
                stats['candidates'] += 1
                B = s.copy()
                B[t] = vt
                B[u] = vu
                Ws = [
                    C[row] + vt * cols[t][row] + vu * cols[u][row] for row in range(K)
                ]
                out = decode(w, m, b, B, Ws, stats)
                if out:
                    out.update(
                        shifts=(t, u), parameters=(str(vt), str(vu)), pivots=pivots
                    )
                    key = (tuple(out['target']), out['local'], out['compatible'])
                    witnesses.setdefault(key, out)
        rec = dict(
            name=name,
            source=w,
            m=m,
            b=b,
            statistics=dict(stats),
            witnesses=list(witnesses.values()),
        )
        results.append(rec)
    return results


def polynomial():
    data = []
    for name, w, m, b in CONTROLS:
        K, A = (len(w), sum(w))
        lam = Q(m**K, 2**A)
        X = literal(w, m, b)
        D = 2**A - m**K
        poly = [Q(0), Q(0), Q(1)]
        for e in w:
            scale = Q(2**e, m)
            shift = Q(-b, m)
            p0, p1, p2 = poly
            poly = [
                Q(m, 2**e) * (p0 + p1 * shift + p2 * shift**2) + Q(b, 2**e),
                Q(m, 2**e) * (p1 * scale + 2 * p2 * scale * shift),
                Q(m, 2**e) * p2 * scale**2,
            ]
        need(poly[2] == 1 / lam and poly[2] != 1, 'quadratic leading obstruction')
        Ns = [b * numerator(w[i:] + w[:i], m) for i in range(K)]
        for i, e in enumerate(w):
            Ni, Nn = (Ns[i], Ns[(i + 1) % K])
            need(
                D * X[i] == Ni and 2**e * Nn == m * Ni + b * D,
                'independently reconstructed numerator rows',
            )
            scale = Q(m, 2**e)
            defect_factor = scale * (1 - scale)
            need(defect_factor != 0, 'formal polynomial incidence does not hold')
            left = (m * (X[i] + (D * X[i] - Ni) ** 2) + b) / 2**e
            z = (m * X[i] + b) / 2**e
            right = z + (D * z - Nn) ** 2
            need(
                left == right == X[(i + 1) % K], 'evaluated quadratic incidence closes'
            )
        data.append(
            dict(
                name=name,
                source_multiplier=str(lam),
                quadratic_after_return=list(map(str, poly)),
            )
        )
    u = (1, 1, 3)
    v = u * 5
    p = 5
    Du = 2 ** sum(u) - 3 ** len(u)
    Dv = 2 ** sum(v) - 3 ** len(v)
    Nu, Nv = (numerator(u, 3), numerator(v, 3))
    need(
        Du == 5 and Nu == 19 and (Nv % p == 0) and (Nu % p != 0),
        'prime-only repetition counterexample',
    )
    need(Dv % 25 == 0 and Nv % 25 != 0, 'prime powers repair repetition')
    result = dict(
        formal_quadratics=data,
        repetition=dict(
            word=u,
            repetitions=5,
            Du=Du,
            Dv=Dv,
            Nu=Nu,
            Nv=Nv,
            target_q=literal(v, 3, 1)[0].denominator,
        ),
    )
    return result


def quadratic_seeds():
    results = []
    for name, w, m, b in CONTROLS:
        X = literal(w, m, b)
        K = len(w)
        q = X[0].denominator
        ns = [int(x * q) for x in X]
        M = max(map(abs, X))
        direction = 1 if X[0] > 0 else -1
        products = [(ns[i] * ns[j], (i, j)) for i in range(K) for j in range(i, K)]
        diffs = []
        for i in range(len(products)):
            for j in range(i):
                if products[i][0] != products[j][0]:
                    diffs.append(
                        (
                            products[i][0] - products[j][0],
                            (products[i][1], products[j][1]),
                        )
                    )
        corrections = {0: None}
        for i in range(K):
            for j in range(K):
                corrections.setdefault(q * (ns[i] - ns[j]), (i, j))
        rows = []
        for repaired in (False, True):
            stats = Counter()
            seeds = {}
            hits = {}
            minqs = set()
            for n, origin in diffs:
                for correction, which in (
                    corrections.items() if repaired else [(0, None)]
                ):
                    stats['raw'] += 1
                    num = abs(n + correction)
                    if not num:
                        continue
                    num //= num & -num
                    y = direction * Q(num, q * q)
                    if abs(y) >= M:
                        continue
                    seeds.setdefault(y, (origin, which, n + correction))
            stats['bounded_distinct_seeds'] = len(seeds)
            for y, origin in seeds.items():
                minqs.add(y.denominator)
                if q == 2428309 and y.denominator % 186793:
                    stats['p186793_cancelled'] += 1
                if q % y.denominator == 0:
                    stats['conductor_divides_source'] += 1
                seen = {}
                values = []
                z = y
                exponents = []
                for step in range(2 * K + 1):
                    if z in seen:
                        start = seen[z]
                        cyc = values[start:]
                        target = exponents[start:]
                        if len(cyc) > 1 and (len(cyc), max(map(abs, cyc))) < (K, M):
                            stats['closed_lower_rank'] += 1
                            if q % cyc[0].denominator == 0:
                                stats['accepted_conductor'] += 1
                            key = tuple(sorted(cyc))
                            hits.setdefault(
                                key,
                                dict(
                                    seed=str(y),
                                    origin=origin,
                                    cycle=list(map(str, cyc)),
                                    word=target,
                                    source_q=q,
                                    target_q=cyc[0].denominator,
                                ),
                            )
                        break
                    if (
                        step == 2 * K
                        or z == 0
                        or (z > 0) != (direction > 0)
                        or (abs(z) >= M)
                    ):
                        break
                    seen[z] = len(values)
                    values.append(z)
                    zz = m * z + b
                    if zz == 0:
                        break
                    nn = abs(zz.numerator)
                    e = (nn & -nn).bit_length() - 1
                    if e < 1:
                        break
                    z = zz / 2**e
                    exponents.append(e)
            rec = dict(
                repaired=repaired,
                statistics=dict(stats),
                denominators=sorted(minqs),
                hits=list(hits.values()),
            )
            rows.append(rec)
        results.append(dict(name=name, source=w, m=m, b=b, tests=rows))
    return results


def crt_quadratic():
    results = []
    chosen = [
        ('retained', (1,) * 12 + (2, 3, 7), 3, 1, 186793),
        ('eight', (1, 1, 3, 1, 1, 2, 1, 3), 3, 1, 233),
    ]
    chosen += [
        (n, w, m, b, 1) for n, w, m, b in CONTROLS if n not in ('retained', 'eight')
    ]
    for name, w, m, b, p in chosen:
        X = literal(w, m, b)
        K = len(w)
        q = X[0].denominator
        ns = [int(x * q) for x in X]
        M = max(map(abs, X))
        direction = 1 if X[0] > 0 else -1
        products = [(ns[i] * ns[j], (i, j)) for i in range(K) for j in range(i, K)]
        AA = {}
        BB = {}
        for i in range(len(products)):
            for j in range(i):
                n = products[i][0] - products[j][0]
                if n and n % q == 0:
                    AA.setdefault(n // q, (products[i][1], products[j][1]))
        for i in range(K):
            for j in range(i):
                d = ns[i] - ns[j]
                if d:
                    BB.setdefault(d, (i, j))
        stats = Counter()
        seeds = {}
        hits = {}
        for a, origin in AA.items():
            for bb, gap in BB.items():
                stats['base_pairs'] += 1
                if p > 1 and bb % p == 0:
                    stats['nonunit_gap'] += 1
                    continue
                rp = -a * pow(bb, -1, p) % p if p > 1 else 0
                v = (abs(bb) & -abs(bb)).bit_length() - 1
                for h in range(25):
                    if a % 2 ** min(v, h):
                        continue
                    power = max(0, h - v)
                    md = 2**power
                    r2 = -a // 2**v * pow(bb // 2**v, -1, md) % md if power else 0
                    r = rp + p * ((r2 - rp) * pow(p, -1, md) % md) if power else rp
                    step = p * md
                    center = (-a - bb * r) // (bb * step)
                    for z in (center, center + 1):
                        k = r + step * z
                        num = a + k * bb
                        need(
                            num % p == 0 and num % 2**h == 0,
                            'exact conductor/dyadic CRT',
                        )
                        stats['lattice_candidates'] += 1
                        if num == 0:
                            continue
                        n = abs(num)
                        shift = (n & -n).bit_length() - 1
                        n >>= shift
                        if n >= M * q:
                            continue
                        y = direction * Q(n, q)
                        if p > 1:
                            need(y.denominator % p != 0, 'prime really removed')
                        seeds.setdefault(
                            y,
                            dict(
                                products=origin,
                                gap=gap,
                                coefficient=k,
                                shift=shift,
                                raw_numerator=num,
                                h=h,
                            ),
                        )
        stats['bounded_distinct_seeds'] = len(seeds)
        for y, origin in seeds.items():
            seen = {}
            values = []
            z = y
            exponents = []
            for step in range(2 * K + 1):
                if z in seen:
                    start = seen[z]
                    cyc = values[start:]
                    target = exponents[start:]
                    if len(cyc) > 1 and (len(cyc), max(map(abs, cyc))) < (K, M):
                        stats['closed_lower_rank'] += 1
                        key = tuple(sorted(cyc))
                        hits.setdefault(
                            key,
                            dict(
                                seed=str(y),
                                origin=origin,
                                cycle=list(map(str, cyc)),
                                word=target,
                                source_q=q,
                                target_q=cyc[0].denominator,
                            ),
                        )
                    break
                if (
                    step == 2 * K
                    or z == 0
                    or (z > 0) != (direction > 0)
                    or (abs(z) >= M)
                ):
                    break
                seen[z] = len(values)
                values.append(z)
                zz = m * z + b
                if zz == 0:
                    break
                nn = abs(zz.numerator)
                e = (nn & -nn).bit_length() - 1
                if e < 1:
                    break
                z = zz / 2**e
                exponents.append(e)
        rec = dict(
            name=name,
            source=w,
            m=m,
            b=b,
            prime=p,
            statistics=dict(stats),
            seeds={str(y): origin for y, origin in seeds.items()},
            hits=list(hits.values()),
        )
        results.append(rec)
    return results
