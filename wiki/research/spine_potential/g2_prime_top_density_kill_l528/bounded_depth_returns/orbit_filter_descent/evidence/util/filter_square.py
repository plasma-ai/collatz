"""First test of the F-invariant subclass repair, not a global H2 test."""
from collections import deque
CO = (-1, 0, -1, 0, 1, 1, 1, 1, -1)

def components(adj):
    seen, order = (set(), [])
    for v in adj:
        if v in seen:
            continue
        todo = [(v, False)]
        while todo:
            x, done = todo.pop()
            if done:
                order.append(x)
            elif x not in seen:
                seen.add(x)
                todo.append((x, True))
                todo.extend(((y, False) for y in adj[x] if y not in seen))
    rev = {v: [] for v in adj}
    for v, ys in adj.items():
        for y in ys:
            rev[y].append(v)
    seen, result = (set(), [])
    for v in reversed(order):
        if v in seen:
            continue
        comp, todo = (set(), [v])
        seen.add(v)
        while todo:
            x = todo.pop()
            comp.add(x)
            for y in rev[x]:
                if y not in seen:
                    seen.add(y)
                    todo.append(y)
        recurrent = len(comp) > 1 or v in adj[v]
        if recurrent:
            edges = sum((sum((y in comp for y in adj[x])) for x in comp))
            result.append(dict(size=len(comp), edges=edges, branching=edges > len(comp), states=sorted(comp)))
    return sorted(result, key=lambda c: (-c['size'], c['states']))

def run():
    fv = [sum((c * (w >> 8 - i & 1) for i, c in enumerate(CO))) for w in range(512)]
    adj = {w: [] for w in range(1 << 16)}
    for w in range(1 << 17):
        outputs = [fv[w >> 8 - j & 511] for j in range(9)]
        if any((b not in (0, 1) for b in outputs)):
            continue
        if sum((c * b for c, b in zip(CO, outputs))) not in (0, 1):
            continue
        adj[w >> 1].append(w & 65535)
    comps = components(adj)
    if not [c['states'] for c in comps] == [[13107, 26214, 39321, 52428], [0], [65535]]:
        raise RuntimeError("[c['states'] for c in comps] == [[13107, 26214, 39321, 52428], [0], [65535]]")
    representative = {v: v for v in adj}
    for comp in comps:
        for v in comp['states']:
            representative[v] = comp['states'][0]
    contracted = {representative[v]: set() for v in adj}
    for v, ys in adj.items():
        for y in ys:
            a, b = (representative[v], representative[y])
            if a != b:
                contracted[a].add(b)
    indegree = dict.fromkeys(contracted, 0)
    for ys in contracted.values():
        for y in ys:
            indegree[y] += 1
    todo = deque((v for v, n in indegree.items() if n == 0))
    removed = 0
    while todo:
        v = todo.popleft()
        removed += 1
        for y in contracted[v]:
            indegree[y] -= 1
            if indegree[y] == 0:
                todo.append(y)
    if not removed == len(contracted):
        raise RuntimeError('removed == len(contracted)')
    result = dict(vertices=1 << 16, edges=sum(map(len, adj.values())), recurrent=comps, branching_components=sum((c['branching'] for c in comps)))
    return result
