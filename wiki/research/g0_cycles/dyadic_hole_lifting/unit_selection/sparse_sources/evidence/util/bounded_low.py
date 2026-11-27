"""Complete bounded pair-plus-triangle scan on a specified low-label set.

Both one-label and two-label overlaps are included. Degenerate triangles
give two-pair sums, checked separately in degenerate.py. Every claimed certificate is reconstructed
with its actual primitive coefficient gcd.
"""

from shared_exact import need, OUTPUT, UTIL
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import pickle
import sys
import time

from source import DIRECTIONS, MOD2, MOD3, PREC, strip


def run(data, bound):
    d, low, hs, _, _, info = data
    chosen = [i for i in low if hs[i] < bound]
    top = max(hs[i] for i in chosen)
    ls = {i: 1 << (top - hs[i]) for i in chosen}
    ns = {i: low[i] * ls[i] for i in chosen}
    approx = {i: (n << PREC) // d for i, n in ns.items()}
    residues = {i: (n % MOD2, n % MOD3) for i, n in ns.items()}
    partners = {i: [j for j in chosen if j != i and hs[i] == hs[j]] for i in chosen}
    pairs = {}
    for i in chosen:
        for j in partners[i]:
            pairs[i, j] = (
                approx[i] - approx[j],
                (residues[i][0] - residues[j][0]) % MOD2,
                (residues[i][1] - residues[j][1]) % MOD3,
            )
    counts = Counter()
    first = None
    for triple in combinations(chosen, 3):
        ids = sorted(triple, key=ns.__getitem__)
        a, b, c = [ls[i] for i in ids]
        cs = [b - c, c - a, a - b]
        g = gcd(*cs)
        cs = [v // g for v in cs] if g else [1, -2, 1]
        counts["triangles"] += 1
        if not all(cs):
            counts["degenerate_pair_triangles"] += 1
            continue
        ta = sum(c * approx[i] for i, c in zip(ids, cs))
        tr2 = sum(c * residues[i][0] for i, c in zip(ids, cs)) % MOD2
        tr3 = sum(c * residues[i][1] for i, c in zip(ids, cs)) % MOD3
        terror = sum(abs(c) for c in cs)
        for i in ids:
            for j in partners[i]:
                if j in ids and j < i:
                    continue
                pa, pr2, pr3 = pairs[i, j]
                for p, q in DIRECTIONS:
                    counts["presentations"] += 1
                    r2 = (p * pr2 + q * tr2) % MOD2
                    r3 = (p * pr3 + q * tr3) % MOD3
                    if r2 and r3:
                        unit = r2 & -r2
                        while r3 % 3 == 0:
                            r3 //= 3
                            unit *= 3
                        real = p * pa + q * ta
                        error = 2 * p + abs(q) * terror
                        if abs(real) - error >= unit << PREC:
                            counts["certified_nonstrict_bounds"] += 1
                            continue
                    counts["exact_evaluations"] += 1
                    vec = dict(zip(ids, (q * c for c in cs)))
                    vec[i] += p
                    vec[j] = vec.get(j, 0) - p
                    vec = {k: v for k, v in vec.items() if v}
                    if not vec:
                        counts["zeros"] += 1
                        continue
                    common = gcd(*vec.values())
                    need(
                        strip(common) == 1,
                        "normalization must retain any nonunit divisor",
                    )
                    v = sum(c * ns[k] for k, c in vec.items()) // common
                    if not v:
                        counts["zeros"] += 1
                    elif strip(v) < d:
                        counts["strict"] += 1
                        if first is None:
                            first = dict(
                                triangle=ids,
                                triangle_coefficients=cs,
                                pair=[i, j],
                                multipliers=[p, q],
                                primitive_divisor=common,
                                vector={k: c // common for k, c in vec.items()},
                                norm_upper_millionths=(strip(v) * 10**6 + d - 1) // d,
                            )
                            print(json.dumps({"first_strict": first}), flush=True)
        if counts["triangles"] % 10000 == 0:
            print(json.dumps(dict(counts)), flush=True)
    return dict(
        source=info,
        low_bound=bound,
        low_labels=len(chosen),
        chosen=chosen,
        counts=dict(counts),
        first=first,
    )
