"""Targeted finite refutation of the actual-time potential, not a QS census."""

from fractions import Fraction as F
import math

import block_payments as prev

child = prev.source_escape.child


def collect(depth):
    stack = [(0, 1, 0, 0, 0, (0, 1), (3, 2))]
    candidates = set()
    nodes = leaves = 0
    maxN = 0
    while stack:
        state = stack.pop()
        n, p, c, r, x, lo, hi = state
        nodes += 1
        if n == depth:
            leaves += 1
            last = state
            while last[0] < 2 * depth + 16:
                nxt = child(*last, last[4] % 2, fixed=True)
                if nxt is None:
                    break
                last = nxt
            if last[0] == 2 * depth + 16:
                raise RuntimeError('native continuation cap reached')
            maxN = max(maxN, last[0])
            if r and last[0] >= r.bit_length() + 10:
                candidates.add(r)
            continue
        for e in (0, 1):
            nxt = child(*state, e)
            if nxt is not None:
                stack.append(nxt)
            elif r and (e - x) % 2 == 0 and n >= r.bit_length() + 10:
                candidates.add(r)
    return sorted(candidates), dict(
        nodes=nodes, leaves=leaves, depth=depth, max_leaf_N=maxN
    )


def records(m):
    rows, lo, hi = prev.forced(m, 300)
    # The drift in this candidate is increasing with Gamma. A rational near
    # the open upper endpoint finds strict finite failures without evaluating
    # an excluded endpoint.
    t0 = lo + F(1023, 1024) * (hi - lo)
    bs = []
    for n, (x, p, c) in enumerate(rows):
        if n == 0 or rows[n - 1][0] % 2 or x % 2 == 0:
            continue
        k = prev.v2(x + 1)
        if n + k + 1 >= len(rows):
            continue
        t = F(p * t0 - c, 1 << n)
        a = F(3, 2) ** k * t - 1
        prev.need(0 < a < F(1, 2), 'full forced block')
        bs.append(dict(n=n, k=k, V=(x + 1) >> k, a=a))
    out = []
    alpha = math.log2(1.5)
    for j, (b, nb) in enumerate(zip(bs, bs[1:])):
        if b['n'] < m.bit_length():
            continue
        d = nb['k'] + 1
        ratio = nb['a'] / b['a']
        value = F(nb['V'], b['V'] * (1 << d))
        # Since 1<1/alpha<2, this rational is a lower bound for 2^DeltaPsi.
        lb = value * (ratio if ratio >= 1 else ratio**2)
        ub = value * (ratio**2 if ratio >= 1 else ratio)
        drift = math.log2(float(value)) + math.log2(float(ratio)) / alpha
        out.append(
            dict(
                m=m,
                N=len(rows) - 1,
                j=j,
                n=b['n'],
                k=b['k'],
                knext=nb['k'],
                source_bits=m.bit_length(),
                V=b['V'],
                Vnext=nb['V'],
                a=str(b['a']),
                anext=str(nb['a']),
                t0=str(t0),
                initial_lo=str(lo),
                initial_hi=str(hi),
                exp_drift_lower=str(lb),
                exp_drift_upper=str(ub),
                certified_increase=lb > 1,
                certified_decrease=ub < 1,
                drift=drift,
            )
        )
    return out


def run():
    depth = 40
    sources, stats = collect(depth)
    pairs = []
    for m in sources:
        pairs.extend(records(m))
    pairs.sort(key=lambda r: r['drift'], reverse=True)
    result = dict(
        stats=stats,
        candidate_sources=len(sources),
        post_bit_pairs=len(pairs),
        certified_increases=sum(r['certified_increase'] for r in pairs),
        strongest=pairs[:20],
    )
    prev.need(result['post_bit_pairs'] == 381, 'late pair coverage')
    prev.need(result['certified_increases'] == 41, 'exact late increases')
    return result
