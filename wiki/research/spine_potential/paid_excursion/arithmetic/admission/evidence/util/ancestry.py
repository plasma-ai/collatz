"""Exact first test of paying primitive rank by distinct smaller ancestors.

This is a finite certified graph, not a test of the all-integer price.
Every source in range must dip within the cap.  No floating signs are used.
"""

from fractions import Fraction as F
from pathlib import Path
import json

LIMIT = 8192
CAP = 4000
parents = [[] for _ in range(LIMIT + 1)]
depth = [0] * (LIMIT + 1)
ancestors = [0] * (LIMIT + 1)
best_parent = [None] * (LIMIT + 1)
edges = steps = 0

for source in range(1, LIMIT + 1):
    x, p, q = source, 1, 1
    rp, rq = 0, 1
    word = ""
    for u in range(1, CAP + 1):
        bit = x & 1
        word += str(bit)
        if bit:
            x = (3 * x + 1) // 2
            p *= 3
        else:
            x //= 2
        q *= 2
        steps += 1
        if p < q:
            break
        if rp == 0 or p * rq < rp * q:
            rp, rq = p, q
            if x <= source:
                raise RuntimeError("positive primitive edge must increase")
            if x <= LIMIT:
                parents[x].append((source, word))
                ancestors[x] |= ancestors[source] | (1 << source)
                if depth[source] + 1 > depth[x]:
                    depth[x] = depth[source] + 1
                    best_parent[x] = (source, word)
                edges += 1
    else:
        raise RuntimeError(f"source {source} reached cap")


def chain(endpoint):
    out = []
    while best_parent[endpoint] is not None:
        source, word = best_parent[endpoint]
        out.append({"source": source, "endpoint": endpoint, "word": word,
                    "parent_count": len(parents[endpoint]),
                    "ancestor_count": ancestors[endpoint].bit_count(),
                    "depth": depth[endpoint]})
        endpoint = source
    return list(reversed(out))


prices = [(F(8, 5)**depth[z] / (ancestors[z].bit_count() + 1), z)
          for z in range(1, LIMIT + 1)]
worst_ratio, worst = max(prices)
unary = [0] * (LIMIT + 1)
for z in range(1, LIMIT + 1):
    if len(parents[z]) == 1:
        unary[z] = unary[parents[z][0][0]] + 1
long_unary = max(range(1, LIMIT + 1), key=lambda z: unary[z])

# Does an extra branch duplicate a substantial part of the deepest ancestry?
# On a graph with merges, two parent ancestor sets need not be disjoint.
merge_witness = None
small_side = None
for z in range(1, LIMIT + 1):
    ps = sorted(parents[z], key=lambda item: depth[item[0]], reverse=True)
    if len(ps) < 2:
        continue
    a, wa = ps[0]
    for b, wb in ps[1:]:
        intersection = (ancestors[a] | (1 << a)) & (ancestors[b] | (1 << b))
        if intersection and merge_witness is None:
            common = (intersection & -intersection).bit_length() - 1
            merge_witness = {"endpoint": z, "parents": [a, b],
                             "words": [wa, wb], "shared_ancestor": common}
        if depth[a] >= 8 and depth[b] <= 1 and small_side is None:
            small_side = {"endpoint": z, "parents": [a, b],
                          "parent_depths": [depth[a], depth[b]],
                          "words": [wa, wb]}

out = {"complete_endpoint_limit": LIMIT, "source_cap": CAP,
       "literal_steps": steps, "edges": edges,
       "worst_ancestor_count_price": {"endpoint": worst,
          "depth": depth[worst], "ancestors_including_endpoint": ancestors[worst].bit_count()+1,
          "ratio": str(worst_ratio), "chain": chain(worst)},
       "longest_unary_suffix": {"endpoint": long_unary, "length": unary[long_unary],
                                "chain": chain(long_unary)[-unary[long_unary]:]},
       "overlapping_parent_trees": merge_witness,
       "shallow_side_branch": small_side,
       "rank_2308": {"depth": depth[2308],
                     "ancestors": ancestors[2308].bit_count()+1}}
(Path(__file__).resolve().parents[1] / "output" / "ancestry.json").write_text(json.dumps(out, indent=2)+"\n")
