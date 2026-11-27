"""Exact finite seam evidence; general implications use the written proofs."""

from __future__ import annotations

from collections import deque
from fractions import Fraction

from util.arithmetic import require


def data(w, m=3, s=1):
    a, b, q = (1, 0, 1)
    for e in w:
        if e:
            a, b = (m * a, m * b + s * q)
        q *= 2
    return (a, b, q)


def trace(w, m=3, s=1):
    a, b, q = data(w, m, s)
    x = Fraction(b, q - a)
    out = []
    for e in w:
        require(
            x.denominator % 2 and x.numerator % 2 == e,
            'Failed obligation: x.denominator % 2 and x.numerator % 2 == e',
        )
        out.append(x)
        x = (m * x + s) / 2 if e else x / 2
    require(x == out[0], 'Failed obligation: x == out[0]')
    return out


def cycles(limit, m=3, s=1):
    """Complete cycles with all labels in [1,limit], via the functional graph."""
    done = bytearray(limit + 1)
    out = []
    for start in range(1, limit + 1):
        if done[start]:
            continue
        path, seen = ([], {})
        x = start
        while 0 < x <= limit and (not done[x]) and (x not in seen):
            seen[x] = len(path)
            path.append(x)
            x = (m * x + s) // 2 if x % 2 else x // 2
        if x in seen:
            c = path[seen[x] :]
            t = c.index(min(c))
            out.append(c[t:] + c[:t])
        for x in path:
            done[x] = 1
    return sorted(out)


def graph(w, v, mixed=True, unrestricted=False):
    p, z = (len(w), len(v))
    g = [[] for _ in range(p * z)]
    for i in range(p):
        for j in range(z):
            u = i * z + j
            if w[i] == v[j]:
                g[u].append(((i + 1) % p * z + (j + 1) % z, 'M'))
            pair = (v[j], v[(j + 1) % z])
            if pair == (0, 1):
                g[u].append((i * z + (j + 2) % z, 'J'))
            if pair == (1, 0) and mixed and (unrestricted or not w[i - 1] or w[i]):
                g[u].append((i * z + (j + 2) % z, 'H'))
    return g


def sccs(g):
    rev = [[] for _ in g]
    for u, edges in enumerate(g):
        for v, _ in edges:
            rev[v].append(u)
    seen = set()
    order = []
    for root in range(len(g)):
        if root in seen:
            continue
        stack = [(root, False)]
        while stack:
            u, finish = stack.pop()
            if finish:
                order.append(u)
                continue
            if u in seen:
                continue
            seen.add(u)
            stack.append((u, True))
            stack.extend(((v, False) for v, _ in g[u] if v not in seen))
    components, owner = ([], {})
    for root in reversed(order):
        if root in owner:
            continue
        c = len(components)
        nodes, stack = ([], [root])
        owner[root] = c
        while stack:
            u = stack.pop()
            nodes.append(u)
            for v in rev[u]:
                if v not in owner:
                    owner[v] = c
                    stack.append(v)
        components.append(nodes)
    return (components, owner)


def path(g, a, b, allowed):
    prev = {a: None}
    queue = deque([a])
    while queue:
        u = queue.popleft()
        if u == b:
            out = []
            while prev[u] is not None:
                x, label = prev[u]
                out.append((x, u, label))
                u = x
            return out[::-1]
        for v, label in g[u]:
            if v in allowed and v not in prev:
                prev[v] = (u, label)
                queue.append(v)
    raise AssertionError('SCC path absent')


def embedding(w, v, mixed=True):
    g = graph(w, v, mixed)
    comps, owner = sccs(g)
    for nodes in comps:
        keep = set(nodes)
        match, ins = (None, None)
        for u in nodes:
            for y, label in g[u]:
                if y in keep:
                    if label == 'M':
                        match = (u, y, label)
                    else:
                        ins = (u, y, label)
        if match and ins:
            walk = (
                [match]
                + path(g, match[1], ins[0], keep)
                + [ins]
                + path(g, ins[1], match[0], keep)
            )
            return decode(w, v, walk)
    return None


def decode(w, v, walk):
    p, z = (len(w), len(v))
    source, target, placements = ([], [], [])
    for a, b, label in walk:
        i, j = divmod(a, z)
        if label == 'M':
            source.append(w[i])
            target.append(v[j])
            require(w[i] == v[j], 'Failed obligation: w[i] == v[j]')
        else:
            placements.append([len(source), label])
            target.extend([v[j], v[(j + 1) % z]])
    require(walk[-1][1] == walk[0][0], 'Failed obligation: walk[-1][1] == walk[0][0]')
    require(
        len(source) % p == 0 and len(target) % z == 0,
        'Failed obligation: len(source) % p == 0 and len(target) % z == 0',
    )
    q, r = (len(source) // p, len(target) // z)
    require(
        q > 0 and r > 0 and placements,
        'Failed obligation: q > 0 and r > 0 and placements',
    )
    require(
        2 * sum(target) - len(target) == q * (2 * sum(w) - p),
        'Failed obligation: 2 * sum(target) - len(target) == q * (2 * sum(w) - p)',
    )
    return {
        'q': q,
        'r': r,
        'R': len(placements),
        'source_rotation': walk[0][0] // z,
        'target_rotation': walk[0][0] % z,
        'placements': placements,
        'source': ''.join(map(str, source)),
        'target': ''.join(map(str, target)),
    }


def fixed_q(w, v, q=1, mixed=True):
    """Complete q-winding test. Positive E fixes r and total insertions."""
    p, z = (len(w), len(v))
    ew, ev = (2 * sum(w) - p, 2 * sum(v) - z)
    require(ew > 0 and ev > 0, 'Failed obligation: ew > 0 and ev > 0')
    if q * ew % ev:
        return False
    r = q * ew // ev
    extra = r * z - q * p
    if extra <= 0 or extra % 2:
        return False
    for cut in range(z):
        states = {(0, 0)}
        for total in range(q * p + r * z + 1):
            current = [(i, j) for i, j in states if i + j == total]
            for i, j in current:
                if i == q * p and j == r * z:
                    return True
                if i < q * p and j < r * z and (w[i % p] == v[(cut + j) % z]):
                    states.add((i + 1, j + 1))
                if j + 2 <= r * z:
                    pair = (v[(cut + j) % z], v[(cut + j + 1) % z])
                    if pair == (0, 1) or (
                        mixed and pair == (1, 0) and (not w[(i - 1) % p] or w[i % p])
                    ):
                        states.add((i, j + 2))
    return False
