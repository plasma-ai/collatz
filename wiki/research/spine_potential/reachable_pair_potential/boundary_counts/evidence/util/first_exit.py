from .checks import require

"""All first exits of [1,2^k], with no cutoff beyond that exact boundary."""
from array import array
import argparse
import json
import math

def census(k, multiplier, sign):
    N = 1 << k
    parent = array('I', [0]) * (N + 1)
    deg = array('I', [0]) * (N + 1)
    count = array('Q', [1]) * (N + 1)
    minimum = array('I', range(N + 1))
    depth = array('I', [0]) * (N + 1)
    roots = []
    for y in range(1, N + 1):
        z = (multiplier * y + sign) // 2 if y & 1 else y // 2
        require(z > 0, 'exact obligation failed')
        if z <= N:
            parent[y] = z
            deg[z] += 1
        else:
            roots.append(y)
    order = array('I', (y for y in range(1, N + 1) if deg[y] == 0))
    i = 0
    while i < len(order):
        y = order[i]
        z = parent[y]
        if z:
            count[z] += count[y]
            minimum[z] = min(minimum[z], minimum[y])
            depth[z] = max(depth[z], depth[y] + 1)
            deg[z] -= 1
            if not deg[z]:
                order.append(z)
        i += 1
    require(all((deg[p] == 0 for p in roots)), 'exact obligation failed')
    total = sum((count[p] for p in roots))
    second = sum((count[p] ** 2 for p in roots))
    third = sum((count[p] ** 3 for p in roots))
    require(total <= N, 'exact obligation failed')
    best = max(roots, key=lambda p: count[p])
    if k <= 12:
        direct = {p: 0 for p in roots}
        for y in range(1, N + 1):
            x, seen = (y, set())
            while x <= N and x not in seen:
                seen.add(x)
                z = (multiplier * x + sign) // 2 if x & 1 else x // 2
                if z > N:
                    direct[x] += 1
                x = z
        require(all((direct[p] == count[p] for p in roots)), 'exact obligation failed')
    return dict(k=k, multiplier=multiplier, sign=sign, S1=total, S2=second, S3=third, max_count=count[best], root=best, min_source=minimum[best], max_passage_to_root=depth[best], maximum_depth=max((depth[p] for p in roots)), exponents=[math.log2(v) / k for v in (count[best], second, third)])
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('k', type=int, nargs='+')
    p.add_argument('--multiplier', type=int, default=3)
    p.add_argument('--sign', type=int, default=1)
    args = p.parse_args()
    for k in args.k:
        print(json.dumps(census(k, args.multiplier, args.sign)), flush=True)
