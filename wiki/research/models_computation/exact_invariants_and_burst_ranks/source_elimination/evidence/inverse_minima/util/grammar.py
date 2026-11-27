"""Exact author evidence: grammar."""
from util.common import require, output_folder

OUT = output_folder('grammar')
'Compare the complete rank-child grammar with literal inverse search.'
from functools import lru_cache
from math import inf
from pathlib import Path
import json
from util.parent_checks import canonical, coordinates, endpoint, parent

def children(r):
    i, w = coordinates(r)
    result = []
    if r % 3 == 2:
        result.append((canonical(2 * r - 1), 1))
    for j in range(i):
        result.append((canonical(2 ** (i - j + 2) * 3 ** j * w - 2), 2))
    require(len({q for q, _ in result}) == len(result), 'len({q for q, _ in result}) == len(result)')
    for q, cost in result:
        require(parent(q) == (r, cost), 'parent(q) == (r, cost)')
    return result

@lru_cache(None)
def minimum(d, r):
    return min([r] + [minimum(d - cost, q) for q, cost in children(r) if cost <= d])

@lru_cache(None)
def literal(d, z):
    chain = [z]
    while chain[-1] % 3 == 2:
        chain.append((2 * chain[-1] - 1) // 3)
    candidates = [q + 1 for q in chain if q % 2]
    if d:
        candidates += [literal(d - 1, 2 * q) for q in chain]
    return min(candidates, default=inf)

def main():
    count = 0
    for r in range(2, 201, 2):
        if r % 3 == 0:
            continue
        for d in range(7):
            a, b = (minimum(d, r), literal(d, endpoint(r)))
            require(a == b, (r, d, a, b))
            count += 1
    path = [104]
    cost = 0
    while path[-1] != 112:
        p, c = parent(path[-1])
        path.append(p)
        cost += c
    require(path == [104, 176, 446, 112] and cost == 4, 'path == [104, 176, 446, 112] and cost == 4')
    require(minimum(4, 112) == 104, 'minimum(4, 112) == 104')
    persistence = 0
    for r in range(2, 201, 2):
        if r % 3 == 0:
            continue
        p, c = parent(r)
        for d in range(6):
            require(minimum(d + c, p) <= minimum(d, r), 'minimum(d + c, p) <= minimum(d, r)')
            persistence += 1
    result = {'literal_comparisons': count, 'persistence_checks': persistence, 'calibration_parent_path': path, 'calibration_even_cost': cost, 'calibration_M4_112': minimum(4, 112), 'minimum_cache': str(minimum.cache_info()), 'literal_cache': str(literal.cache_info())}
    (OUT / 'grammar.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
