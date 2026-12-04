"""Exact denominator-content first test; no clock horizon and no new source lift."""

from paths import output_path
from fractions import Fraction as F
from collections import defaultdict, deque
import json
from nb import P, core, split, cycle, run_end


def orbit(a, q, x0):
    seen = []
    x = x0
    while x not in seen:
        seen.append(x)
        x = (a * x + q) // 2 if x % 2 else x // 2
    if not x == x0:
        raise ArithmeticError('Failed exact obligation: x == x0')
    return seen


def graph(a, q, X, Y, anchors, mode):
    N, K = (len(X), sum((x % 2 for x in X)))
    Pn, H = (len(Y), sum((y % 2 for y in Y)))
    D = abs(2**N - a**K)

    def split_a(n):
        u = v = 0
        while n % 2 == 0:
            u += 1
            n //= 2
        while n % a == 0:
            v += 1
            n //= a
        return (n, u, v)

    def slope(s):
        i, j, ai, ao, c, u, v = s
        return F(Y[j] + ao, X[i] + ai)

    states = []
    for i, x in enumerate(X):
        for j, y in enumerate(Y):
            for ai in anchors:
                cx, ux, vx = split_a(x + ai)
                for ao in anchors:
                    cy, uy, vy = split_a(y + ao)
                    c = F(cy, cx)
                    if mode == 'numerator' and (c.denominator != 1 or D % c.numerator):
                        continue
                    if mode == 'bidivisor' and (D % c.denominator or D % c.numerator):
                        continue
                    if mode == 'denominator' and D % c.denominator:
                        continue
                    states.append((i, j, ai, ao, c, uy - ux, vy - vx))
    edges = [[] for _ in states]
    at = defaultdict(list)
    byc = defaultdict(list)
    for i, s in enumerate(states):
        at[s[:2]].append(i)
        byc[s[4]].append(i)
    for ids in at.values():
        for v in ids:
            for w in ids:
                if v != w:
                    edges[v].append((w, 0, 0))
    det = N * H - Pn * K
    if not det != 0:
        raise ArithmeticError('Failed exact obligation: det != 0')
    for ids in byc.values():
        for v in ids:
            s = states[v]
            for w in ids:
                t = states[w]
                n0 = (t[0] - s[0]) % N
                m0 = (t[1] - s[1]) % Pn
                k0 = sum((X[(s[0] + r) % N] % 2 for r in range(n0)))
                h0 = sum((Y[(s[1] + r) % Pn] % 2 for r in range(m0)))
                rhs1 = t[5] - s[5] - n0 + m0
                rhs2 = t[6] - s[6] - h0 + k0
                r = F(H * rhs1 + Pn * rhs2, det)
                u = F(K * rhs1 + N * rhs2, det)
                if r.denominator != 1 or u.denominator != 1 or min(r, u) < 0:
                    continue
                n = n0 + int(r) * N
                m = m0 + int(u) * Pn
                if n + m == 0:
                    continue
                k = k0 + int(r) * K
                h = h0 + int(u) * H
                A = F(a**k, 2**n)
                B = F(a**h, 2**m)
                cu = X[t[0]] - A * X[s[0]]
                cv = Y[t[1]] - B * Y[s[1]]
                rs, rt = (slope(s), slope(t))
                bs = Y[s[1]] - rs * X[s[0]]
                bt = Y[t[1]] - rt * X[t[0]]
                if not (B * rs == rt * A and B * bs + cv == rt * cu + bt):
                    raise ArithmeticError(
                        'Failed exact obligation: B * rs == rt * A and B * bs + cv == rt * cu + bt'
                    )
                edges[v].append((w, n, m))

    def reach(v):
        seen = {v}
        todo = [v]
        while todo:
            u = todo.pop()
            for w, _, _ in edges[u]:
                if w not in seen:
                    seen.add(w)
                    todo.append(w)
        return seen

    rev = [[] for _ in states]
    for v, es in enumerate(edges):
        for w, n, m in es:
            rev[w].append(v)
    seen = set()
    order = []
    for root in range(len(states)):
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, 0)]
        while stack:
            v, j = stack[-1]
            if j < len(edges[v]):
                stack[-1] = (v, j + 1)
                w = edges[v][j][0]
                if w not in seen:
                    seen.add(w)
                    stack.append((w, 0))
            else:
                order.append(v)
                stack.pop()
    seen = set()
    good = None
    for root in reversed(order):
        if root in seen:
            continue
        comp = {root}
        seen.add(root)
        todo = [root]
        while todo:
            v = todo.pop()
            for w in rev[v]:
                if w not in seen:
                    seen.add(w)
                    comp.add(w)
                    todo.append(w)
        ip = any((n > 0 for v in comp for w, n, m in edges[v] if w in comp))
        op = any((m > 0 for v in comp for w, n, m in edges[v] if w in comp))
        if ip and op:
            good = comp
            break
    report = dict(
        a=a,
        q=q,
        start=X[0],
        mode=mode,
        D=D,
        states=len(states),
        rows=len({s[0] for s in states}),
        walk=good is not None,
    )
    ep = [0]
    for x in X:
        ep.append(ep[-1] + Pn * (x % 2) - H)
    yp = [0]
    for y in Y:
        yp.append(yp[-1] + Pn * (y % 2) - H)
    thetas = {
        H * split_a(y + ao)[1] + Pn * split_a(y + ao)[2] - yp[j]
        for j, y in enumerate(Y)
        for ao in anchors
    }
    spread = max(thetas) - min(thetas)
    ends = set()
    for st in states:
        i, ai = (st[0], st[2])
        while (X[i] + ai) % 2 == 0:
            ai = (a * ai - q) // 2 if ai % 2 else ai // 2
            i = (i + 1) % N
        ends.add((i, ai))
    lv = [(i, ai, ep[i] - Pn * split_a(X[i] + ai)[2]) for i, ai in ends]
    pairs = 0
    for e, ai, l in lv:
        for f, aj, ll in lv:
            wmin = (e - f) // N + 1
            if ep[-1] > 0:
                lower = -(-(l - ll - spread) // ep[-1])
                upper = (l - ll + spread) // ep[-1]
            else:
                lower = -(-(ll - l - spread) // -ep[-1])
                upper = (ll - l + spread) // -ep[-1]
            pairs += max(0, upper - max(lower, wmin) + 1)
    permitted = defaultdict(set)
    for st in states:
        permitted[st[0]].add(st[2])
    report.update(
        runs=len(ends),
        level_pairs=pairs,
        ambiguous_rows=sum((len(v) > 1 for v in permitted.values())),
    )
    if good:
        v = min(good)
        root = (v, 0)
        target = (v, 3)
        todo = deque([root])
        prev = {root: None}
        while target not in prev:
            u, flags = todo.popleft()
            for z, nn, mm in edges[u]:
                nxt = (z, flags | (1 if nn > 0 else 0) | (2 if mm > 0 else 0))
                if z in good and nxt not in prev:
                    prev[nxt] = ((u, flags), nn, mm)
                    todo.append(nxt)
        path = []
        cur = target
        while cur != root:
            before, nn, mm = prev[cur]
            path.append((before[0], cur[0], nn, mm))
            cur = before
        path = list(reversed(path))
        if not sum((e[2] for e in path)) > 0:
            raise ArithmeticError(
                'Failed exact obligation: sum((e[2] for e in path)) > 0'
            )
        if not sum((e[3] for e in path)) > 0:
            raise ArithmeticError(
                'Failed exact obligation: sum((e[3] for e in path)) > 0'
            )
        report['witness'] = [
            dict(
                source_state=[str(x) for x in states[u]],
                target_state=[str(x) for x in states[v]],
                input=n,
                output=m,
            )
            for u, v, n, m in path
        ]
    return report


if __name__ == '__main__':
    reports = []
    for a, q, x0, Y, pa in [
        (3, 71, 3985, [71, 142], [71 * t for t in P]),
        (3, 1753, 6431, [1753, 3506], [1753 * t for t in P]),
        (3, 5, 19, [5, 10], [5 * t for t in P]),
        (3, -1, 17, [1], [1, 2]),
        (3, -1, 5, [1], [1, 2]),
        (5, 1, 13, orbit(5, 1, 1), [1, 2]),
        (5, 1, 17, orbit(5, 1, 1), [1, 2]),
    ]:
        X = orbit(a, q, x0)
        for mode in ('numerator', 'bidivisor', 'denominator'):
            r = graph(a, q, X, Y, pa, mode)
            reports.append(r)
            print({k: v for k, v in r.items() if k != 'witness'}, flush=True)
    with open(output_path(__file__), 'w') as f:
        json.dump(reports, f, indent=2)
