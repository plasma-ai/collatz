"""Full canonical norm scan on explicitly bounded low labels.

Only compact serialized norm keys are kept; every successful gap is replayed
with literal annular coefficients. Scope excludes triples with a high label.
"""

from shared_exact import need, OUTPUT, UTIL
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import pickle
import resource
import sys
import time
import tracemalloc

from source import strip


def run(data, bound):
    d, low, hs, _, _, info = data
    chosen = [i for i in low if hs[i] < bound]
    top = max(hs[i] for i in chosen)
    ls = {i: 1 << (top - hs[i]) for i in chosen}
    ns = {i: n * ls[i] for i, n in low.items() if i in ls}

    def presentation(triple):
        ids = sorted(triple, key=ns.__getitem__)
        a, b, c = [ls[i] for i in ids]
        cs = [b - c, c - a, a - b]
        g = gcd(*cs)
        cs = [v // g for v in cs] if g else [1, -2, 1]
        v = sum(c * ns[i] for i, c in zip(ids, cs))
        return ids, cs, v

    norms = {}
    count = zeros = strict = 0
    smallest = None
    small_witness = None
    for triple in combinations(chosen, 3):
        ids, cs, v = presentation(triple)
        count += 1
        if not v:
            zeros += 1
            continue
        s = strip(v)
        if s < d:
            strict += 1
            if small_witness is None:
                small_witness = dict(ids=ids, cs=cs)
        if smallest is None or s < smallest:
            smallest = s
        key = str((s << 32) // d) + ":" + str(hash(s))
        if key not in norms:
            norms[key] = triple
        else:
            old = strip(presentation(norms[key])[2])
            need(old == s, "key collision: refine before claiming coverage")
        if count % 10000 == 0:
            print(
                json.dumps(
                    {
                        "triangles": count,
                        "distinct": len(norms),
                        "rss": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                    }
                ),
                flush=True,
            )
            if tracemalloc.is_tracing():
                print(
                    [
                        str(st)
                        for st in tracemalloc.take_snapshot().statistics("lineno")[:4]
                    ],
                    flush=True,
                )
    ordered = sorted(norms, key=lambda key: int(key.split(":")[0]))
    gaps = []
    for a, b in zip(ordered, ordered[1:]):
        if int(b.split(":")[0]) - int(a.split(":")[0]) > (2 << 32):
            continue
        va, vb = strip(presentation(norms[a])[2]), strip(presentation(norms[b])[2])
        delta = abs(vb - va)
        if 0 < delta < 2 * d:
            ia, ca, _ = presentation(norms[a])
            ib, cb, _ = presentation(norms[b])
            gaps.append(
                dict(
                    triangles=[ia, ib],
                    coefficients=[ca, cb],
                    norm_gap_upper_millionths=(delta * 10**6 + d - 1) // d,
                )
            )
    return dict(
        source=info,
        low_bound=bound,
        chosen=chosen,
        presentations=count,
        zeros=zeros,
        distinct_norms=len(norms),
        strict_presentations=strict,
        strict_witness=small_witness,
        gap_count=len(gaps),
        gap_witnesses=gaps[:20],
        least_norm_upper_millionths=(smallest * 10**6 + d - 1) // d,
    )
