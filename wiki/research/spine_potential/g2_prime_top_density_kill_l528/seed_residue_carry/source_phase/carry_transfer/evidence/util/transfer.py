"""Exact first tests of subunit absorption and bounded-excess depth transfer.
Finite checks supplement the proof of L4726; no divergent orbit is inferred.
"""
from util.checks import require
from fractions import Fraction as F
from util.graph import graph, v2

def actual_pair(n, s, K, A=3, b=1, limit=1000):
    x, y = (n, 2 ** s * n + K)
    require(x > 0 and y > 0 and x % 2 and y % 2, 'x > 0 and y > 0 and x % 2 and y % 2')
    rows = []
    for j in range(limit):
        if (s, K) == (0, 0):
            return (rows, 'merged')
        a = v2(A * x + b)
        e = v2(A * y + b)
        xx = A * x + b >> a
        yy = A * y + b >> e
        sp = s + a - e
        if sp < 0:
            return (rows, 'negative_excess')
        Kp = yy - 2 ** sp * xx
        if Kp < 0:
            return (rows, 'negative_carry')
        require(Kp * 2 ** e == A * K - b * (2 ** s - 1), 'Kp * 2 ** e == A * K - b * (2 ** s - 1)')
        q = F(K, 2 ** s)
        qp = F(Kp, 2 ** sp)
        require(qp == F(A * q - b + b * F(1, 2 ** s), 2 ** a), 'qp == F(A * q - b + b * F(1, 2 ** s), 2 ** a)')
        rows.append({'j': j, 'x': x, 'y': y, 's': s, 'K': K, 'a': a, 'e': e, 'sp': sp, 'Kp': Kp})
        x, y, s, K = (xx, yy, sp, Kp)
    return (rows, 'cap')

def exact_graph_checks():
    total = subunit = high = 0
    for S in range(1, 9):
        _, edges = graph(S, 5)
        for (s, K), nexts in edges.items():
            q = F(K, 2 ** s)
            for (sp, Kp), a, e in nexts:
                total += 1
                qp = F(Kp, 2 ** sp)
                require(qp == F(3 * q - 1 + F(1, 2 ** s), 2 ** a), 'qp == F(3 * q - 1 + F(1, 2 ** s), 2 ** a)')
                if 0 < q < 1:
                    subunit += 1
                    require(qp <= q and qp < 1, 'qp <= q and qp < 1')
                    if a >= 2:
                        require(qp <= q / 2, 'qp <= q / 2')
                if q >= 1 and a == 1:
                    high += 1
                    require(qp - 1 >= F(3, 2) * (q - 1) + F(1, 2 ** (S + 1)), 'qp - 1 >= F(3, 2) * (q - 1) + F(1, 2 ** (S + 1))')
    return {'transitions': total, 'subunit': subunit, 'high_a1': high}

def source_checks():
    counts = {}
    examples = []
    total = 0
    max_contract = 0
    max_run = 0
    sources = sorted(set(range(1, 512, 2)) | {1275, 1407, 10087, 15039, 21845, 1644539, 16324603})
    for n in sources:
        for s in range(1, 7):
            for K in range(1, 2 ** s, 2):
                rows, end = actual_pair(n, s, K)
                require(end != 'cap', "end != 'cap'")
                counts[end] = counts.get(end, 0) + 1
                contractions = sum((r['a'] >= 2 for r in rows))
                max_contract = max(max_contract, contractions)
                for r in rows:
                    q = F(r['K'], 2 ** r['s'])
                    qp = F(r['Kp'], 2 ** r['sp'])
                    require(q < 1 and qp <= q, 'q < 1 and qp <= q')
                    if r['a'] >= 2:
                        require(qp <= q / 2, 'qp <= q / 2')
                require(sum((r['a'] >= 2 for r in rows[:-1])) <= 2, "sum((r['a'] >= 2 for r in rows[:-1])) <= 2")
                total += 1
                if n in (1, 3, 27, 21845) and s == 2 and (K == 3):
                    examples.append({'n': n, 's': s, 'K': K, 'end': end, 'rows': rows})
    return {'source_pairs': total, 'outcomes': counts, 'max_surviving_contracting_steps': max_contract, 'examples': examples}

def depth_run_checks():
    S, C = (7, 5)
    _, edges = graph(S, C)
    bound = 1 + 2 ** S * (C - 1)
    best = 0
    tested = 0
    for u in edges:
        s, K = u
        if K < 2 ** s:
            continue
        stack = [(u, 0)]
        while stack:
            v, h = stack.pop()
            tested += 1
            require(F(3, 2) ** h < bound, 'F(3, 2) ** h < bound')
            best = max(best, h)
            for w, a, e in edges[v]:
                if a == 1 and w[1] >= 2 ** w[0]:
                    stack.append((w, h + 1))
    return {'S': S, 'C': C, 'exact_threshold': bound, 'paths': tested, 'max_a1_run': best}

def run():
    result = {'graph_checks': exact_graph_checks(), 'actual_subunit': source_checks(), 'depth_runs': depth_run_checks()}
    rows, end = actual_pair(1, 2, 3, 5, 1)
    first = rows[0]
    require((first['sp'], first['Kp']) == (1, 3), "(first['sp'], first['Kp']) == (1, 3)")
    result['quinary_monotonicity_counterexample'] = first
    rows, end = actual_pair(1, 2, 3, 3, -1)
    first = rows[0]
    require(F(first['Kp'], 2 ** first['sp']) > F(3, 4), "F(first['Kp'], 2 ** first['sp']) > F(3, 4)")
    result['signed_monotonicity_counterexample'] = first
    return result
