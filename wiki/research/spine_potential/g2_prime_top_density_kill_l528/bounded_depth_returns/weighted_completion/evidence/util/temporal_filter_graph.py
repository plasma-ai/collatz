"""Source-first integer temporal filters and their exact binary languages."""

from __future__ import annotations

from fractions import Fraction as F

P, Q, D = 243, 128, 115


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def graph_for(h):
    n = len(h)
    size = 1 << (n - 1)
    edges = [[] for _ in range(size)]
    for w in range(1 << n):
        bits = [(w >> (n - 1 - i)) & 1 for i in range(n)]
        digit = sum(a * b for a, b in zip(h, bits))
        if digit in (0, 1):
            edges[w >> 1].append((w & (size - 1), bits[-1], digit))
    return edges


def sccs(edges):
    # Iterative Kosaraju, also robust for the longer first-test words.
    seen, order = set(), []
    for v in range(len(edges)):
        if v in seen:
            continue
        stack = [(v, False)]
        while stack:
            x, finishing = stack.pop()
            if finishing:
                order.append(x)
                continue
            if x in seen:
                continue
            seen.add(x)
            stack.append((x, True))
            for y, _, _ in edges[x]:
                if y not in seen:
                    stack.append((y, False))
    reverse = [[] for _ in edges]
    for x, row in enumerate(edges):
        for y, _, _ in row:
            reverse[y].append(x)
    seen, result = set(), []
    for v in reversed(order):
        if v in seen:
            continue
        component, todo = [], [v]
        seen.add(v)
        while todo:
            x = todo.pop()
            component.append(x)
            for y in reverse[x]:
                if y not in seen:
                    seen.add(y)
                    todo.append(y)
        result.append(component)
    return result


def recurrent_data(h):
    edges = graph_for(h)
    recurrent = []
    for cc in sccs(edges):
        cs = set(cc)
        inside = [
            (x, y, bit, digit) for x in cc for y, bit, digit in edges[x] if y in cs
        ]
        if len(cc) == 1 and not inside:
            continue
        branching = any(sum(y in cs for y, _, _ in edges[x]) > 1 for x in cc)
        recurrent.append(
            {'states': sorted(cc), 'edges': inside, 'branching': branching}
        )
    return recurrent


def value(h):
    d = len(h) - 1
    return F(sum(a * P**i * Q ** (d - i) for i, a in enumerate(h)), Q**d)
