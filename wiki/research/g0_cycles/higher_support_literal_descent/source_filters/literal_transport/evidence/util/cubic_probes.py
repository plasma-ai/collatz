"""First genuine cubic resonance, corrected through two conductor levels."""

from __future__ import annotations

import itertools
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import gcd

from .seed_probes import CONTROLS, literal, need, prefixes


def run():
    result = []
    for name, w, m, b in CONTROLS:
        X = literal(w, m, b)
        K = len(w)
        q = X[0].denominator
        p = 186793 if name == 'retained' else q
        S = prefixes(w)
        ns = [int(x * q) for x in X]
        M = max(map(abs, X))
        direction = 1 if X[0] > 0 else -1
        buckets = defaultdict(list)
        pair = None
        for inds in itertools.combinations_with_replacement(range(K), 3):
            n = ns[inds[0]] * ns[inds[1]] * ns[inds[2]]
            lead = Q(m) ** sum(inds) * Q(2) ** (-sum((S(i) for i in inds)))
            for n0, l0, i0 in buckets[n % q]:
                if lead != l0:
                    pair = (n - n0, inds, i0, lead - l0)
                    break
            if pair:
                break
            buckets[n % q].append((n, lead, inds))
        if pair is None:
            result.append(dict(name=name, failure='no cubic resonance'))
            continue
        n, inds, i0, lead = pair
        A = n // q
        Q0 = ns[0] ** 2
        r = -A * pow(Q0, -1, q) % q if q > 1 else 0
        if 2 * r > q:
            r -= q
        gaps = {
            ns[i] - ns[j]: (i, j) for i in range(K) for j in range(i) if ns[i] != ns[j]
        }
        seeds = {}
        hits = {}
        stats = Counter()
        for alpha in (r - q, r, r + q):
            need(
                (A + alpha * Q0) % q == 0,
                'quadratic correction removes second conductor power',
            )
            a = (A + alpha * Q0) // q
            for bb, gap in gaps.items():
                if gcd(bb, p) != 1:
                    stats['nonunit_gap'] += 1
                    continue
                rp = -a * pow(bb, -1, p) % p if p > 1 else 0
                v = (abs(bb) & -abs(bb)).bit_length() - 1
                for h in range(65):
                    if a % 2 ** min(v, h):
                        continue
                    power = max(0, h - v)
                    md = 2**power
                    r2 = -a // 2**v * pow(bb // 2**v, -1, md) % md if power else 0
                    rr = rp + p * ((r2 - rp) * pow(p, -1, md) % md) if power else rp
                    step = p * md
                    center = (-a - bb * rr) // (bb * step)
                    for z in (center, center + 1):
                        beta = rr + step * z
                        num = a + beta * bb
                        need(
                            num % p == 0 and num % 2**h == 0,
                            'last conductor and dyadic correction',
                        )
                        stats['lattice_candidates'] += 1
                        if not num:
                            stats['zero'] += 1
                            continue
                        shift = (abs(num) & -abs(num)).bit_length() - 1
                        odd = abs(num) >> shift
                        if odd >= M * q:
                            stats['outside_bound'] += 1
                            continue
                        y = direction * Q(odd, q)
                        need(
                            q % y.denominator == 0, 'actual whole conductor containment'
                        )
                        if p > 1:
                            need(
                                y.denominator % (p if name == 'retained' else q) != 0,
                                'removed conductor',
                            )
                        origin = dict(
                            positive_cubic=inds,
                            negative_cubic=i0,
                            quadratic_phase=0,
                            alpha=alpha,
                            gap=gap,
                            beta=beta,
                            shift=shift,
                            sign=direction * (1 if num > 0 else -1),
                            h=h,
                        )
                        value = (
                            X[inds[0]] * X[inds[1]] * X[inds[2]]
                            - X[i0[0]] * X[i0[1]] * X[i0[2]]
                            + alpha * X[0] ** 2
                            + beta * (X[gap[0]] - X[gap[1]])
                        )
                        need(
                            origin['sign'] * value / 2**shift == y,
                            'actual source cubic expression',
                        )
                        seeds.setdefault(y, origin)
        stats['bounded_distinct_seeds'] = len(seeds)
        for y, origin in seeds.items():
            seen = {}
            values = []
            exponents = []
            z = y
            for step in range(2 * K + 1):
                if z in seen:
                    start = seen[z]
                    cyc = values[start:]
                    word = exponents[start:]
                    if len(cyc) > 1 and (len(cyc), max(map(abs, cyc))) < (K, M):
                        stats['closed_lower_rank'] += 1
                        hits.setdefault(
                            tuple(sorted(cyc)),
                            dict(
                                seed=str(y),
                                origin=origin,
                                cycle=list(map(str, cyc)),
                                word=word,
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
                if not zz:
                    break
                e = (abs(zz.numerator) & -abs(zz.numerator)).bit_length() - 1
                if e < 1:
                    break
                z = zz / 2**e
                exponents.append(e)
        rec = dict(
            name=name,
            source=w,
            m=m,
            b=b,
            p=p,
            q=q,
            cubic_pair=(inds, i0),
            leading_coefficient=str(lead),
            statistics=dict(stats),
            seeds={str(y): v for y, v in seeds.items()},
            hits=list(hits.values()),
        )
        result.append(rec)
    return result
