"""Do not drop bounded sums merely because the triangle reduces to a pair."""

from shared_exact import need, OUTPUT, UTIL
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import pickle
import sys

from source import DIRECTIONS, strip, MOD2, MOD3, PREC


def run(path):
    with path.open("rb") as fp:
        d, low, hs, *_ = pickle.load(fp)
    ids = [i for i in low if hs[i] < 60]
    top = max(hs[i] for i in ids)
    ls = {i: 1 << (top - hs[i]) for i in ids}
    pairs = [(i, j) for i, j in combinations(ids, 2) if hs[i] == hs[j]]
    values = [ls[i] * (low[i] - low[j]) for i, j in pairs]
    approx = [(v << PREC) // d for v in values]
    res = [(v % MOD2, v % MOD3) for v in values]
    counts = dict(
        same_height_pairs=len(pairs),
        presentations=0,
        bounded_nonstrict=0,
        exact_nonstrict=0,
        zeros=0,
        strict=0,
    )
    first = None
    for a, b in combinations(range(len(pairs)), 2):
        ia, ja = pairs[a]
        ib, jb = pairs[b]
        if hs[ia] == hs[ib] and not set(pairs[a]) & set(pairs[b]):
            continue
        for p, q in DIRECTIONS:
            counts["presentations"] += 1
            r2 = (p * res[a][0] + q * res[b][0]) % MOD2
            r3 = (p * res[a][1] + q * res[b][1]) % MOD3
            if r2 and r3:
                u = r2 & -r2
                while r3 % 3 == 0:
                    r3 //= 3
                    u *= 3
                if abs(p * approx[a] + q * approx[b]) - abs(p) - abs(q) >= u << PREC:
                    counts["bounded_nonstrict"] += 1
                    continue
            vec = {}
            for pair, m in ((pairs[a], p), (pairs[b], q)):
                vec[pair[0]] = vec.get(pair[0], 0) + m
                vec[pair[1]] = vec.get(pair[1], 0) - m
            g = gcd(*vec.values())
            need(g == 1, "degenerate: g == 1")
            value = p * values[a] + q * values[b]
            if not value:
                counts["zeros"] += 1
            elif strip(value) >= d:
                counts["exact_nonstrict"] += 1
            else:
                counts["strict"] += 1
                if first is None:
                    first = dict(
                        pairs=[pairs[a], pairs[b]],
                        multipliers=[p, q],
                        vector=vec,
                        norm_upper_millionths=(strip(value) * 10**6 + d - 1) // d,
                    )
    out = dict(
        low_labels=len(ids),
        counts=counts,
        first=first,
        scope="all two-pair realizations of a degenerate triangle with active labels below height 60; identical pairs reduce to the proved pair alternative",
    )
    path.with_name("degenerate.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out))
