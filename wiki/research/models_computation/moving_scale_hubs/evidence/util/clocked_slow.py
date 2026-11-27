"""First tests of lingering-orbit amplification and near-critical words.

These are finite integer statements, not divergent-orbit certificates.
"""

from __future__ import annotations

import json


def step(n, q, c):
    return n // 2 if n % 2 == 0 else (q * n + c) // 2


def critical_word(q, length):
    k = 0
    qp = 1
    bits = []
    for j in range(1, length + 1):
        old = k
        while qp < 1 << j:
            k += 1
            qp *= q
        bits.append(k - old)
    return bits


def realize(q, c, bits):
    r = 0
    for j, bit in enumerate(bits):
        v = r
        for _ in range(j):
            v = step(v, q, c)
        if v % 2 != bit:
            r += 1 << j
    n = r + (1 << len(bits))
    v = n
    trace = [v]
    for j, bit in enumerate(bits):
        if not v % 2 == bit:
            raise ValueError('v % 2 == bit')
        v = step(v, q, c)
        trace.append(v)
        if not 2 * n - q * (j + 1) <= 2 * v <= 2 * q * n + q * (j + 1):
            raise ValueError('2 * n - q * (j + 1) <= 2 * v <= 2 * q * n + q * (j + 1)')
        if not v > 0:
            raise ValueError('v > 0')
    return dict(
        q=q,
        c=c,
        length=len(bits),
        start=str(n),
        residue=str(r),
        end=str(v),
        minimum=str(min(trace)),
        maximum=str(max(trace)),
        distinct=len(set(trace)) == len(trace),
        odd_steps=sum(bits),
    )


def nested_sets():
    roots = [27, 41, 62, 31, 47, 71]
    sets = {b: set() for b in roots}
    for n in range(1, 4097):
        seen = set()
        v = n
        while v not in seen:
            seen.add(v)
            if v in sets:
                sets[v].add(n)
            v = step(v, 3, 1)
        if 1 not in seen:
            raise ValueError('1 in seen')
    for b, bp in zip(roots, roots[1:]):
        if not sets[b] <= sets[bp]:
            raise ValueError('sets[b] <= sets[bp]')
    return dict(
        cutoff=4096,
        roots=roots,
        sizes=[len(sets[b]) for b in roots],
        sum_sizes=sum(len(s) for s in sets.values()),
        union_size=len(set.union(*sets.values())),
        intersection_size=len(set.intersection(*sets.values())),
    )


def run_checks():
    result = {'critical_words': [], 'nested': nested_sets()}
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        for length in (32, 64, 128, 256):
            result['critical_words'].append(realize(q, c, critical_word(q, length)))
    print(json.dumps(result))
