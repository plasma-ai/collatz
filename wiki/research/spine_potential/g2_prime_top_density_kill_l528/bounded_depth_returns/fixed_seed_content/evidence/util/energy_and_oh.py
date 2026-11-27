"""Exact first tests of finite height coverage and difference-energy synchronization."""
from .checks import require
from collections import defaultdict, Counter
from math import gcd, log2
from pathlib import Path
import json
import random

def orbit(z0, length):
    zs = [z0]
    ps = [1]
    es = [0]
    odds = [0]
    for t in range(length):
        z = zs[-1]
        p = ps[-1]
        e = es[-1]
        o = odds[-1]
        if z % 2 == 0:
            z = 3 * z // 2
            p *= 3
            e *= 3
            o += 1
        else:
            z = (z + 1) // 2
            e += 2 ** t
        zs.append(z)
        ps.append(p)
        es.append(e)
        odds.append(o)
    return (zs, ps, es, odds)

def word_data(word):
    t = o = e = 0
    for d in word:
        e = 3 ** d * e + 2 ** (t + d)
        t += d + 1
        o += d
    return (t, o, e)

def energies(zs, odds, begin):
    ds = defaultdict(list)
    for s in range(begin + 1, len(zs)):
        for t in range(begin, s):
            d = zs[s] - zs[t]
            if d:
                ds[d].append((s - t, odds[s] - odds[t], t, s))
    repeats = sum((len(v) * (len(v) - 1) for v in ds.values()))
    aligned = content_aligned = 0
    for d, rows in ds.items():
        counts = Counter(((ell, o) for ell, o, *_ in rows))
        for (ell, o), count in counts.items():
            if count >= 2:
                aligned += count * (count - 1)
                if gcd(3 ** o - 2 ** ell, d) > 1:
                    content_aligned += count * (count - 1)
    return dict(nontrivial_difference_energy=repeats, aligned_energy=aligned, aligned_energy_with_content_gt_one=content_aligned)

def energy_test():
    zs, ps, es, odds = orbit(10, 6)
    require(zs == [10, 15, 8, 12, 18, 27, 14], 'energy_and_oh.py:90: zs == [10, 15, 8, 12, 18, 27, 14]')
    require(zs[3] - zs[0] == zs[6] - zs[3] == 2, 'energy_and_oh.py:91: zs[3] - zs[0] == zs[6] - zs[3] == 2')
    require(odds[3] - odds[0] == odds[6] - odds[3] == 2, 'energy_and_oh.py:92: odds[3] - odds[0] == odds[6] - odds[3] == 2')
    for t, s in [(0, 3), (3, 6)]:
        A = 3 ** (odds[s] - odds[t]) - 2 ** (s - t)
        Ew = (es[s] - 3 ** (odds[s] - odds[t]) * es[t]) // 2 ** t
        require(gcd(A, Ew) == gcd(A, 2) == 1, 'energy_and_oh.py:96: gcd(A, Ew) == gcd(A, 2) == 1')
    samples = []
    rng = random.Random(1701)
    for z0 in range(2, 4097):
        zs, _, _, odds = orbit(z0, 256)
        end = next((i for i in range(1, len(zs)) if zs[i] < z0), len(zs) - 1)
        start = z0.bit_length()
        if end < max(30, 2 * start):
            continue
        z = zs[:end + 1]
        o = odds[:end + 1]
        if len(set(z)) != len(z):
            continue
        actual = energies(z, o, start)
        n = end - start + 1
        lo = min(z[start:])
        hi = max(z[start:])
        random_values = rng.sample(range(lo, hi + 1), n)
        rr = Counter((random_values[s] - random_values[t] for s in range(n) for t in range(s)))
        random_extra = sum((c * (c - 1) for c in rr.values()))
        samples.append(dict(z0=z0, start=start, end=end, range=hi - lo, **actual, random_nontrivial_energy=random_extra))
        if len(samples) == 8:
            break
    return dict(exact_local_counterexample=dict(z0=10, values=[10, 15, 8, 12, 18, 27, 14], factors=['101', '110'], increment=2, A=1, contents=[1, 1]), samples=samples, scope='The eight glides share tails and are correlated diagnostics, not eight independent samples. The local equal-difference/equal-multiplier inference is false. No slow-growth exclusion or universal energy-to-content bound is proved.')
