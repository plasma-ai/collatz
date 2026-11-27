"""Deterministic finite domains, not a reduction of the universal suppliers."""

import random
from collections import Counter
from itertools import combinations, product
from math import gcd

from .arithmetic import core, inspect, norm, normalize, numerators, primitive, require, stabilize


def necklaces():
    count = 0
    for k in range(2, 15):
        for total in range(k+1, 2*k):
            if not 3**k < 2**total or 2**total*3**k > 10**k:
                continue
            for cuts in combinations(range(1, total), k-1):
                ss = (0,)+cuts+(total,)
                w = tuple(ss[i+1]-ss[i] for i in range(k))
                if any(w[j:]+w[:j] <= w for j in range(1, k)):
                    continue
                d, ns = numerators(w)
                if min(ns) < 3*d:
                    continue
                row = inspect(w)
                require(row['entry_pair'] < d and row['stable_pair'] < d,
                        f'finite primitive necklace bound: {w}')
                count += 1
    require(count == 30424, 'complete K<=14 minimum-three primitive necklace domain')
    return count


def cycles(c, cap):
    done = bytearray(cap//2+1)
    for start in range(1, cap+1, 2):
        if done[start//2]:
            continue
        path, positions = [], {}
        n = start
        while n <= cap and not done[n//2] and n not in positions:
            positions[n] = len(path)
            path.append(n)
            z = 3*n+c
            n = z//(z & -z)
        if n in positions:
            values = path[positions[n]:]
            if min(values) >= 3*c and gcd(values[0], c) == 1:
                word = [((3*v+c) & -(3*v+c)).bit_length()-1 for v in values]
                yield values, word
        for v in path:
            done[v//2] = 1


def rational_cycles():
    counts = Counter()
    for c in range(1, 3002, 2):
        if c % 3 == 0:
            continue
        for values, word in cycles(c, 300000):
            require(len(word) <= 200 and primitive(word), 'degree bound and primitive cycle')
            w, eps, f = normalize(word)
            d, ns = numerators(w)
            g = gcd(d, ns[0])
            require(d//g == c, 'exact reduced denominator')
            # Stop early only after obtaining a proved upper bound for H2.
            h, _ = stabilize(f, eps)
            common = 0
            used = 0
            for t in range(2):
                common = gcd(common, core(norm(h, eps)), core(norm(h, eps, added=True)))
                used = t+1
                if common < d:
                    break
                h, _ = stabilize([2*z for z in h], eps)
            if common >= d:
                common = gcd(common, core(norm(f, eps, added=True)))
            require(common % g == 0 and common < d, f'finite H2 bound: {word}')
            row = inspect(word)
            require(row['entry_pair'] < d and row['stable_pair'] < d,
                    f'finite rational opposite-anchor bound: {word}')
            counts[used] += 1
    require(dict(counts) == {1: 224, 2: 24}, 'complete bounded rational cycle domain')
    return dict(counts)


def block_perturbations():
    rng = random.Random(250627)
    expected = {6: (64, 10, 6, 48), 12: (4096, 76, 96, 3924),
                24: (448, 3, 7, 438), 36: (472, 3, 11, 458)}
    rows = []
    for size in (6, 12, 24, 36):
        if size <= 12:
            proposals = list(product((0, 1), repeat=size))
        else:
            proposals = [tuple(rng.randrange(2) for _ in range(size)) for _ in range(400)]
            for defects in (1, 2, 3, 4):
                for gap in range(size//2):
                    selected = {(gap*j) % size for j in range(defects)}
                    proposals.append(tuple(int(j not in selected) for j in range(size)))
        repeated, below, admitted = 0, 0, 0
        for bits in proposals:
            word = sum(([3, 1, 1] if b else [2, 2, 1] for b in bits), [])
            if not primitive(word):
                repeated += 1
                continue
            d, ns = numerators(word)
            if min(ns) < 3*d:
                below += 1
                continue
            row = inspect(word)
            require(row['entry_pair'] < d and row['stable_pair'] < d,
                    f'finite primitive block perturbation: {bits}')
            admitted += 1
        counts = (len(proposals), repeated, below, admitted)
        require(counts == expected[size], 'specified deterministic block domain')
        rows.append((size, counts))
        print(f'block domain {size}: {counts}', flush=True)
    return rows
