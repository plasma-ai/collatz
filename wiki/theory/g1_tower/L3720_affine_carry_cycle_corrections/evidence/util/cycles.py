"""Exact full-support arithmetic; all checks remain active under -O."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import gcd, lcm
import time

from arithmetic import orbit, mul, norm, require, solve_bareiss


def vertices(xs, a):
    steps = [(1, 0)] * a + [(4, 3)] * 2 + [(2, 3)] * (a - 2) + [(1, 3)] * 2
    result = [(0, 0)]
    for j, i in steps:
        t, x = result[-1]
        result.append((t + j - i, x + xs[j] - xs[i]))
    require(result[-1] == (0, 0), 'result[-1] == (0, 0)')
    require(len(result) == 2 * a + 3, 'len(result) == 2 * a + 3')
    require(len(set(result[:-1])) == 2 * a + 2, 'len(set(result[:-1])) == 2 * a + 2')
    require(
        all((t > 0 and x >= 0 for t, x in result[1:-1])),
        'all((t > 0 and x >= 0 for t, x in result[1:-1]))',
    )
    return (result[:-1], steps)


def gram_min(G):
    scale = lcm(*(Q(v).denominator for row in G for v in row))
    alpha = solve_bareiss(
        [[int(scale * v) for v in r[1:]] for r in G[1:]],
        [int(scale * r[0]) for r in G[1:]],
    )
    coeffs = [Q(1)] + [-v for v in alpha]
    E = G[0][0] + sum((G[0][j] * coeffs[j] for j in range(1, len(G))))
    require(
        E
        == sum(
            (
                v * w * G[i][j]
                for i, v in enumerate(coeffs)
                for j, w in enumerate(coeffs)
            )
        ),
        'E == sum((v * w * G[i][j] for i, v in enumerate(coeffs) for j, w in enumerate(coeffs)))',
    )
    return (E, coeffs)


def abstract_cycle(lam, size):
    G = [
        [lam if i == j else int((i - j) % size in [1, size - 1]) for j in range(size)]
        for i in range(size)
    ]
    cycle, coeffs = gram_min(G)
    arm = Q(0)
    for _ in range(size // 2):
        arm = 1 / (lam - arm)
    unfolded = lam - 2 * arm
    require(cycle < unfolded, 'cycle < unfolded')
    return {
        'lambda': lam,
        'size': size,
        'cycle_energy': str(cycle),
        'unfolded_energy': str(unfolded),
        'saving': str(unfolded - cycle),
        'saving_decimal': float(unfolded - cycle),
    }


def actual(n, N, a=3, c=1):
    xs = orbit(n, N, a, c)
    require(all((x % 2 for x in xs[:4])), 'all((x % 2 for x in xs[:4]))')
    keys, steps = vertices(xs[:5], a)
    auto = Counter(((j - i, y - x) for i, x in enumerate(xs) for j, y in enumerate(xs)))
    G = [
        [
            N + 1 if i == j else auto.get((t - v, x - y), 0)
            for j, (v, y) in enumerate(keys)
        ]
        for i, (t, x) in enumerate(keys)
    ]
    E, coeffs = gram_min(G)
    h = dict(zip(keys, coeffs))
    F = {(t, x): 1 for t, x in enumerate(xs)}
    g = mul(h, F)
    require(E == norm(h) + norm(g), 'E == norm(h) + norm(g)')
    pure_cycle = all(
        (
            G[i][j]
            == (N + 1 if i == j else int((i - j) % len(keys) in [1, len(keys) - 1]))
            for i in range(len(keys))
            for j in range(len(keys))
        )
    )
    return {
        'n': str(n),
        'N': N,
        'a': a,
        'c': c,
        'h': [[t, str(x), str(v)] for (t, x), v in h.items()],
        'energy': str(E),
        'energy_decimal': float(E),
        'multiplier_norm': str(norm(h)),
        'product_norm': str(norm(g)),
        'last_product_time': max((t for t, x in g)),
        'is_pure_cycle_gram': pure_cycle,
        'matrix': G,
    }


def current_corr(pair, delta):
    p, d = delta
    return sum((v * f.get((t + p, x + d), 0) for f in pair for (t, x), v in f.items()))


def repeated(n, N, a=3, c=1, levels=4):
    xs = orbit(n, N, a, c)
    keys, _ = vertices(xs[:5], a)
    F = {(t, x): 1 for t, x in enumerate(xs)}
    h = {(0, 0): 1}
    denominator = 1
    rows = []
    for level in range(levels):
        g = mul(h, F)
        pair = (h, g)
        before = Q(norm(h) + norm(g), denominator**2)
        G = [[current_corr(pair, (t - v, x - y)) for v, y in keys] for t, x in keys]
        unscaled, coeffs = gram_min(G)
        E = unscaled / denominator**2
        factor_denominator = lcm(*(v.denominator for v in coeffs))
        factor = {k: int(v * factor_denominator) for k, v in zip(keys, coeffs)}
        h = mul(h, factor)
        denominator *= factor_denominator
        content = gcd(denominator, *h.values())
        denominator //= content
        h = {k: v // content for k, v in h.items()}
        after_g = mul(h, F)
        require(h[0, 0] == denominator, 'h[0, 0] == denominator')
        require(
            E == Q(norm(h) + norm(after_g), denominator**2) and E <= before,
            'E == Q(norm(h) + norm(after_g), denominator ** 2) and E <= before',
        )
        rows.append(
            {
                'level': level + 1,
                'energy': str(E),
                'energy_decimal': float(E),
                'saving_decimal': float(before - E),
                'h_terms': len(h),
                'g_terms': len(after_g),
                'max_h_time': max((t for t, x in h)),
                'last_product_time': max((t for t, x in after_g)),
                'denominator_bits': denominator.bit_length(),
            }
        )
    return {'n': str(n), 'N': N, 'a': a, 'c': c, 'rows': rows}
