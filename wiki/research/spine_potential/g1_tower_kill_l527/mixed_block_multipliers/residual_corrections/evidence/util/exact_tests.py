"""Exact finite tests of checkpoint scope and complete residual corrections.

Run at nice 10 under the memory ceiling. All tests are finite. No sampled
integral, asymptotic H1 assertion, or integer-realizer claim is inferred.
"""

from collections import defaultdict
from fractions import Fraction as Q
from math import gcd, prod


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def step(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2


def depth(x):
    v = x + 1
    return (v & -v).bit_length() - 1


def native_orbit(n):
    xs = [n]
    while xs[-1] != 1 and len(xs) < 20000:
        xs.append(step(xs[-1]))
    need(xs[-1] == 1, "finite test did not reach the certified cycle")
    return xs


def pd_data(n):
    xs = native_orbit(n)
    entry = len(xs) - 1
    xs += [2, 1, 2, 1]
    ds = [depth(x) for x in xs]
    scores = [3 * d - 2 * t for t, d in enumerate(ds)]
    future = scores[-1] - 4
    pd = []
    for t in range(len(xs) - 1, -1, -1):
        if scores[t] >= future:
            pd.append(t)
        future = max(future, scores[t])
    pd.reverse()
    chains = []
    for t in pd:
        if chains and chains[-1][-1] + 1 == t:
            chains[-1].append(t)
        else:
            chains.append([t])
    need(
        all((t == 0 or xs[t - 1] % 2 == 0 for t in [v[0] for v in chains])),
        "chain does not begin at a head",
    )
    need(
        all((0 <= scores[t] - scores[u] <= 5 for t, u in zip(pd, pd[1:]))),
        "consecutive pd score drop exceeds five",
    )
    pairs = []
    for old, new in zip(chains, chains[1:]):
        h, end, hn = (old[0], old[-1], new[0])
        a, b, an = (ds[h], ds[end], ds[hn])
        if b == 0:
            continue
        ell = len(old)
        gap = hn - h - a
        eps = scores[end] - scores[hn]
        need(b == a - ell + 1, "positive-end chain crosses an even state")
        need(gap >= 1 and 0 <= eps <= 4, "chain gap or tie range")
        need(3 * an == 5 * b + 2 * gap - eps, "checkpoint recursion")
        pairs.append(
            dict(h=h, next=hn, a=a, b=b, length=ell, gap=gap, eps=eps, next_a=an)
        )
    return (xs, pd, chains, pairs, entry)


def clean(poly):
    return {k: v for k, v in poly.items() if v}


def add(*polys):
    out = defaultdict(int)
    for p in polys:
        for k, v in p.items():
            out[k] += v
    return clean(out)


def mul(p, q):
    out = defaultdict(int)
    for (t, r), v in p.items():
        for (u, s), z in q.items():
            out[t + u, r * s] += v * z
    return clean(out)


def scale(p, a):
    return {k: a * v for k, v in p.items() if a * v}


def norm(p):
    return sum((v * v for v in p.values()))


def inner(p, q):
    return sum((v * q.get(k, 0) for k, v in p.items()))


ONE = {(0, Q(1)): 1}


def residual_trial(n, N, a=3, c=1):
    xs = [n]
    for _ in range(N):
        xs.append(step(xs[-1], a, c))
    vs = [(a - 2) * x + c for x in xs]
    need(min(vs) > 0, "positive character chart")
    w = {(1, Q(a, 2)): 1}
    seed = add(ONE, scale(w, -1))
    graph = {(t, Q(vs[t], vs[0])): 1 for t in range(N)}
    residual = mul(seed, graph)
    heads = [0] + [t for t in range(1, N) if xs[t - 1] % 2 == 0]
    dipoles = []
    for j, h in enumerate(heads):
        end = heads[j + 1] if j + 1 < len(heads) else N
        b = end - h
        r = Q(vs[h], vs[0])
        dipoles.append({(h, r): 1, (end, r * Q(a, 2) ** b): -1})
    need(add(*dipoles) == residual, "whole residual identity including endpoint")
    need(norm(residual) == 2 * len(heads), "complete residual norm")
    corr = defaultdict(int)
    for p in (seed, residual):
        for (t, r), v in p.items():
            for (u, s), z in p.items():
                if t > u:
                    corr[t - u, r / s] += v * z
    direction = clean(corr)
    p_seed, p_res = (mul(direction, seed), mul(direction, residual))
    grad = inner(p_seed, seed) + inner(p_res, residual)
    need(grad == norm(direction), "full positive-time gradient identity")
    denom = norm(p_seed) + norm(p_res)
    coeff = Q(grad, denom) if denom else Q(0)
    k = add(ONE, scale(direction, -coeff))
    h, numerator = (mul(seed, k), mul(k, residual))
    need(numerator == mul(h, graph), "full numerator is h times graph")
    need(
        {r: v for (t, r), v in h.items() if t == 0} == {Q(1): 1},
        "constant time row changed",
    )
    total = norm(h) + norm(numerator)
    initial = norm(seed) + norm(residual)
    need(total == initial - coeff * grad, "complete optimized one-direction price")
    return dict(
        n=n,
        N=N,
        a=a,
        c=c,
        blocks=len(heads),
        original_seed_energy=initial,
        direction_terms=len(direction),
        coefficient=str(coeff),
        multiplier_norm=str(norm(h)),
        numerator_norm=str(norm(numerator)),
        total=str(total),
        total_decimal=float(total),
        max_product_time=max((t for t, r in numerator)),
        product_terms=len(numerator),
    )


def private_parts(marks):
    stripped = []
    for m in marks:
        for p in (2, 3):
            while m % p == 0:
                m //= p
        stripped.append(m)
    all_product = prod(stripped)
    private = []
    for m in stripped:
        other = all_product // m
        r = m
        while (g := gcd(r, other)) != 1:
            r //= g
        need(gcd(r, other) == 1 and m % r == 0, "private-support certificate")
        private.append(r)
    return private


def private_test():
    n = 2**100 - 1
    xs, pd, chains, pairs, entry = pd_data(n)
    peak = max(range(entry + 1), key=lambda t: xs[t])
    heads = [0] + [t for t in range(1, entry + 1) if xs[t - 1] % 2 == 0]
    cut = next((t for t in heads if t > peak))
    cuts = sorted(set([cut, next((t for t in heads if t > cut)), entry + 1]))
    out = []
    pd_heads = {q[0] for q in chains}
    for N in cuts:
        hs = [t for t in heads if t < N]
        parts = private_parts([xs[t] + 1 for t in hs])
        out.append(
            dict(
                N=N,
                heads=len(hs),
                private_prime_heads=sum((v > 1 for v in parts)),
                pd_heads=sum((t in pd_heads for t in hs)),
                private_pd_heads=sum(
                    (t in pd_heads and p > 1 for t, p in zip(hs, parts))
                ),
                witnesses=[
                    dict(head=t, private_part=str(p))
                    for t, p in zip(hs, parts)
                    if t in pd_heads and p > 1
                ],
            )
        )
    return dict(n=n, entry=entry, maximum_time=peak, cuts=out)


def main():
    out = {}
    need(3**200 < 2**317, "rational positive drift certificate")
    ns = [1, 3, 27, 97, 871, 43349, 837799, 63728127, 2**61 - 1, 2**100 - 1]
    rows = []
    for n in ns:
        xs, pd, chains, pairs, entry = pd_data(n)
        rows.append(
            dict(n=n, entry=entry, checked_pairs=len(pairs), first_pairs=pairs[:3])
        )
    out["pd"] = rows
    witness = next((row for row in rows if row["n"] == 43349))["first_pairs"][0]
    need(
        witness["h"] == 0 and witness["next"] == 10 and (witness["a"] == 1),
        "finite occupancy witness",
    )
    out["private"] = private_test()
    trials = [
        (97, 9),
        (97, 14),
        (871, 76),
        (871, 84),
        (871, 91),
        (65535, 17),
        (65535, 23),
    ]
    out["trials"] = []
    for n, N in trials:
        r = residual_trial(n, N)
        out["trials"].append(r)
    out["controls"] = []
    for a, c, n, p in [(3, 1, 1, 2), (3, -1, 5, 3), (5, 1, 13, 7)]:
        r = residual_trial(n, 3 * p, a, c)
        out["controls"].append(r)
        xs = [n]
        for _ in range(3 * p):
            xs.append(step(xs[-1], a, c))
        f = {(t, Q((a - 2) * xs[t] + c)): 1 for t in range(3 * p)}
        hp = {(0, Q(1)): 1, (p, Q(1)): -1}
        need(norm(hp) + norm(mul(hp, f)) == 2 + 2 * p, "periodic control price")
    return out
