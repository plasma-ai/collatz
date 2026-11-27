"""Exact scope attacks and cross-return tests. No infinite-orbit inference.

All numerical orbit work uses one source per case. Formal words are explicitly
labelled and their changing finite realizers are never treated as one source.
"""

from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import json
import sys


HERE = Path(__file__).resolve().parent


from checks import require


def v2(n):
    require(n > 0, 'positive valuation argument')
    return (n & -n).bit_length() - 1


def orbit(n, N, a=3, c=1):
    xs = [n]
    for _ in range(N - 1):
        x = xs[-1]
        xs.append(x // 2 if x % 2 == 0 else (a * x + c) // 2)
    return xs


def affine(bits, a=3, c=1):
    scale, toll = 1, 0
    for t, bit in enumerate(bits):
        if bit:
            scale *= a
            toll = a * toll + c * (1 << t)
    return scale, toll


def depths(xs, a=3, c=1):
    return [v2((a - 2) * x + c) for x in xs]


def block_starts(ds):
    return [t for t, d in enumerate(ds) if d and (t == 0 or not ds[t - 1])]


def core_test(xs):
    ds = depths(xs)
    starts = block_starts(ds)
    out = []
    for i, j in zip(starts, starts[1:]):
        d, dp = ds[i], ds[j]
        g = j - i - d
        bits = [x % 2 for x in xs[i + d : j]]
        scale, toll = affine(bits)
        o = sum(bits)
        z, zp = (xs[i] + 1) >> d, (xs[j] + 1) >> dp
        modulus = 1 << (g + dp)
        residue = (pow(3 ** (o + d), -1, modulus) * (scale - toll - (1 << g))) % modulus
        require(z % modulus == residue, 'core congruence')
        require(
            (1 << (g + dp)) * zp == 3 ** (o + d) * z + toll + (1 << g) - scale,
            'complete integer core equation',
        )
        out.append(
            {
                'start': i,
                'next': j,
                'd': d,
                'g': g,
                'next_depth': dp,
                'core': z,
                'modulus': modulus,
                'residue': residue,
                'pin_margin': g + dp - z.bit_length(),
                'exact_pin': z < modulus,
            }
        )
    return out


def collisions(xs):
    out = []
    for p in range(1, len(xs)):
        groups = defaultdict(list)
        for i in range(len(xs) - p):
            groups[xs[i + p] - xs[i]].append(i)
        for delta, starts in groups.items():
            if len(starts) > 1:
                out.append(
                    {
                        'p': p,
                        'delta': delta,
                        'starts': starts,
                        'pairs': [[xs[t], xs[t + p]] for t in starts],
                    }
                )
    return out


def source_cases():
    out = []
    for n, N in [(9, 11), (27, 60), (97, 50), (14, 13), (65535, 60), (255, 31)]:
        xs = orbit(n, N)
        require(len(set(xs)) == N, 'declared distinct-state prefix')
        cs = collisions(xs)
        cores = core_test(xs)
        pinned = {r['start'] for r in cores if r['exact_pin']}
        pinned_collisions = [r for r in cs if len(set(r['starts']) & pinned) >= 2]
        out.append(
            {
                'n': n,
                'N': N,
                'distinct': True,
                'X': sum(len(r['starts']) * (len(r['starts']) - 1) for r in cs),
                'cores': cores,
                'collisions': cs,
                'two_pinned_starts': pinned_collisions,
            }
        )
    require(out[0]['X'] > 0, 'cross-window collisions before any cycle')
    require(
        any(
            r['p'] == 8 and r['delta'] == 1 and r['starts'] == [0, 2]
            for r in out[0]['two_pinned_starts']
        ),
        'cross-window collision with two exactly pinned cores',
    )
    return out


def word_family(m):
    bits, anchors = [], []
    for i in range(1, m + 1):
        anchors.append(len(bits))
        bits += [1] * (2 * i) + [0] + [1, 0] * (i - 1) + [0]
    return bits, anchors


def formal_test():
    # d_i=2i, gap_i=0(10)^(i-1)0. g_i=2i and odd count in gap i-1.
    bits, anchors = word_family(24)
    ds = [0] * len(bits)
    for t in range(len(bits) - 1, -1, -1):
        ds[t] = (1 + (ds[t + 1] if t + 1 < len(bits) else 0)) if bits[t] else 0
    rows = []
    for i, t in enumerate(anchors[:-1], 1):
        require(t == 2 * i * (i - 1), 'anchor time')
        require(ds[t] == 2 * i, 'depth')
        # Later anchors have decreasing scores for i>=1; next anchor dominates
        # all future anchors. A finite prefix through anchor 24 tests the formula.
        next_score = 3 * ds[anchors[i]] - 2 * anchors[i]
        pds = [
            j
            for j in range(t, anchors[i])
            if 3 * ds[j] - 2 * j >= max(3 * ds[k] - 2 * k for k in range(j, len(ds)))
        ]
        require(all(j < t + 2 * i for j in pds), 'no shallow-gap pd times')
        expected = [t + q for q in range(2 * i) if 5 * q <= 8 * i - 6]
        require(pds == expected, 'pd interval formula')
        rows.append(
            {
                'i': i,
                'time': t,
                'pd_depth_min': min(ds[j] for j in pds),
                'gap': 2 * i,
                'next_depth': 2 * (i + 1),
                'odds_before': sum(bits[:t]),
                'next_score': next_score,
            }
        )
    # One positive ordinary source realizes each complete finite word, separately.
    realizers = []
    for m in (2, 4, 8, 12):
        bb, aa = word_family(m)
        scale, toll = affine(bb)
        mod = 1 << len(bb)
        n = (-toll * pow(scale, -1, mod)) % mod
        require(n > 0, 'positive finite source')
        xs = orbit(n, len(bb) + 1)
        require([x % 2 for x in xs[:-1]] == bb, 'full finite word compatibility')
        margins = []
        for i, t in enumerate(aa[:-1], 1):
            z = (xs[t] + 1) >> (2 * i)
            margins.append(4 * i + 2 - z.bit_length())
        realizers.append(
            {
                'blocks': m,
                'word_length': len(bb),
                'source': str(n),
                'source_bits': n.bit_length(),
                'pin_margins': margins,
            }
        )
    return {
        'pd_formula': rows,
        'finite_realizers': realizers,
        'standing': 'formal H1 family; no common ordinary source asserted',
    }


def lemma_w():
    count = 0
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        for n in range(1, 300):
            if (a - 2) * n + c == 0:
                continue
            d = v2((a - 2) * n + c)
            xs = orbit(n, d + 2, a, c)
            require(all(x % 2 for x in xs[:d]), 'odd run')
            require(xs[d] % 2 == 0, 'exact odd exit')
            D = (2 - a) * n - c
            require(
                D == -((a - 2) * n + c) and D % (1 << d) == 0, 'period-one divisibility'
            )
            require(abs(D) >= 1 << d, 'archimedean height pays run')
            count += 1
    return {'cases': count, 'parameters': [[3, 1], [3, -1], [5, 1]]}
