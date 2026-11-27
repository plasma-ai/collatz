"""Bounded exact source tests; no sampling is used as proof."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations
from math import comb, gcd, log
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[7]
sys.path.insert(
    0,
    str(
        ROOT / 'wiki/theory/g1_tower/L3720_affine_carry_cycle_corrections/evidence/util'
    ),
)
from arithmetic import orbit, mul, norm, require, checker


def full_return(n, a=3, c=1):
    xs = [n]
    while xs[-1] % 2:
        xs.append((a * xs[-1] + c) // 2)
    d = len(xs) - 1
    while xs[-1] % 2 == 0:
        xs.append(xs[-1] // 2)
    return (xs, d)


def transient(n):
    xs, seen = ([], set())
    while n not in seen:
        require(len(xs) < 100000, 'len(xs) < 100000')
        xs.append(n)
        seen.add(n)
        n = n // 2 if n % 2 == 0 else (3 * n + 1) // 2
    return xs


def positive_weight(pair, bidisk=True):
    out = defaultdict(int)
    for f in pair:
        rows = list(f.items())
        for (t, x), b in rows:
            for (v, y), c in rows:
                key = (v - t, y - x)
                positive = key[0] > 0 or (key[0] == 0 and key[1] > 0)
                if positive and (not bidisk or key[1] >= 0):
                    out[key] += b * c
    return {k: v for k, v in out.items() if v}


def hankel(xs, r):
    out = Counter()
    for p in permutations(range(r)):
        inv = sum((p[i] > p[j] for i in range(r) for j in range(i + 1, r)))
        out[sum((xs[i + p[i]] for i in range(r)))] += (-1) ** inv
    return {k: v for k, v in out.items() if v}


def content(f):
    g = 0
    for v in f.values():
        g = gcd(g, abs(v))
    return g


def lag_counts(xs):
    N = len(xs)
    X, mx = (0, 0)
    for p in range(1, N):
        co = Counter((xs[t + p] - xs[t] for t in range(N - p)))
        mx = max(mx, max(co.values()))
        X += sum((c * (c - 1) for c in co.values()))
    return (X, mx, 2 * N * N - N + 2 * X)


def exact_firsts():
    out = {
        'complete_returns': [],
        'content': [],
        'mahler': [],
        'past_code': [],
        'controls': [],
    }
    for d in (8, 16, 24, 32, 40):
        xs, actual = full_return(2**d - 1)
        X, mx, A = lag_counts(xs)
        require(actual == d, 'actual == d')
        N = len(xs)
        lower = N * N * (((N + 1) / N) ** 2 * log(N + 1) - 1.5 - 1 / N) / A
        out['complete_returns'].append(
            {
                'd': d,
                'n': str(2**d - 1),
                'N': N,
                'X': X,
                'max_lag_count': mx,
                'fourth': A,
                'mass_lower': lower,
            }
        )
        for r in (2, 3, 4, 5, 6):
            for offset in sorted({0, max(0, d - r), max(0, N - (2 * r - 1))}):
                if offset + 2 * r - 1 > N:
                    continue
                D = hankel(xs[offset:], r)
                out['content'].append(
                    {
                        'd': d,
                        'r': r,
                        'offset': offset,
                        'terms': len(D),
                        'content': content(D),
                        'extreme_coefficients': [D[min(D)], D[max(D)]] if D else [],
                    }
                )
        n = 2**d - 1
        xall = orbit(n, N + 1)
        F2 = {(t, 2 * x): 1 for t, x in enumerate(xall[:N])}
        residual = Counter(F2)
        for t, x in enumerate(xall[:N]):
            residual[t + 1, 3 * x + 1] -= 1
        residual = {k: v for k, v in residual.items() if v}
        even = sum((x % 2 == 0 for x in xall[: N - 1]))
        require(norm(residual) == 2 + 2 * even, 'norm(residual) == 2 + 2 * even')
        expected = Counter({(0, 2 * n): 1, (N, 3 * xall[N - 1] + 1): -1})
        for t in range(1, N):
            if xall[t - 1] % 2 == 0:
                expected[t, xall[t - 1]] += 1
                expected[t, 3 * xall[t - 1] + 1] -= 1
        require(
            residual == {k: v for k, v in expected.items() if v},
            'residual == {k: v for k, v in expected.items() if v}',
        )
        out['mahler'].append(
            {
                'd': d,
                'N': N,
                'internal_even': even,
                'complete_residual_norm_squared': norm(residual),
            }
        )
    for n in (3, 27, 97, 65535):
        xs = orbit(n, 101)
        C, o = (0, 0)
        for t in range(1, 101):
            old = xs[t - 1]
            if old % 2:
                C = 3 * C + 2 ** (t - 1)
                o += 1
            require(2**t * xs[t] == 3**o * n + C, '2 ** t * xs[t] == 3 ** o * n + C')
            if t >= n.bit_length():
                P = C * pow(2, -t, 3**o) % 3**o if o else 0
                require(P == xs[t], 'P == xs[t]')
                d = (xs[t] + 1 & -(xs[t] + 1)).bit_length() - 1
                require(
                    (3**o * n + C + 2**t) % 2 ** (t + d) == 0,
                    '(3 ** o * n + C + 2 ** t) % 2 ** (t + d) == 0',
                )
                if t in (n.bit_length(), 32, 64, 100):
                    out['past_code'].append(
                        {
                            'n': n,
                            't': t,
                            'x': str(xs[t]),
                            'odd_count': o,
                            'd': d,
                            'P_equals_actual': True,
                        }
                    )
    for n, a, c, p in ((5, 3, -1, 3), (17, 3, -1, 11), (13, 5, 1, 7), (17, 5, 1, 7)):
        xs = orbit(n, 5 * p, a, c)
        if not all((xs[t] == xs[t + p] for t in range(len(xs) - p))):
            continue
        F = {(t, x): 1 for t, x in enumerate(xs)}
        h = {(0, 0): 1, (p, 0): -1}
        E = norm(h) + norm(mul(h, F))
        require(E == 2 + 2 * p, 'E == 2 + 2 * p')
        out['controls'].append(
            {'n': n, 'a': a, 'c': c, 'period': p, 'N': len(xs), 'complete_energy': E}
        )
    return out


def greedy():
    out = []
    for n, a, c, N in (
        (65535, 3, 1, 23),
        (27, 3, 1, 24),
        (5, 3, -1, 30),
        (13, 5, 1, 28),
    ):
        xs = orbit(n, N, a, c)
        F = {(t, x): Q(1) for t, x in enumerate(xs)}
        h, g = ({(0, 0): Q(1)}, F)
        steps = []
        for j in range(5):
            E = norm(h) + norm(g)
            if j == 4:
                break
            P = positive_weight([h, g])
            key, corr = max(P.items(), key=lambda kv: (abs(kv[1]), kv[0]))
            alpha = corr / E
            f = {(0, 0): Q(1), key: -alpha}
            h, g = (mul(h, f), mul(g, f))
            require(h[0, 0] == 1, 'h[0, 0] == 1')
            require(
                all((t >= 0 and x >= 0 for t, x in h)),
                'all((t >= 0 and x >= 0 for t, x in h))',
            )
            En = norm(h) + norm(g)
            require(En == E - corr * corr / E, 'En == E - corr * corr / E')
            require(g == mul(h, F), 'g == mul(h, F)')
            steps.append(
                {
                    'step': j + 1,
                    'factor_shift': key,
                    'alpha': str(alpha),
                    'energy': str(En),
                    'energy_decimal': float(En),
                    'h_norm': str(norm(h)),
                    'g_norm': str(norm(g)),
                    'h_terms': len(h),
                    'g_terms': len(g),
                    'last_g_time': max((t for t, x in g)),
                }
            )
        out.append({'n': n, 'a': a, 'c': c, 'N': N, 'steps': steps})
    return out


def certificates():
    util = (
        ROOT
        / 'wiki/theory/g1_tower/L3718_logarithmic_moment_upper_bounds/evidence/util'
    )
    util2 = (
        ROOT / 'wiki/theory/g1_tower/L3717_ordered_character_corrections/evidence/util'
    )
    sys.path.insert(0, str(util2))
    sys.path.insert(0, str(util))
    import hermite

    out = []
    for d in (8, 16, 24, 32, 40):
        xs, _ = full_return(2**d - 1)
        F = {(t, x): 1 for t, x in enumerate(xs)}
        powers = [{(0, 0): 1}]
        moments = [1]
        for k in range(1, 4):
            powers.append(mul(powers[-1], F))
            moments.append(sum((comb(k, j) * norm(powers[j]) for j in range(k + 1))))
        cert = hermite.upper_certificate(moments, 2, 1 + len(xs) ** 2)
        out.append(
            {
                'd': d,
                'N': len(xs),
                'moments': moments,
                'power_terms': [len(p) for p in powers],
                'certificate': cert,
            }
        )
    return out


def polynomial(r):
    f = Counter()
    for p in permutations(range(r)):
        parity = sum((p[i] > p[j] for i in range(r) for j in range(i + 1, r))) % 2
        e = sum((3 ** (i + p[i]) * 2 ** (2 * r - 2 - i - p[i]) for i in range(r)))
        f[e] += (-1) ** parity
    return {k: v for k, v in f.items() if v}


def cyclo_reduce(f, q):
    require(q >= 1, 'q >= 1')
    half = 2 ** (q - 1)
    out = Counter()
    for e, c in f.items():
        a, b = divmod(e, half)
        out[b] += c * (-1) ** a
    return {k: v for k, v in out.items() if v}
