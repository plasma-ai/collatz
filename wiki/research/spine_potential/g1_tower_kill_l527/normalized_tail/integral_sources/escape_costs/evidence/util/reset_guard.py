"""Exact weaker ternary guard, complete-reset row, and slow-gap control.

The infinite slow-gap word is formal. Each retained finite realizer is a
different positive integer, never a proposed realization of the infinite word.
"""

from checks import require
from math import gcd, lcm, isqrt, log2
from source import conv, kernel, orbit_source, pair_record, v2
from contact_update import vp
from short_selector import trajectory


def odd(x):
    return abs(x) >> v2(x) if x else 0


def reset_rows(seed):
    xs = trajectory(seed)
    dd = [v2(x + 1) for x in xs]
    score = [3 * d - 2 * t for t, d in enumerate(dd)]
    best = -(10**9)
    pd = [False] * len(xs)
    for t in range(len(xs) - 1, -1, -1):
        best = max(best, score[t])
        pd[t] = score[t] == best
    anchors = []
    t = 0
    while t < len(xs) - 2:
        if pd[t] and xs[t] % 2:
            anchors.append(t)
            t += dd[t]
        else:
            t += 1
    counts = []
    o = e = 0
    for x in xs:
        counts.append((o, e))
        if x % 2:
            o += 1
        else:
            e += 1
    out = []
    for s, t in zip(anchors, anchors[1:]):
        d, dn = (dd[s], dd[t])
        G = t - s - d
        og = sum((x % 2 for x in xs[s + d : t]))
        eg = G - og
        Ai = 0
        for i, x in enumerate(xs[s + d : t]):
            if x % 2:
                Ai *= 3
            else:
                Ai += 2**i
        Di = d + og
        Ki = G + dn
        r = vp(Ai)
        good = 32 * (Di - r) > d
        if not good:
            continue
        o, e = counts[s]
        k = o + d
        phi = orbit_source(xs[s], og + dn + d + 60)[d:]
        whole = orbit_source(seed, o + d + og + dn + 60)
        Fpre = whole[: o + 1]
        A = phi[: og + 1]
        B = [1] + [0] * og
        a = sum((c * 2**i * 3 ** (og - i) for i, c in enumerate(A)))
        require(
            a == Ai and all((c == 0 for c in phi[og + 1 : og + dn])),
            'a == Ai and all((c == 0 for c in phi[og + 1:og + dn]))',
        )
        if seed == 27 and s == 26:
            require(
                A == [1, 0, 2] and og == 2 and (og + dn == 8) and (phi[8] == 12),
                'A == [1, 0, 2] and og == 2 and (og + dn == 8) and (phi[8] == 12)',
            )
            require(2 + (16 - 8) == 10 > 8, '2 + (16 - 8) == 10 > 8')
        rec = pair_record(B, phi, og, og + dn, d, (o, e, d, Fpre, seed + 1))
        require(rec['V'] == e + k + Ki, "rec['V'] == e + k + Ki")
        require(int(rec['gcd']) == 3**r, "int(rec['gcd']) == 3 ** r")
        require(
            rec['actual_value_order'] == rec['V'],
            "rec['actual_value_order'] == rec['V']",
        )
        delta = max(0, r - og)
        require(
            d - delta == min(d, Di - r) and 32 * (d - delta) > d,
            'd - delta == min(d, Di - r) and 32 * (d - delta) > d',
        )
        require(
            rec['original_value'] != '0'
            and rec['paid_margin'] <= log2(seed + 1) + 1e-06,
            "rec['original_value'] != '0' and rec['paid_margin'] <= log2(seed + 1) + 1e-06",
        )
        out.append(
            dict(
                seed=seed,
                time=s,
                d=d,
                next_depth=dn,
                odd_gap=og,
                even_gap=eg,
                Di=Di,
                Ki=Ki,
                toll=str(Ai),
                phase_drop=Di - r,
                weak_gap=d - delta,
                numerator_v3=r,
                denominator_v3=og,
                original_gcd=str(3**r),
                original_margin=rec['paid_margin'],
                original_value=rec['original_value'],
            )
        )
    return out


def weak_source_rows(inputs):
    data = []
    for row in inputs:
        seed, s, d, D, L = (row['seed'], row['time'], row['depth'], row['D'], row['L'])
        xs = trajectory(seed)
        o, e = (row['prefix_odd'], row['prefix_even'])
        k = o + d
        phi = orbit_source(xs[s], L + 2 * D + d + 120)[d:]
        Fpre = orbit_source(seed, L + 2 * D + k + 120)[: o + 1]
        K, w = kernel(phi, D, L)
        results = []
        for B in K:
            A = conv(B, phi, D + 1)
            a = sum((x * y for x, y in zip(A, w)))
            b = sum((x * y for x, y in zip(B, w)))
            if not a or not b or (not vp(a) < d + vp(b)):
                continue
            r, ss = (vp(a), vp(b))
            delta = max(0, r - ss)
            full = pair_record(B, phi, D, L, d, (o, e, d, Fpre, seed + 1))
            require(
                odd(int(full['gcd'])) == odd(gcd(a, b)) * 3**delta,
                "odd(int(full['gcd'])) == odd(gcd(a, b)) * 3 ** delta",
            )
            require(
                delta < d and full['original_value'] != '0',
                "delta < d and full['original_value'] != '0'",
            )
            require(
                full['paid_margin'] <= log2(seed + 1) + 1e-06,
                "full['paid_margin'] <= log2(seed + 1) + 1e-06",
            )
            plain = full['paid_margin'] - full['V'] + L + e + k - v2(int(full['gcd']))
            bound = L + e - (log2(3) - 1) * k + delta * log2(3)
            require(plain <= bound + 1e-06, 'plain <= bound + 1e-06')
            after = next((j for j in range(L, len(phi)) if phi[j]))
            horizon = after + v2(phi[after])
            effective = full['V'] - e - k + v2(int(full['gcd'])) - v2(b)
            require(effective <= horizon, 'effective <= horizon')
            sharp = effective + e - (log2(3) - 1) * k + delta * log2(3)
            require(
                full['paid_margin'] <= sharp + 1e-06,
                "full['paid_margin'] <= sharp + 1e-06",
            )
            results.append(
                dict(
                    unit_character=A[D] % 3 != 0,
                    delta=delta,
                    original_margin=full['paid_margin'],
                    plain_margin=plain,
                    prefix_upper_bound=bound,
                    a_v3=r,
                    b_v3=ss,
                    support_horizon=horizon,
                    effective_precision=effective,
                    effective_prefix_bound=sharp,
                )
            )
        data.append(
            dict(seed=seed, time=s, D=D, L=L, rank=row['image_rank'], rows=results)
        )
    return data


def slow_gap(j):
    threshold = isqrt(j + 100)
    ell = 1
    m = 1
    while 2 * lcm(ell, m + 1) <= threshold:
        m += 1
        ell = lcm(ell, m)
    return (2 * ell, m)


def finite_realizer(ds, gg):
    word = []
    for d, g in zip(ds, gg):
        word.extend([1] * d + [0] * g)
    residue = 0
    power3 = 1
    carry = 0
    for t, bit in enumerate(word):
        if (power3 * residue + carry >> t) % 2 != bit:
            residue += 2**t
        if bit:
            carry = 3 * carry + 2**t
            power3 *= 3
    seed = residue or 2 ** len(word)
    x = seed
    for bit in word:
        require(x % 2 == bit, 'x % 2 == bit')
        x = (3 * x + 1) // 2 if bit else x // 2
        require(x > 0, 'x > 0')
    return dict(
        length=len(word),
        seed_bits=seed.bit_length(),
        final_bits=x.bit_length(),
        residue=str(residue),
        seed=str(seed),
        end=str(x),
    )


def slow_control():
    n = 1024
    ds = [j + 100 for j in range(n + 1)]
    gg = [slow_gap(j)[0] for j in range(n)]
    N = 0
    G = 0
    support = 0
    rows = []
    mass = 0
    for j, (d, g) in enumerate(zip(ds, gg)):
        dn = ds[j + 1]
        score_drop = 5 * d + 2 * g - 3 * dn
        require(
            score_drop > 0 and 2 * g < 3 * dn and (g <= isqrt(d)),
            'score_drop > 0 and 2 * g < 3 * dn and (g <= isqrt(d))',
        )
        pd_floor = d - score_drop // 5
        require(pd_floor > 0, 'pd_floor > 0')
        r = vp(2**g - 1)
        require(32 * (d - r) > d, '32 * (d - r) > d')
        N += g + dn
        mass += d
        if j in [15, 63, 255, 1023]:
            rows.append(
                dict(
                    j=j,
                    depth=d,
                    gap=g,
                    min_pd_depth=pd_floor,
                    N=N,
                    short_ratio=(d + g + dn) / N,
                    good_depth_mass=mass / N,
                    coefficient_v3=r,
                    real_log_term_upper=G + g - (log2(3) - 1) * support,
                    prefix_plain_bound_10_depth=10 * d
                    + G
                    - (log2(3) - 1) * (support + ds[0]),
                )
            )
        G += g
        support += dn
    levels = []
    ell = 1
    for m in range(1, 21):
        ell = lcm(ell, m)
        j = (2 * ell) ** 2 - 100
        if j < 0:
            continue
        g, actual = slow_gap(j)
        require(g >= 2 * ell, 'g >= 2 * ell')
        valuations = {}
        for p in [3, 5, 7, 11]:
            exponent = 0
            modulus = p
            while pow(2, g, modulus) == 1:
                exponent += 1
                modulus *= p
            valuations[str(p)] = exponent
        levels.append(dict(m=m, index=str(j), gap=g, valuations=valuations))
    finite = [finite_realizer(ds[:j], gg[:j]) for j in [2, 4, 8, 12]]
    return dict(samples=rows, levels=levels, finite_positive_realizers=finite)
