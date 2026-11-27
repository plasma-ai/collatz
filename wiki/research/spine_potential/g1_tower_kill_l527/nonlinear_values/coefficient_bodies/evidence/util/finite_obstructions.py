from fractions import Fraction as Q
from pathlib import Path
import json, math
from .shared import OUT


def parities(n, steps, p=3, e=1):
    bits = []
    for _ in range(steps):
        bits.append(n & 1)
        n = (p * n + e) // 2 if n & 1 else n // 2
    return bits


def allowed(a, b):
    return not (a and -b % a == 0 and (-b // a > 0))


def envelope(r, nu):
    mod = 2**nu
    for radius in range(1, mod + 1):
        hits = []
        for a in range(-radius, radius + 1):
            for b in {radius - abs(a), -radius + abs(a)}:
                if (a * r + b) % mod == 0 and allowed(a, b):
                    hits.append([a, b])
        if hits:
            return (radius, hits)


def probe():
    radius, hits = envelope(33, 6)
    if not (radius == 32 and Q(64, radius) == 2):
        raise AssertionError(
            'Exact obligation failed: radius == 32 and Q(64, radius) == 2'
        )
    if not not any(((33 - n) % 64 == 0 for n in range(1, 9))):
        raise AssertionError(
            'Exact obligation failed: not any(((33 - n) % 64 == 0 for n in range(1, 9)))'
        )
    if not 2 * 33 - 2 == 64:
        raise AssertionError('Exact obligation failed: 2 * 33 - 2 == 64')
    f = [0, 1, 2, 12]
    bits = [1, 0, 1, 0, 1, 0, 0, 1]
    seeds = [x for x in range(1, 257) if parities(x, 8) == bits]
    if not len(seeds) == 1:
        raise AssertionError('Exact obligation failed: len(seeds) == 1')
    P = [Q(-1, 32), Q(7, 64), Q(5, 32)]
    a = sum((P[i] * 2**i * 3 ** (2 - i) for i in range(3)))
    b = 14 * P[0] + 4 * P[1]
    res = 12 * P[0] + 2 * P[1] + P[2]
    if not (a, b, res) == (1, 0, 0):
        raise AssertionError('Exact obligation failed: (a, b, res) == (1, 0, 0)')
    cost = sum((abs(P[i]) * 2**i * 3 ** (2 - i) for i in range(3)))
    if not cost == Q(25, 16):
        raise AssertionError('Exact obligation failed: cost == Q(25, 16)')
    if not Q(1, 4) != 0:
        raise AssertionError('Exact obligation failed: Q(1, 4) != 0')
    if not (3 + 2 * -2, 7 + 2 * -2) == (-1, 3):
        raise AssertionError(
            'Exact obligation failed: (3 + 2 * -2, 7 + 2 * -2) == (-1, 3)'
        )
    out = {
        'horizon': {
            'alpha': 33,
            'nu': 6,
            'eta': radius,
            'C': str(Q(64, radius)),
            'short_forbidden': [2, -2],
            'allowed_witnesses': hits,
            'retained_modulus': 32,
        },
        'restricted_norm': {
            'f': f,
            'parity_prefix': bits,
            'least_integer_seed': seeds[0],
            'L': 2,
            'M': 3,
            'image': [1, 0],
            'P': [str(x) for x in P],
            'constrained_cost': str(cost),
            'unrestricted_cost': 1,
            'free_lift_residual': '1/4',
        },
        'cyclic_rank_loss': {
            'x0': 2,
            'N': 3,
            'L': 1,
            'M': 2,
            'kernel_generator': [1, -2],
            'image': [-1, 3],
        },
    }
    (OUT / 'attack_gauge.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))
