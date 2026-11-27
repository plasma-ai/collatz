"""Exact minimax search for two-symbol anticipated native affine embeddings.

The target is a compiler certificate, not a minimum census over source integers.
Every output edge is a complete native parity word, with the source unchanged.
"""

from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from util.native import native_words, source
from util.stateful import strip23, decode

P, Q, A, R = 243, 128, 106, 115
DEN = Q**2


def periodic_data(bits):
    pn = P ** len(bits)
    qn = Q ** len(bits)
    carry = 0
    for i, bit in enumerate(bits):
        carry = P * carry + (A + bit) * Q**i
    return pn - qn, carry


def candidate_sets(umax):
    words = {1: native_words(1), 2: native_words(2)}
    out = []
    counts = []
    for state, period in zip(
        ((0, 0), (0, 1), (1, 0), (1, 1)), ((0,), (0, 1), (1, 0), (1,))
    ):
        resid = source(state)
        D, C = periodic_data(period)
        if not ((D * resid + C) % DEN == 0):
            raise ArithmeticError(
                'Certificate obligation failed: (D * resid + C) % DEN == 0'
            )
        h = (D * resid + C) // DEN
        classes = defaultdict(list)
        for b in words[len(period)]:
            classes[b % D].append(b)
        pool = defaultdict(list)
        for U in range(1, umax + 1):
            for b in classes.get(U * h % D, ()):
                u = F(U, DEN)
                c = (u * C - b) / D
                if not ((u * resid + c).denominator == 1):
                    raise ArithmeticError(
                        'Certificate obligation failed: (u * resid + c).denominator == 1'
                    )
                core, e2, e3 = strip23(U)
                pool[core].append((U, u, c, e2, e3, b))
        out.append(pool)
        counts.append(sum(map(len, pool.values())))
    return out, counts


def edge(s, t, current_bit):
    U, u, c, e2, e3, _ = s
    V, v, d, f2, f3, _ = t
    n = 7 + e2 - f2
    k = 5 + f3 - e3
    if n <= 0 or not 0 <= k <= n:
        return None
    b = 2**n * (v * F(A + current_bit, Q) + d) - 3**k * c
    return decode(n, k, b)


def replay_tuple(row, words):
    for bits in product((0, 1), repeat=7):
        g = source(bits)
        state = 2 * bits[0] + bits[1]
        y = row[state][1] * g + row[state][2]
        if not (y.denominator == 1):
            raise ArithmeticError('Certificate obligation failed: y.denominator == 1')
        y = int(y)
        for j in range(len(bits) - 2):
            nxt = 2 * bits[j + 1] + bits[j + 2]
            for bit in words[state, nxt]:
                if not (y % 2 == int(bit)):
                    raise ArithmeticError(
                        'Certificate obligation failed: y % 2 == int(bit)'
                    )
                y = (3 * y + 1) // 2 if y % 2 else y // 2
            if not ((P * g + A + bits[j]) % Q == 0):
                raise ArithmeticError(
                    'Certificate obligation failed: (P * g + A + bits[j]) % Q == 0'
                )
            g = (P * g + A + bits[j]) // Q
            if not (y == row[nxt][1] * g + row[nxt][2]):
                raise ArithmeticError(
                    'Certificate obligation failed: y == row[nxt][1] * g + row[nxt][2]'
                )
            state = nxt


def certify():
    umax = 153 * DEN // 16
    pools, counts = candidate_sets(umax)
    cores = set(pools[0])
    for p in pools[1:]:
        cores &= set(p)
    checked = 0
    valid = []
    for core in sorted(cores):
        a, b, c, d = (pool[core] for pool in pools)
        for s0 in a:
            for s1 in b:
                e01 = edge(s0, s1, 0)
                checked += 1
                if e01 is None:
                    continue
                for s2 in c:
                    e12 = edge(s1, s2, 0)
                    checked += 1
                    if e12 is None:
                        continue
                    e20 = edge(s2, s0, 1)
                    checked += 1
                    if e20 is None:
                        continue
                    e21 = edge(s2, s1, 1)
                    checked += 1
                    if e21 is None:
                        continue
                    for s3 in d:
                        e13 = edge(s1, s3, 0)
                        checked += 1
                        if e13 is None:
                            continue
                        e32 = edge(s3, s2, 1)
                        checked += 1
                        if e32 is None:
                            continue
                        row = (s0, s1, s2, s3)
                        words = {
                            (0, 0): edge(s0, s0, 0),
                            (0, 1): e01,
                            (1, 2): e12,
                            (1, 3): e13,
                            (2, 0): e20,
                            (2, 1): e21,
                            (3, 2): e32,
                            (3, 3): edge(s3, s3, 1),
                        }
                        if not (all((w is not None for w in words.values()))):
                            raise ArithmeticError(
                                'Certificate obligation failed: all((w is not None for w in words.values()))'
                            )
                        replay_tuple(row, words)
                        valid.append(
                            dict(
                                core=core,
                                U=[s[0] for s in row],
                                u=[str(s[1]) for s in row],
                                c=[str(s[2]) for s in row],
                                words={
                                    str(s) + str(t): w for (s, t), w in words.items()
                                },
                                native_replays=128,
                            )
                        )
    valid.sort(key=lambda z: (max(z['U']), sum(z['U']), z['U']))
    result = dict(
        denominator=DEN,
        numerator_bound=umax,
        maximum_slope_bound='153/16',
        candidate_counts=counts,
        common_cores=len(cores),
        edge_tests=checked,
        embeddings=valid,
    )
    return result
