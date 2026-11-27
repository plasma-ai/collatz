"""Exact full-support arithmetic; all checks remain active under -O."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import gcd, lcm
import time

from arithmetic import orbit, mul, norm, require, solve_bareiss


def scalar(f, g):
    return sum((v * g.get(k, 0) for k, v in f.items()))


def differences(xs):
    return Counter(((j - i, y - x) for i, x in enumerate(xs) for j, y in enumerate(xs)))


def run(n, stop, a=3, c=1):
    begun = time.monotonic()
    xs = orbit(n, stop, a, c)
    keys = sorted((q for q in differences(xs) if q[0] > 0 and q[1] >= 0))
    old_h = {(0, 0): Q(1)}
    old_g = {}
    old_e = Q(1)
    rows = []
    total_gain = Q(0)
    total_cost = Q(0)
    for N in range(1, stop + 1):
        F = {(t, x): 1 for t, x in enumerate(xs[:N])}
        auto = differences(xs[:N])
        G = [
            [
                N + 1 if i == j else auto.get((t - v, x - y), 0)
                for j, (v, y) in enumerate(keys)
            ]
            for i, (t, x) in enumerate(keys)
        ]
        b = [auto[k] for k in keys]
        alpha = solve_bareiss(G, b)
        new_h = {(0, 0): Q(1)} | {k: -v for k, v in zip(keys, alpha) if v}
        new_g = mul(new_h, F)
        new_e = norm(new_h) + norm(new_g)
        require(
            new_e == N + 1 - sum((v * w for v, w in zip(b, alpha))),
            'new_e == N + 1 - sum((v * w for v, w in zip(b, alpha)))',
        )
        shifted_old_h = {(t + N - 1, x + xs[N - 1]): v for (t, x), v in old_h.items()}
        cross = scalar(old_g, shifted_old_h)
        cost = norm(old_h) + 2 * cross
        inherited_g = mul(old_h, F)
        require(
            old_e + cost == norm(old_h) + norm(inherited_g),
            'old_e + cost == norm(old_h) + norm(inherited_g)',
        )
        displacement = dict(new_h)
        for k, v in old_h.items():
            displacement[k] = displacement.get(k, 0) - v
        displacement = {k: v for k, v in displacement.items() if v}
        gain = norm(displacement) + norm(mul(displacement, F))
        require(
            gain >= 0 and old_e + cost - gain == new_e,
            'gain >= 0 and old_e + cost - gain == new_e',
        )
        total_cost += cost
        total_gain += gain
        require(
            new_e == 1 + total_cost - total_gain, 'new_e == 1 + total_cost - total_gain'
        )
        rows.append(
            {
                'N': N,
                'state': str(xs[N - 1]),
                'energy': str(new_e),
                'energy_decimal': float(new_e),
                'multiplier_norm': str(norm(new_h)),
                'cost': str(cost),
                'cost_decimal': float(cost),
                'boundary_cross': str(cross),
                'refund': str(gain),
                'refund_decimal': float(gain),
                'net': str(new_e - old_e),
                'net_decimal': float(new_e - old_e),
                'last_product_time': max((t for t, x in new_g)),
            }
        )
        old_h, old_g, old_e = (new_h, new_g, new_e)
    return {
        'n': str(n),
        'a': a,
        'c': c,
        'N': stop,
        'directions': len(keys),
        'keys': [[t, str(x)] for t, x in keys],
        'rows': rows,
        'total_cost': str(total_cost),
        'total_refund': str(total_gain),
        'total_cost_decimal': float(total_cost),
        'total_refund_decimal': float(total_gain),
        'h': [[t, str(x), str(v)] for (t, x), v in old_h.items()],
        'seconds': time.monotonic() - begun,
    }


def indefiniteness():
    xs = orbit(1, 2)
    h = {(0, 0): 1, (1, 1): -2, (2, 2): 1}
    F1 = {(0, xs[0]): 1}
    F2 = F1 | {(1, xs[1]): 1}
    old = norm(h) + norm(mul(h, F1))
    new = norm(h) + norm(mul(h, F2))
    require(old == 12 and new == 10, 'old == 12 and new == 10')
    return {
        'source': 1,
        'old_prefix': xs[:1],
        'new_prefix': xs,
        'h': [[t, x, v] for (t, x), v in h.items()],
        'old_energy': old,
        'new_energy': new,
        'constant_h_increment': 1,
    }
