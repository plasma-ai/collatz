"""Exact weighted precision and complete odd-content counterexamples.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations
from math import gcd, log2

from util.literal_orbits import orbit, pd_times, prefix, v2


def need(c, msg):
    if not c:
        raise ArithmeticError(msg)


def val(n):
    need(n != 0, 'valuation argument nonzero')
    return v2(abs(n))


def first_word(z, length, p=3, sign=1):
    x = z - 1
    word = []
    for _ in range(length):
        word.append(x % 2)
        x = (p * x + sign) // 2 if x % 2 else x // 2
    return ''.join(map(str, word))


def full_pair(z, O, E, cuts, gamma):
    T = max(cuts)
    A = sum(c * 3 ** O[t] * 2 ** (T - t) for c, t in zip(gamma, cuts))
    B = sum(c * E[t] * 2 ** (T - t) for c, t in zip(gamma, cuts))
    S = sum(c * z[t] for c, t in zip(gamma, cuts))
    need(A * z[0] + B == 2**T * S, 'full original pair')
    g = gcd(A, B)
    need(g != 0, 'nonzero pair')
    a, b = A // g, B // g
    need(gcd(a, b) == 1, 'full gcd removed')
    if S:
        nu = val(a * z[0] + b)
        H = abs(a) + abs(b)
        need(2**nu <= z[0] * H, 'integer consumer')
        sigma = nu - log2(H)
        odd_g = g // 2 ** val(g)
        odd_S = abs(S) // 2 ** val(S)
        need(odd_S % odd_g == 0, 'odd content divides the value')
        kappa = odd_S // odd_g
        source = F(A, 2**T)
        full_size = abs(source) + abs(S - z[0] * source)
        need(F(2**nu, H) == abs(S) / (kappa * full_size), 'full cofactor identity')
        need(2**nu * kappa <= z[0] * H, 'correct cofactor ceiling')
        dropped_odd_factor_fails = 2**nu * abs(S) > z[0] * 2 ** val(S) * H
    else:
        nu, sigma = None, None
        odd_g, kappa, dropped_odd_factor_fails = None, None, None
    return dict(
        A=str(A),
        B=str(B),
        gcd=str(g),
        a=str(a),
        b=str(b),
        S=str(S),
        source_nonzero=A != 0,
        precision=nu,
        surplus=sigma,
        odd_content=str(odd_g),
        primitive_odd_value=str(kappa),
        dropped_odd_factor_fails=dropped_odd_factor_fails,
    )


def additive_search(x0, W=36, gap=4, V=2):
    xs = orbit(x0)
    z = [x + 1 for x in xs]
    O, E = prefix(xs)
    pd = [t for t in pd_times(xs) if v2(z[t]) <= V]
    gammas = [
        (1, 1, -2),
        (1, -2, 1),
        (-2, 1, 1),
        (1, 2, -3),
        (2, 1, -3),
        (1, -3, 2),
        (2, -3, 1),
    ]
    best = None
    for i, t in enumerate(pd):
        later = [u for u in pd[i + 1 :] if t + gap <= u <= t + W]
        for u, w in combinations(later, 2):
            if w - u < gap:
                continue
            cs = (t, u, w)
            common_max = max(val(z[a] - z[b]) for a, b in combinations(cs, 2))
            common_all = min(val(z[a] - z[b]) for a, b in combinations(cs, 2))
            for gamma in gammas:
                S = sum(c * z[t] for c, t in zip(gamma, cs))
                if not S:
                    continue
                L = val(S)
                score = L - common_max
                if best is None or (score, L) > (
                    best['excess_over_any_pair'],
                    best['v2_sum'],
                ):
                    A = sum(c * 3 ** O[t] * 2 ** (w - t) for c, t in zip(gamma, cs))
                    if A == 0:
                        continue
                    best = dict(
                        x0=str(x0),
                        starts=cs,
                        values=[str(z[t]) for t in cs],
                        depths=[v2(z[t]) for t in cs],
                        gamma=gamma,
                        v2_sum=L,
                        common_all=common_all,
                        common_max=common_max,
                        excess_over_any_pair=score,
                        sum_surplus=L - log2(abs(S)),
                        pair=full_pair(z, O, E, cs, gamma),
                    )
    need(
        best is not None and best['excess_over_any_pair'] > 0,
        'weighted precision beyond words',
    )
    cs = best['starts']
    L = best['v2_sum']
    best['words'] = [first_word(z[t], L + 1) for t in cs]
    for i, j in combinations(range(3), 2):
        agrees = 0
        wi, wj = best['words'][i], best['words'][j]
        while agrees < len(wi) and wi[agrees] == wj[agrees]:
            agrees += 1
        need(agrees == val(z[cs[i]] - z[cs[j]]), 'exact word isometry')
    return best


def source_zero():
    xs = orbit(13)
    z = [x + 1 for x in xs]
    O, E = prefix(xs)
    cuts, gamma = (0, 1, 3), (9, -5, -4)
    need(set(cuts) <= set(pd_times(xs)), 'source-zero original global pd starts')
    pair = full_pair(z, O, E, cuts, gamma)
    need(pair['A'] == '0' and pair['S'] == '-3', 'source-zero constant value')
    # This same local cylinder exists at arbitrarily large finite positive seeds.
    cylinders = []
    for h in (8, 40, 200):
        z0 = 2**h + 14
        zs = [z0]
        for _ in range(3):
            zs.append(3 * zs[-1] // 2 if zs[-1] % 2 == 0 else (zs[-1] + 1) // 2)
        need([z % 2 for z in zs[:-1]] == [0, 1, 1], 'fixed local cylinder')
        need(
            sum(c * zs[t] for c, t in zip(gamma, cuts)) == -3,
            'constant independent of seed',
        )
        cylinders.append(dict(z0=str(z0), values=[str(zs[t]) for t in cuts]))
    return dict(
        seed=13,
        starts=cuts,
        gamma=gamma,
        pair=pair,
        cylinders=cylinders,
        scope='all starts global pd only for the completed seed-13 witness',
    )


def additive_lattice_example():
    # Distinct odd dyadic residues, huge weighted precision, no shared second bit.
    out = []
    for L in (8, 40, 200):
        values = [5, 2**L + 1, 3]
        gamma = [1, 1, -2]
        S = sum(c * x for c, x in zip(gamma, values))
        need(S == 2**L, 'unbounded weighted precision')
        common = [val(values[i] - values[j]) for i, j in combinations(range(3), 2)]
        need(max(common) == 2, 'bounded pairwise precision')
        out.append(
            dict(
                L=L, values=list(map(str, values)), gamma=gamma, pair_agreements=common
            )
        )
    return out
