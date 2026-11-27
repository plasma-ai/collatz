from collections import deque
from fractions import Fraction

from .arithmetic import core


def inspect(P, Q, A, B, prime=3):
    """Potential r+c on a forest; a chord measures one actual alternating sum."""
    cells = {}
    duplicates = []
    for i, p in enumerate(P):
        key = (p % A, p % B)
        if key in cells:
            duplicates.append((i, cells[key]))
        else:
            cells[key] = i
    graph = {}
    for (a, b), i in cells.items():
        u, v = (('c', a), ('r', b))
        graph.setdefault(u, []).append((v, i))
        graph.setdefault(v, []).append((u, i))
    potential, parent, tree_edges = ({}, {}, set())
    for root in graph:
        if root in potential:
            continue
        potential[root] = 0
        parent[root] = None
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v, i in graph[u]:
                if v not in potential:
                    potential[v] = P[i] - potential[u]
                    parent[v] = (u, i)
                    tree_edges.add(i)
                    queue.append(v)
    out = {
        'duplicates': len(duplicates),
        'cycles': 0,
        'zeros': 0,
        'certificates': 0,
        'rows': sum((v[0] == 'r' for v in graph)),
        'columns': sum((v[0] == 'c' for v in graph)),
    }
    best = None
    for i, j in duplicates:
        N = P[i] - P[j]
        if not N % (A * B) == 0:
            raise ValueError('Exact invariant failed: N % (A * B) == 0')
        ratio = Fraction(core(N, prime), Q)
        if ratio < 1:
            out['certificates'] += 1
        if best is None or ratio < best[0]:
            best = (ratio, [i, j], N)
    for (a, b), i in cells.items():
        if i in tree_edges:
            continue
        out['cycles'] += 1
        u, v = (('c', a), ('r', b))
        N = P[i] - potential[u] - potential[v]
        if not N % (A * B) == 0:
            raise ValueError('Exact invariant failed: N % (A * B) == 0')
        if N == 0:
            out['zeros'] += 1
            continue
        ratio = Fraction(core(N, prime), Q)
        if ratio < 1:
            out['certificates'] += 1
        if best is None or ratio < best[0]:
            paths = []
            for x in [u, v]:
                path = []
                while parent[x] is not None:
                    x, j = parent[x]
                    path.append(j)
                paths.append(path)
            best = (ratio, {'edge': i, 'paths': paths}, N)
    if best:
        out['best_ratio'] = str(best[0])
        out['best_decimal'] = float(best[0])
        out['best_circuit'] = best[1]
    return out


def study(name, P, Q, prime=3):
    span = max(P) - min(P)
    if span == 0:
        return {}
    limit = (2 * span // Q + 1).bit_length() + 3
    results = []
    for s in range(1, limit + 1):
        A, B, t = (1 << s, 1, 0)
        while A * B * Q <= 6 * span:
            result = inspect(P, Q, A, B, prime)
            result.update({'s': s, 't': t, 'above_two_diameter': A * B * Q > 2 * span})
            results.append(result)
            B *= prime
            t += 1
    best = min(
        (r for r in results if 'best_ratio' in r),
        key=lambda r: Fraction(r['best_ratio']),
        default=None,
    )
    high = [r for r in results if r['above_two_diameter']]
    summary = {
        'depth_pairs': len(results),
        'high_depth_pairs': len(high),
        'high_cycles': sum((r['cycles'] for r in high)),
        'high_zeros': sum((r['zeros'] for r in high)),
        'high_duplicates': sum((r['duplicates'] for r in high)),
        'high_certificates': sum((r['certificates'] for r in high)),
        'best': best,
    }
    print(name, summary, flush=True)
    if Q == 1:
        if not sum((r['certificates'] for r in results)) == 0:
            raise ValueError(
                "Exact invariant failed: sum((r['certificates'] for r in results)) == 0"
            )
    return {'summary': summary, 'results': results}
