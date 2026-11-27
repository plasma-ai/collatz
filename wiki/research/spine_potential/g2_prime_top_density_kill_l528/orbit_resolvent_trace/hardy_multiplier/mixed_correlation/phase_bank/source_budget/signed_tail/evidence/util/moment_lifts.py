"""Exact audit of graph energy, affine lifts, and original-source quantifiers."""

from tail_paths import ASSETS, require
from collections import Counter
from fractions import Fraction
from itertools import product
import json
import random
from phase_orbits import complete, full_pd, orbit, step


def energy(xs):
    n = len(xs)
    pairs = sum(
        (
            sum(
                (
                    v * (v - 1) // 2
                    for v in Counter((xs[t + h] - xs[t] for t in range(n - h))).values()
                )
            )
            for h in range(1, n)
        )
    )
    return (2 * n * n - n + 4 * pairs, pairs)


def pair_sum_energy(xs):
    c = Counter(((i + j, x + y) for i, x in enumerate(xs) for j, y in enumerate(xs)))
    return sum((v * v for v in c.values()))


def cylinder_audit(length=9):
    out = []
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        cases, exceptions = (0, [])
        for word in product((0, 1), repeat=length):
            r = realize(word, a, c)
            xs = orbit(r, length + 1, a, c)
            require(
                [x & 1 for x in xs[:-1]] == list(word),
                '[x & 1 for x in xs[:-1]] == list(word)',
            )
            slopes, odd = ([], 0)
            for t in range(length + 1):
                slopes.append(a**odd * 2 ** (length - t))
                if t < length:
                    odd += word[t]
            ys = orbit(r + 2**length, length + 1, a, c)
            require(
                all((y - x == s for x, y, s in zip(xs, ys, slopes))),
                'all((y - x == s for x, y, s in zip(xs, ys, slopes)))',
            )
            for h in range(1, length):
                for t in range(length - h):
                    for u in range(t + 1, length - h):
                        coeff = slopes[t + h] - slopes[t] - slopes[u + h] + slopes[u]
                        base = xs[t + h] - xs[t] - xs[u + h] + xs[u]
                        scale = 2 ** (length - u - h)
                        require(
                            coeff % scale == 0 and coeff // scale % 2,
                            'coeff % scale == 0 and coeff // scale % 2',
                        )
                        cases += 1
                        m = Fraction(-base, coeff)
                        if m.denominator == 1 and m > 0:
                            n = r + 2**length * m.numerator
                            check = orbit(n, length, a, c)
                            require(
                                check[t + h] - check[t] == check[u + h] - check[u],
                                'check[t + h] - check[t] == check[u + h] - check[u]',
                            )
                            exceptions.append(dict(n=n, m=int(m), r=r, h=h, t=t, u=u))
        out.append(
            dict(
                a=a,
                c=c,
                length=length,
                equations=cases,
                positive_lift_solutions=len(exceptions),
                examples=exceptions[:4],
            )
        )
    return out


def run():
    rng = random.Random(8509)
    small = []
    for n in range(1, 41):
        xs = orbit(n, 16)
        e, p = energy(xs)
        require(e == pair_sum_energy(xs), 'e == pair_sum_energy(xs)')
        small.append((n, e, p))
    for _ in range(20):
        xs = [rng.randrange(-30, 31) for _ in range(16)]
        require(
            energy(xs)[0] == pair_sum_energy(xs), 'energy(xs)[0] == pair_sum_energy(xs)'
        )
    for n in [1, 16, 27, 2**64, (4**32 - 1) // 3]:
        for M in [n.bit_length(), n.bit_length() + 5, n.bit_length() + 20]:
            require(
                n // 2**M == 0 and n % 2**M == n, 'n // 2 ** M == 0 and n % 2 ** M == n'
            )
    out = dict(
        moment_cases=len(small) + 20, cylinders=cylinder_audit(), lifts=whole_lifts()
    )
    return out


def realize(word, a, c):
    n, y, pa = (0, 0, 1)
    for k, p in enumerate(word):
        if y & 1 != p:
            n += 1 << k
            y += pa
        if p:
            y = a * y + c >> 1
            pa *= a
        else:
            y >>= 1
    return n


def whole_lifts():
    witness = json.loads((ASSETS / 'lifts.json').read_text())
    N, M = witness['prefix_length'], witness['word_length']
    require(
        (N, M) == (1024, 1088) and len(witness['sources']) == 8, 'lift input domain'
    )
    out = []
    for raw_source in witness['sources']:
        n = int(raw_source)
        require(n >= 2**M, 'positive lift')
        xs, K, p = complete(n)
        require(p == 2 and set(xs[K:]) == {1, 2}, 'detected terminal cycle')
        require(all(step(x) == y for x, y in zip(xs, xs[1:])), 'all original forcing')
        require(step(xs[-1]) == xs[K], 'cycle closure')
        E, P = energy(xs[:N])
        require(P == 0, 'collision-free original lift prefix')
        good = full_pd(xs, K, p, 3)
        later = max(2 * (K + p), 2 * N)
        repeated = later - K - 2
        out.append(
            dict(
                n=str(n),
                N=N,
                preperiod=K,
                period=p,
                E=E,
                P=P,
                full_pd_count=sum(t < N for t in good),
                later_cut=later,
                later_lag2_pairs=repeated * (repeated - 1) // 2,
                all_cut_mass_upper_log_argument=2 + 2 * K + 2 * p,
            )
        )
    return out
