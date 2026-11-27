"""Exact eventual transitions and a bounded, fully specified seed catalog."""

from collections import deque
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product

from .core import need, numerator, trace, transport

LOCKS = [
    ('472/81', '52/81'),
    ('236/81', '26/81'),
    ('59/27', '20/27'),
    ('118/81', '13/81'),
    ('290/81', '80/81'),
    ('145/81', '40/81'),
    ('371/81', '161/81'),
    ('227/27', '125/27'),
    ('454/81', '223/81'),
]


@lru_cache(None)
def basin(u):
    seen, values, bits = {}, [], []
    for step in range(500):
        if u == -1:
            return 'minus_one', step, step - sum(bits)
        if u in seen:
            return 'other_cycle', tuple(values[seen[u] :])
        seen[u] = step
        values.append(u)
        bit = u.numerator % 2
        bits.append(bit)
        u = (3 * u + 1) / 2 if bit else u / 2
    raise ArithmeticError('The stated 500-step basin bound did not resolve a seed')


@lru_cache(None)
def eventual(h):
    lam, mu = h
    record = basin(mu - lam)
    if record[0] != 'minus_one':
        return None
    zeros = record[2]
    lp = 128 * lam / F(3) ** (zeros + 3)
    mp = -1 - lam / F(3) ** (zeros + 3)
    _, bits = trace(mp, 7)
    return 3 ** sum(bits) * lp / 128, (3 ** sum(bits) * mp + numerator(bits)) / 128


def outgoing(h):
    record = basin(h[1] - h[0])
    need(record[0] == 'minus_one', 'all-letter closure leaves the required basin')
    threshold = max(0, record[1] - 1)
    edges = [(a, transport(h, a)[0]) for a in range(threshold)]
    limit = eventual(h)
    for a in (threshold, threshold + 1, threshold + 31):
        need(transport(h, a)[0] == limit, 'eventual formula versus direct transport')
    return edges + [(f'>={threshold}', limit)]


def catalog():
    suffixes = sorted({numerator(b) - 3 ** sum(b) for b in product((0, 1), repeat=7)})
    seeds = set()
    for z in range(7):
        for ns in combinations_with_replacement(range(9), z):
            u = -1 - sum((F(2 ** (j + n), 3**n) for j, n in enumerate(ns)), F(0))
            for s in suffixes:
                lam = (s - 128 * u) / 129
                if lam <= 0 or lam.denominator % 43 == 0:
                    continue
                h = lam, lam + u
                if 131 * h[0] + h[1] > 2:
                    seeds.add(h)
    cycles, failures = set(), 0
    for seed in sorted(seeds):
        h, seen, states = seed, {}, []
        for _ in range(80):
            if h in seen:
                cycle = tuple(states[seen[h] :])
                cycles.add(min(cycle[j:] + cycle[:j] for j in range(len(cycle))))
                break
            seen[h] = len(states)
            states.append(h)
            nxt = eventual(h)
            if nxt is None:
                failures += 1
                break
            h = nxt
        else:
            raise ArithmeticError('An eventual-transition path exceeded 80 states')
    return len(suffixes), len(seeds), sorted(cycles), failures


def closure(root):
    colors, queue = {root: 0}, deque([root])
    while queue:
        h = queue.popleft()
        need(h[0] > 0 and 131 * h[0] + h[1] > 2, 'positive nontrivial chart domain')
        for _, nxt in outgoing(h):
            if nxt not in colors:
                colors[nxt] = 1 - colors[h]
                queue.append(nxt)
            need(colors[nxt] != colors[h], 'all-letter graph fails two-coloring')
        need(len(colors) <= 10000, 'closure exceeded the stated state bound')
    return colors
