"""Exact primitive normalization and finite integer counterexamples."""

from math import gcd, prod

from .base import banks, ck, compose, orbit_prefix, outside, vp


def primitive_budget(terms, groups):
    ys = [sum(terms[i] for i in group) for group in groups]
    g = gcd(*ys)
    raw = 2 ** min(vp(y, 2) for y in ys) * prod(outside(y) for y in ys)
    norm = raw // outside(g) ** len(groups)
    ck(raw % outside(g) ** len(groups) == 0)
    ck(norm == 2 ** vp(g, 2) * prod(outside(y // g) for y in ys))
    return dict(groups=groups, sums=ys, gcd=g, outside_gcd=outside(g),
                raw_budget_exp2=raw, primitive_budget_exp2=norm,
                primitive_terms=[y // g for y in ys])


def parameter_family():
    out = []
    for theta in (1, 4, 8, 16, 32):
        a, b = 3 ** theta, 2 ** (theta + 1)
        I = a + b
        K = 2 * (theta + 1)
        u = ((2 ** K - 1) * pow(a ** 2, -1, 2 ** (K + 1))) % 2 ** (K + 1)
        M = I * u
        ds = [theta] * 3
        ms = banks(ds, [1, 1], M)
        orbit_prefix(ds, [1, 1], M)
        rec = primitive_budget([a ** 2 * M, a, b], [[0], [1, 2]])
        ck(rec['gcd'] == I)
        ck(rec['raw_budget_exp2'] == I ** 2 * outside(u))
        ck(rec['primitive_budget_exp2'] == outside(u))
        rec.update(theta=theta, M=M, u=u, I=I, banks=ms,
                   ungrouped_budget_exp2=outside(M))
        out.append(rec)
    return out


def pair_record(terms, mask):
    k = len(terms) - 1
    carry_indices = [j for j in range(k) if mask >> j & 1]
    y = sum(terms[j + 1] for j in carry_indices)
    z = sum(terms) - y
    g = gcd(y, z)
    a, b = y // g, z // g
    budget = 2 ** vp(g, 2) * outside(a) * outside(b)
    height = max(a, b)
    # epsilon=1/8, compared as an exact integer rather than floating logs.
    objective8 = budget ** 8 * height
    prefix_bank = carry_indices == list(range(carry_indices[0], k))
    return dict(carry_indices=carry_indices, sums=[z, y], gcd=g,
                outside_gcd=outside(g), budget=budget, height=height,
                objective8=objective8, prefix_bank=prefix_bank)


def fixed_bank_case():
    ds = [17, 1, 1, 5, 2]
    ms = banks(ds, [1] * 4, 1)
    orbit_prefix(ds, [1] * 4, 1)
    terms, K = compose(ds, [1] * 4)
    ck(ms == [1, 32285041, 24213781, 1135021, 34476263])
    ck(terms == [282429536481, 2187, 2916, 3888, 1024] and K == 13)
    rec = primitive_budget(terms, [[0, 1], [2, 3, 4]])
    ck(rec['gcd'] == 412 and rec['outside_gcd'] == 103)
    ck(rec['primitive_terms'] == [685508589, 19])
    return dict(depths=ds, banks=ms, terms=terms, K=K, partition=rec)


def normalization_checks():
    from .base import finite_chain, partitions
    import random

    rng = random.Random(1459)
    count = 0
    for k in range(1, 6):
        for _ in range(8):
            ds = [rng.randrange(1, 12) for _ in range(k + 1)]
            terms, K, ms = finite_chain(ds)
            for partition in partitions(k + 1):
                rec = primitive_budget(terms, partition)
                ck(sum(rec['primitive_terms']) * rec['gcd'] == 2 ** K * ms[-1])
                if len(partition) == 1:
                    ck(rec['primitive_budget_exp2'] == 2 ** K)
                count += 1
    return count
