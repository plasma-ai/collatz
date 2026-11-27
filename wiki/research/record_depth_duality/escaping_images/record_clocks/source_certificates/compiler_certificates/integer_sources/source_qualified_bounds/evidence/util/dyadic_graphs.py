"""First test of source contraction 1/8^k with complete bounded carries.

This tests a declared growing-precision family, not all ratios or coverage.
All graph and native checks are exact. No finite prefix is an eternal path.
"""
from collections import defaultdict
from .check_support import output_path
import json


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def graph(v):
    edges = defaultdict(list)
    reverse = defaultdict(list)
    for c in range(-v, 2):
        for e in (0, 1):
            for eta in (0, 1):
                z = 9*c + v*eta - e
                if z % 8 == 0 and -v <= z//8 <= 1:
                    d = z//8
                    edges[c].append((d, e, eta))
                    reverse[d].append(c)
    return edges, reverse


def components(v, edges, reverse):
    # Iterative Kosaraju; no recursion depth dependence.
    seen, order = set(), []
    for root in range(-v, 2):
        if root in seen:
            continue
        seen.add(root)
        stack = [(root, iter(edges[root]))]
        while stack:
            c, children = stack[-1]
            try:
                d, _, _ = next(children)
            except StopIteration:
                stack.pop()
                order.append(c)
                continue
            if d not in seen:
                seen.add(d)
                stack.append((d, iter(edges[d])))
    ids, parts = {}, []
    for root in reversed(order):
        if root in ids:
            continue
        index, part, stack = len(parts), [], [root]
        ids[root] = index
        while stack:
            c = stack.pop()
            part.append(c)
            for d in reverse[c]:
                if d not in ids:
                    ids[d] = index
                    stack.append(d)
        parts.append(part)
    return ids, parts


def main():
    report = []
    for k in range(1, 6):
        v = 8**k
        edges, reverse = graph(v)
        ids, parts = components(v, edges, reverse)
        recurrent, branching = [], []
        for i, part in enumerate(parts):
            inside = {c: [edge for edge in edges[c] if ids[edge[0]] == i] for c in part}
            if len(part) == 1 and not inside[part[0]]:
                continue
            recurrent.append(part)
            if any(len(row) > 1 for row in inside.values()):
                branching.append(part)
        need(not branching, 'all recurrent components are nonbranching')
        report.append(dict(k=k, v=v, vertices=v+2,
                           recurrent_sizes=sorted(map(len, recurrent)),
                           branching_sizes=sorted(map(len, branching))))
        print(report[-1], flush=True)
    output_path(__file__).write_text(json.dumps(report, indent=2)+'\n')


if __name__ == '__main__':
    main()
