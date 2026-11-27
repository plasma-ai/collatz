"""Finite calibration only: root-only terminal components, with explicit cutoffs."""

from collections import deque
from fractions import Fraction as F


def vertex(n, d, m, b):
    x = n
    seen, values, word = ({}, [], [])
    for i in range(d + 1):
        if x in seen:
            return dict(kind="return", cycle=values[seen[x] :], word=word[seen[x] :])
        if i == d:
            break
        seen[x] = i
        values.append(x)
        z = m * x + b
        if z <= 0:
            return dict(kind="invalid")
        e = (z & -z).bit_length() - 1
        if e == 0:
            return dict(kind="invalid")
        word.append(e)
        x = z >> e
    a = sum(word)
    D = (1 << a) - m**d
    if b * D <= 0:
        return dict(kind="wrong_sign", word=word, endpoint=x)
    numerator = (1 << a) * x - m**d * n
    if numerator % b:
        raise ArithmeticError("literal affine equation")
    z = F(numerator, D)
    h = z.numerator // z.denominator
    if h % 2 == 0:
        h -= 1
    targets = tuple((y for y in (h, h + 2) if y > 0))
    if b > 0 and n in targets:
        raise ArithmeticError("positive-forcing nonreturn fixed projection")
    return dict(kind="refine", word=word, endpoint=x, root=str(z), edges=targets)


def components(edges):
    order, seen = ([], set())
    for v in edges:
        if v in seen:
            continue
        stack = [(v, False)]
        while stack:
            x, finish = stack.pop()
            if finish:
                order.append(x)
                continue
            if x in seen:
                continue
            seen.add(x)
            stack.append((x, True))
            stack.extend(((y, False) for y in edges[x] if y not in seen))
    reverse = {v: [] for v in edges}
    for x, ys in edges.items():
        for y in ys:
            reverse[y].append(x)
    seen = set()
    out = []
    for v in reversed(order):
        if v in seen:
            continue
        stack = [v]
        part = []
        seen.add(v)
        while stack:
            x = stack.pop()
            part.append(x)
            for y in reverse[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        out.append(part)
    return out


def run(m, b, d, start_limit, cap):
    queue = deque(range(1, start_limit + 1, 2))
    data = {}
    while queue and len(data) < cap:
        x = queue.popleft()
        if x in data:
            continue
        r = vertex(x, d, m, b)
        data[x] = r
        queue.extend((y for y in r.get("edges", []) if y not in data))
    if queue:
        return dict(m=m, b=b, d=d, complete=False, visited=len(data))
    graph = {x: tuple(v.get("edges", [])) for x, v in data.items()}
    traps = []
    for part in components(graph):
        S = set(part)
        if all((data[x]["kind"] == "refine" and set(graph[x]) <= S for x in S)):
            traps.append({x: data[x] for x in sorted(S)})
    return dict(
        m=m, b=b, d=d, complete=True, visited=len(data), maxima=max(data), traps=traps
    )
