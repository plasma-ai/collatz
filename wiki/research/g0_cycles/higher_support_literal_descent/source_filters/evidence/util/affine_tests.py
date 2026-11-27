"""Exact first tests for the shadow and residue-cut proposals.

Finite scopes are printed; every obligation uses explicit checks.
"""

import json
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, comb
from pathlib import Path

from . import literal as C

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def primitive(w):
    return C.period(w) == len(w)


def conductor(w, m=3):
    d = C.det(w, m)
    return abs(d) // gcd(d, C.carry(w, m))


def small_primes(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def ring6(x):
    return set(small_primes(x.denominator)) <= {2, 3}


def multiround():
    for k in range(1, 6):
        a0 = (3**k).bit_length()
        for a in range(a0, a0 + 2):
            sources = C.compositions(k, a)
            if comb(2 * a - 1, 2 * k - 1) > 250000:
                continue
            ts = defaultdict(list)
            for t in C.compositions(2 * k, 2 * a):
                if primitive(t):
                    ts[conductor(t)].append(t)
            for w in sources:
                if not primitive(w):
                    continue
                q = conductor(w)
                for qt, targets in ts.items():
                    if q % qt:
                        continue
                    t = targets[0]
                    x, y = C.cycle(w)[0], C.cycle(t)[0]
                    n = x.numerator
                    # x has reduced denominator q; target's denominator divides q.
                    alpha = (int(y * q) * pow(n, -1, q)) % q if q > 1 else 1
                    if alpha == 0:
                        alpha = q
                    beta = y - alpha * x
                    C.need(beta.denominator == 1, 'integral initial affine map')
                    maps = [(F(alpha), beta)]
                    s, c = maps[0]
                    used = 0
                    for j in range(2):
                        v = t[j * k : (j + 1) * k]
                        ls = F(3**k, 2**a)
                        lt = F(3**k, 2 ** sum(v))
                        bs = F(C.carry(w), 2**a)
                        bt = F(C.carry(v), 2 ** sum(v))
                        s, c = lt * s / ls, lt * c + bt - (lt * s / ls) * bs
                        maps.append((s, c))
                        used += sum(v)
                    C.need(maps[-1] == maps[0], 'two-round affine closure')
                    C.need(
                        all(ring6(v) for h in maps for v in h),
                        'inherited ring6 coefficients',
                    )
                    rec = dict(
                        source=w,
                        target=t,
                        q=q,
                        qt=qt,
                        maps=maps,
                        source_values=C.cycle(w),
                        target_values=C.cycle(t),
                    )
                    print(json.dumps(rec, default=str), flush=True)
                    return rec
    print('No nonpower double-round example in declared small scan', flush=True)
    return None


def residue_cut_test(w, p):
    xs = C.cycle(w)
    by_residue = defaultdict(list)
    for i, x in enumerate(xs):
        by_residue[C.residue(x, p)].append(i)
    results = []
    for r, cuts in sorted(by_residue.items()):
        if len(cuts) < 2:
            continue
        units = [tuple(w[cuts[j] : cuts[j + 1]]) for j in range(len(cuts) - 1)]
        units.append(tuple(w[cuts[-1] :]) + tuple(w[: cuts[0]]))
        unique = sorted(set(units), key=lambda u: comb(sum(u) - 1, len(u) - 1))
        possible = [
            (u, v)
            for u, v in combinations(unique, 2)
            if C.carry(u) * C.det(v) != C.carry(v) * C.det(u)
        ]
        if not possible:
            results.append(
                dict(
                    residue=r, cuts=cuts, units=units, scope='no independent seed pair'
                )
            )
            continue
        u, v = min(
            possible,
            key=lambda z: (
                comb(sum(z[0]) - 1, len(z[0]) - 1) * comb(sum(z[1]) - 1, len(z[1]) - 1)
            ),
        )
        cost = comb(sum(u) - 1, len(u) - 1) * comb(sum(v) - 1, len(v) - 1)
        if cost > 1000000:
            results.append(
                dict(
                    residue=r,
                    cuts=cuts,
                    units=units,
                    scope='seed pair too large',
                    pair_count=cost,
                )
            )
            continue
        eligible = closed = fullg = lower = 0
        best = None
        seen = set()
        for h, seeds in C.maps(u, v):
            alpha, beta = h
            if h in seen:
                continue
            seen.add(h)
            # Denominator p is permitted only on the actual residue class.
            if not (ring6(p * alpha) and ring6(p * beta)):
                continue
            if alpha.denominator % p and beta.denominator % p:
                continue
            if not (ring6(p * alpha) and C.residue(p * alpha * r + p * beta, p) == 0):
                continue
            eligible += 1
            dictionary = {}
            for unit in unique:
                z = F(C.carry(unit), C.det(unit))
                dec = C.decode(alpha * z + beta, len(unit), sum(unit))
                if dec is None:
                    break
                dictionary[unit] = dec[0]
            else:
                closed += 1
                target = sum((dictionary[unit] for unit in units), ())
                yt = C.cycle(target)
                xcut = xs[cuts[0]]
                C.need(yt[0] == alpha * xcut + beta, 'literal source-cut transport')
                q, qt = xs[0].denominator, yt[0].denominator
                keep = q % qt == 0
                fullg += keep
                is_lower = (
                    keep
                    and (C.period(target), max(yt)) < (C.period(w), max(xs))
                    and C.period(target) > 1
                )
                lower += is_lower
                if is_lower and (best is None or max(yt) < F(best['target_max'])):
                    best = dict(
                        alpha=str(alpha),
                        beta=str(beta),
                        target=target,
                        target_max=str(max(yt)),
                        source_max=str(max(xs)),
                        q=q,
                        qt=qt,
                        dictionary=[(u, dictionary[u]) for u in unique],
                    )
        results.append(
            dict(
                residue=r,
                cuts=cuts,
                units=units,
                pair_count=cost,
                eligible=eligible,
                closed=closed,
                fullg=fullg,
                lower=lower,
                best=best,
            )
        )
        print(
            'residue',
            len(w),
            p,
            r,
            'eligible/closed/full/lower',
            eligible,
            closed,
            fullg,
            lower,
            flush=True,
        )
    return results


def residue_tests():
    sources = [
        ('V1V2', C.word((1, 2)), 7),
        ('V1V2V3', C.word((1, 2, 3)), 13),
        ('offset59_word', (1, 2, 1, 2, 1, 3), 5),
        ('classmin233', (1, 2, 1, 2, 1, 2, 2, 2), 7),
    ]
    report = {}
    for name, w, p in sources:
        C.need(C.det(w) % p == 0 and C.carry(w) % p == 0, 'small prime of G')
        report[name] = dict(word=w, p=p, tests=residue_cut_test(w, p))
    return report
