"""Exact general odd-clock carry graphs, without restricting the original to F."""

def v2(n):
    return (n & -n).bit_length() - 1

def graph(S, C):
    vertices = [(s, K) for s in range(S + 1) for K in range(C * 2 ** s) if K % 2 == (s > 0)]
    allowed = set(vertices)
    edges = {}
    for s, K in vertices:
        N = 3 * K - 2 ** s + 1
        row = []
        if N < 0:
            edges[s, K] = row
            continue
        if N == 0:
            if (0, 0) in allowed:
                row = [((0, 0), 1, s + 1)]
        else:
            e = v2(N)
            if e >= 1:
                for sp in range(1, S + 1):
                    a = sp - s + e
                    Kp = N // 2 ** e
                    if a >= 1 and (sp, Kp) in allowed:
                        row.append(((sp, Kp), a, e))
                for a in range(1, e - s):
                    ep = s + a
                    Kp = N // 2 ** ep
                    if (0, Kp) in allowed:
                        row.append(((0, Kp), a, ep))
        edges[s, K] = row
    seen = set()
    order = []
    for root in vertices:
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, iter(edges[root]))]
        while stack:
            u, it = stack[-1]
            try:
                v, _, _ = next(it)
            except StopIteration:
                order.append(u)
                stack.pop()
                continue
            if v not in seen:
                seen.add(v)
                stack.append((v, iter(edges[v])))
    rev = {v: [] for v in vertices}
    for u in vertices:
        for v, a, e in edges[u]:
            rev[v].append(u)
    seen = set()
    comps = []
    for root in reversed(order):
        if root in seen:
            continue
        seen.add(root)
        stack = [root]
        comp = []
        while stack:
            u = stack.pop()
            comp.append(u)
            for v in rev[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(comp) > 1 or any((v == root for v, _, _ in edges[root])):
            comps.append(comp)
    summaries = []
    for comp in comps:
        cs = set(comp)
        internal = [(u, v, a, e) for u in comp for v, a, e in edges[u] if v in cs]
        summaries.append({'vertices': len(comp), 'edges': len(internal), 'sample': internal[:15]})
    return ({'S': S, 'C': C, 'vertices': len(vertices), 'cyclic_sccs': summaries}, edges)
