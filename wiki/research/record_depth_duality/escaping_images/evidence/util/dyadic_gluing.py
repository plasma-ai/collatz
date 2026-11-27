"""Exact two-cut forest gluing, with roots attached to native lower leaves.

The finite reconstruction includes absorbed components and new cycles.
It never assumes Collatz convergence beyond either finite interval.
"""
from .common import require
from array import array
from collections import Counter, deque
from pathlib import Path
import json
import sys
from .forest import forest, native

def predecessors(a, c, v, Y):
    out = [2 * v] if 2 * v < Y else []
    if (2 * v - c) % a == 0:
        w = (2 * v - c) // a
        if 0 < w < Y:
            out.append(w)
    return out

def first_lower_or_exit(a, c, x, Y, start_root=False):
    steps = 0
    if start_root:
        x = native(a, c, x)
        steps = 1
        require(x >= Y, 'certificate obligation')
    while Y <= x < 2 * Y:
        x = native(a, c, x)
        steps += 1
        require(steps <= 3, 'certificate obligation')
    return (x, steps)

def run(q, a=3, c=1, lower=None, upper=None):
    Y = 1 << q - 1
    st, h, deep, queue, ranks = lower if lower is not None else forest(a, c, Y)
    root = array('I', [0]) * Y
    distance = array('I', [0]) * Y
    roots = []
    for x in reversed(queue):
        z = native(a, c, x)
        if z >= Y:
            root[x] = x
            roots.append(x)
        else:
            root[x] = root[z]
            distance[x] = distance[z] + 1
    edges = {}
    for r in roots:
        v, t = first_lower_or_exit(a, c, r, Y, True)
        if v >= 2 * Y:
            edges[r] = ('exit', 0, t, 0, t)
        else:
            require(not predecessors(a, c, v, Y), (a, c, q, r, v))
            if st[v] == 3:
                edges[r] = ('graft', root[v], t + distance[v], v, t)
            else:
                edges[r] = ('absorbed', 0, t, v, t)
    state = {r: 0 for r in roots}
    cycle_roots = []
    for r in roots:
        if state[r]:
            continue
        chain = []
        x = r
        while state[x] == 0:
            state[x] = 1
            chain.append(x)
            kind, dest, *_ = edges[x]
            if kind != 'graft':
                outcome = 3 if kind == 'exit' else 2
                break
            x = dest
        else:
            outcome = 3 if state[x] == 3 else 2
            if state[x] == 1:
                cycle_roots.append(chain[chain.index(x):])
        for v in chain:
            state[v] = outcome
    tau = {}
    for r in roots:
        if state[r] != 3 or r in tau:
            continue
        chain = []
        x = r
        while x not in tau:
            chain.append(x)
            kind, dest, weight, *_ = edges[x]
            if kind == 'exit':
                tau[x] = weight
                break
            require(kind == 'graft', 'certificate obligation')
            x = dest
        for v in reversed(chain):
            if v not in tau:
                kind, dest, weight, *_ = edges[v]
                tau[v] = weight + tau[dest]
    predicted_max = max((h[r] + tau[r] for r in roots if state[r] == 3), default=0)
    top_state = bytearray(Y)
    initial_returns = []
    for x in range(Y, 2 * Y):
        v, t = first_lower_or_exit(a, c, x, Y)
        if v >= 2 * Y:
            top_state[x - Y] = 3
            predicted_max = max(predicted_max, t)
        elif st[v] == 3 and state[root[v]] == 3:
            top_state[x - Y] = 3
            predicted_max = max(predicted_max, t + distance[v] + tau[root[v]])
            initial_returns.append((v, t))
        else:
            top_state[x - Y] = 2
    full = upper if upper is not None else forest(a, c, 2 * Y)
    fs, fh, fd, fq, franks = full
    require(predicted_max == len(franks) - 1, 'certificate obligation')
    for x in range(1, Y):
        require((fs[x] == 3) == (st[x] == 3 and state[root[x]] == 3), 'certificate obligation')
    require(fs[Y:] == top_state, 'certificate obligation')
    updates = 0
    if q <= 16:
        gh = array('I', h)

        def raise_path(v, value):
            nonlocal updates
            while v < Y and value > gh[v]:
                gh[v] = value
                updates += 1
                v = native(a, c, v)
                value += 1
        for v, t in initial_returns:
            raise_path(v, t)
        indegree = {r: 0 for r in roots if state[r] == 3}
        for r in indegree:
            kind, dest, *_ = edges[r]
            if kind == 'graft':
                indegree[dest] += 1
        todo = deque((r for r, d in indegree.items() if d == 0))
        visited = 0
        while todo:
            r = todo.popleft()
            visited += 1
            kind, dest, weight, v, t = edges[r]
            if kind == 'graft':
                raise_path(v, gh[r] + t)
                indegree[dest] -= 1
                if indegree[dest] == 0:
                    todo.append(dest)
        require(visited == len(indegree), 'certificate obligation')
        hist = Counter()
        for v in range(1, Y):
            if fs[v] == 3:
                require(gh[v] == fh[v], (a, c, q, v, gh[v], fh[v]))
                hist[gh[v]] += 1
        for v in range(Y, 2 * Y):
            if fs[v] != 3:
                continue
            x, k = (v, 0)
            while True:
                ps = predecessors(a, c, x, 2 * Y)
                require(len(ps) <= 1, 'certificate obligation')
                if not ps:
                    height = k
                    break
                x = ps[0]
                k += 1
                if x < Y:
                    height = k + gh[x]
                    break
                require(k <= 2, 'certificate obligation')
            require(height == fh[v], 'certificate obligation')
            hist[height] += 1
        rebuilt = [sum((count for height, count in hist.items() if height >= m)) for m in range(len(franks))]
        require(rebuilt == franks, 'certificate obligation')
    grafts = []
    for r in roots:
        kind, dest, weight, v, t = edges[r]
        if kind == 'graft' and state[r] == 3:
            grafts.append(dict(root=r, return_vertex=v, target_root=dest, upper_time=t, source_height=h[r], travel=distance[v], target_height=h[dest], slack=h[dest] - distance[v], signed_age=h[r] + weight - h[dest], overlap=min(h[r], distance[v]), join_excess=h[r] + weight - max(h[r], h[dest])))

    def worst(key):
        return max(grafts, key=lambda v: v[key], default=None)
    jordan = [franks[m - 1] - 2 * franks[m] + (franks[m + 1] if m + 1 < len(franks) else 0) for m in range(1, len(franks))]
    require(min(jordan, default=0) >= 0, 'certificate obligation')
    out = dict(a=a, c=c, q=q, small_bound=Y, roots=len(roots), kinds=dict(Counter((edge[0] for edge in edges.values()))), escaping_roots=sum((v == 3 for v in state.values())), cycles=cycle_roots, small_max=len(ranks) - 1, large_max=predicted_max, full_height_reconstruction=q <= 16, height_updates=updates, retained_grafts=len(grafts), largest_signed_age=worst('signed_age'), largest_overlap=worst('overlap'), largest_join_excess=worst('join_excess'), jordan_blocks=sum(jordan))
    print(json.dumps(out), flush=True)
    return out
