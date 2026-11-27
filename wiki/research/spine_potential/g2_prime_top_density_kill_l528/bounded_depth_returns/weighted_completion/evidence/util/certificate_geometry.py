"""Exact author tests: certificate identities, pd extraction, and collisions.

All witnesses are finite. Completed integer orbits allow genuine global pd
labels: after first reaching 1, the shortcut cycle is (1,2), whose future B
maximum is already attained at that first 1. No infinite-divergence inference.
"""

from .common import need
import math
import random
from fractions import Fraction


def v2(n):
    need(n, 'n')
    n = abs(n)
    return (n & -n).bit_length() - 1


def prefix(seed, steps, q=3, c=1):
    x = seed
    z0 = (q - 2) * seed + c
    xs, zs, ps, es = ([x], [z0], [1], [0])
    for t in range(steps):
        odd = x & 1
        x = (q * x + c) // 2 if odd else x // 2
        p = ps[-1] * (q if odd else 1)
        e = es[-1] * (q if odd else 1) + (0 if odd else c * 2**t)
        z = (q - 2) * x + c
        need(p * z0 + e == 2 ** (t + 1) * z, 'p * z0 + e == 2 ** (t + 1) * z')
        xs.append(x)
        zs.append(z)
        ps.append(p)
        es.append(e)
    return (xs, zs, ps, es)


def determinant_gcd(gens):
    d = 0
    for i, (a, b) in enumerate(gens):
        for c, d0 in gens[:i]:
            d = math.gcd(d, a * d0 - b * c)
    return d


def certificate_tests():
    rng = random.Random(435004)
    lattice, cofactors = ([], [])
    for seed, q, c in [
        (27, 3, 1),
        (77671, 3, 1),
        (2**61 - 1, 3, 1),
        (5, 3, -1),
        (17, 3, -1),
        (7, 5, 1),
    ]:
        xs, zs, ps, es = prefix(seed, 120, q, c)
        for horizon in [12, 40, 120]:
            gens = [
                (2 ** (horizon - t) * ps[t], 2 ** (horizon - t) * es[t])
                for t in range(horizon + 1)
            ]
            det = determinant_gcd(gens)
            even = any((x % 2 == 0 for x in xs[:horizon]))
            need(
                det == (2**horizon if even else 0),
                'det == (2 ** horizon if even else 0)',
            )
            lattice.append(
                dict(
                    seed=str(seed),
                    q=q,
                    c=c,
                    T=horizon,
                    rank=2 if even else 1,
                    determinant=str(det),
                )
            )
        count = 0
        for _ in range(100):
            cuts = sorted(rng.sample(range(121), 4))
            coeff = [rng.randrange(-20, 21) for _ in cuts]
            T = cuts[-1]
            A = sum((a * 2 ** (T - t) * ps[t] for a, t in zip(coeff, cuts)))
            B = sum((a * 2 ** (T - t) * es[t] for a, t in zip(coeff, cuts)))
            V = sum((a * zs[t] for a, t in zip(coeff, cuts)))
            need(A * zs[0] + B == 2**T * V, 'A * zs[0] + B == 2 ** T * V')
            if not V:
                continue
            g = math.gcd(A, B)
            h = g >> v2(g)
            a, b = (A // g, B // g)
            kappa = (abs(V) >> v2(V)) // h
            need(kappa >= 1 and kappa % 2 == 1, 'kappa >= 1 and kappa % 2 == 1')
            need(abs(V) >> v2(V) == h * kappa, 'abs(V) >> v2(V) == h * kappa')
            left = Fraction(2 ** v2(a * zs[0] + b), abs(a) + abs(b))
            S, Y = (Fraction(A, 2**T), Fraction(B, 2**T))
            right = Fraction(abs(V), 1) / (abs(S) + abs(Y)) / kappa
            need(left == right, 'left == right')
            need(
                left * kappa <= max(1, abs(zs[0])), 'left * kappa <= max(1, abs(zs[0]))'
            )
            count += 1
        cofactors.append(dict(seed=str(seed), q=q, c=c, nonzero_checks=count))
    need(
        determinant_gcd([(128, 0), (243, 52)]) == 52 * 128,
        'determinant_gcd([(128, 0), (243, 52)]) == 52 * 128',
    )
    return dict(
        lattice=lattice,
        cofactor=cofactors,
        full_digit_counterexample=dict(
            z0=4, z1=8, deposit=52, index_over_seed_lattice=52
        ),
    )


def periodic_calibration():
    rows = []
    for m in [1, 2, 4, 8, 16, 32, 64]:
        modulus = 2 ** (7 * m)
        z0 = -172 * pow(115, -1, modulus) % modulus
        if z0 < 2:
            z0 += modulus
        x = z0 - 1
        expected = [1, 1, 0, 1, 1, 1, 0] * m
        for bit in expected:
            need(x & 1 == bit, 'x & 1 == bit')
            x = (3 * x + 1) // 2 if bit else x // 2
        value = 115 * z0 + 172
        need(value > 0 and value % modulus == 0, 'value > 0 and value % modulus == 0')
        rows.append(
            dict(
                m=m,
                z0=str(z0),
                pair=[115, 172],
                certified_precision=7 * m,
                actual_precision=v2(value),
                height=287,
                seed_bits=z0.bit_length(),
            )
        )
    return rows


def completed_orbit(seed):
    xs = [seed]
    while xs[-1] != 1:
        need(len(xs) < 50000, 'len(xs) < 50000')
        x = xs[-1]
        xs.append((3 * x + 1) // 2 if x & 1 else x // 2)
    return xs


def pd_tests():
    rows, profile_examples, drops = ([], [], set())
    for seed in [27, 97, 871, 6171, 77671, 837799, 2**61 - 1, 2**181 - 1]:
        xs = completed_orbit(seed)
        depth = [v2(x + 1) for x in xs]
        B = [3 * a - 2 * t for t, a in enumerate(depth)]
        record = -(10**100)
        pd = []
        for t in range(len(xs) - 1, -1, -1):
            if B[t] >= record:
                pd.append(t)
                record = B[t]
        pd.reverse()
        for t, u in zip(pd, pd[1:]):
            drop = B[t] - B[u]
            need(0 <= drop <= 5, '0 <= drop <= 5')
            if u > t + 1:
                need(drop < 5, 'drop < 5')
            need(depth[t] <= depth[u] + 1, 'depth[t] <= depth[u] + 1')
            need(
                u - t <= max(1, (3 * depth[u] + 1) // 2),
                'u - t <= max(1, (3 * depth[u] + 1) // 2)',
            )
            drops.add(drop)
        sampled = 0
        for j, u in enumerate(pd):
            if depth[u] > 3:
                continue
            for k in [1, 2, 4, 8, 16, 32, 64]:
                if k > j:
                    continue
                t = pd[j - k]
                need(
                    2 * (u - t) <= 5 * k + 3 * (depth[u] - depth[t]),
                    '2 * (u - t) <= 5 * k + 3 * (depth[u] - depth[t])',
                )
                need(
                    2 * (u - t) <= 5 * k + 3 * depth[u],
                    '2 * (u - t) <= 5 * k + 3 * depth[u]',
                )
                sampled += 1
        xs2, zs, ps, es = prefix(seed, len(xs) - 1)
        need(xs2 == xs, 'xs2 == xs')
        profiles = {}
        for t, u in zip(pd, pd[1:]):
            if depth[u] > 3:
                continue
            word = tuple((x & 1 for x in xs[t:u]))
            if word in profiles and len(profile_examples) < 12:
                r, s = profiles[word]
                P, Q = (3 ** sum(word), 2 ** len(word))
                E1 = Q * zs[u] - P * zs[t]
                E2 = Q * zs[s] - P * zs[r]
                need(E1 == E2, 'E1 == E2')
                cuts_coeff = [(u, Q), (t, -P), (s, -Q), (r, P)]
                T = max((cut for cut, _ in cuts_coeff))
                A = sum((c * 2 ** (T - cut) * ps[cut] for cut, c in cuts_coeff))
                C = sum((c * 2 ** (T - cut) * es[cut] for cut, c in cuts_coeff))
                need(A == C == 0, 'A == C == 0')
                profile_examples.append(
                    dict(
                        seed=str(seed),
                        pairs=[[r, s], [t, u]],
                        word=list(word),
                        P=P,
                        Q=Q,
                        E=E1,
                        full_pair=[A, C],
                    )
                )
            else:
                profiles[word] = (t, u)
        rows.append(
            dict(
                seed=str(seed),
                time_to_one=len(xs) - 1,
                pd_count=len(pd),
                bounded_endpoint_spans=sampled,
            )
        )
    return dict(
        orbits=rows,
        observed_drops=sorted(drops),
        identical_profile_zero_pairs=profile_examples,
    )


def collision_tests():
    checked = 0
    examples = []
    for seed in [27, 871, 6171, 77671]:
        xs = completed_orbit(seed)
        bits = [x & 1 for x in xs] + [0, 1] * 40
        for L in [4, 8, 12, 16, 24]:
            seen = {}
            for j in range(len(xs) - 1):
                word = tuple(bits[j : j + L])
                if word in seen:
                    i = seen[word]
                    need(xs[i] != xs[j], 'xs[i] != xs[j]')
                    need((xs[j] - xs[i]) % 2**L == 0, '(xs[j] - xs[i]) % 2 ** L == 0')
                    need(
                        max(xs[i] + 1, xs[j] + 1) > 2**L,
                        'max(xs[i] + 1, xs[j] + 1) > 2 ** L',
                    )
                    for ell in [0, L // 2, L]:
                        if j + ell >= len(xs):
                            continue
                        k = sum(word[:ell])
                        delta = xs[j + ell] - xs[i + ell]
                        need(
                            2**ell * delta == 3**k * (xs[j] - xs[i]),
                            '2 ** ell * delta == 3 ** k * (xs[j] - xs[i])',
                        )
                        need(
                            delta % (2 ** (L - ell) * 3**k) == 0,
                            'delta % (2 ** (L - ell) * 3 ** k) == 0',
                        )
                        checked += 1
                        if len(examples) < 5 and ell:
                            examples.append(
                                dict(
                                    seed=seed,
                                    i=i,
                                    j=j,
                                    L=L,
                                    ell=ell,
                                    k=k,
                                    start_difference=xs[j] - xs[i],
                                    middle_difference=delta,
                                )
                            )
                else:
                    seen[word] = j
    return dict(exact_bidirectional_checks=checked, examples=examples)


def source_zero_bank():
    seed = 2**20 - 1
    xs = completed_orbit(seed)
    scores = [3 * v2(x + 1) - 2 * t for t, x in enumerate(xs)]
    need(
        all((scores[t] == max(scores[t:]) for t in range(6))),
        'all((scores[t] == max(scores[t:]) for t in range(6)))',
    )
    values, source = ([], [])
    for t in range(6):
        power = 1
        while power < 2**t:
            power *= 3
        alpha = Fraction(power, 2**t)
        values.append(int(2**20 * alpha))
        source.append(int(2**5 * alpha))
    need(
        all((u == 2**15 * a for u, a in zip(values, source))),
        'all((u == 2 ** 15 * a for u, a in zip(values, source)))',
    )
    return dict(
        seed=seed,
        starts=list(range(6)),
        original_pd=True,
        depths=[v2(xs[t] + 1) for t in range(6)],
        normalized_values=values,
        scaled_source=source,
        consequence='Every initial-value-zero relation has zero source on this finite all-odd bank.',
    )


def run():
    result = dict(
        certificates=certificate_tests(),
        periodic=periodic_calibration(),
        pd=pd_tests(),
        collision=collision_tests(),
        source_zero=source_zero_bank(),
    )
    return result
