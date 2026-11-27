"""Exhaust all left alternatives after the ordinary unbounded reset.

Exact finite tests only. A guard raises, never produces a completeness claim.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from exact_checks import kick
from outputs import output_path
from util.order_grammar import edges


def test(r, cap=200000):
    d = 12 + 8 * r
    root = (d - 1, -(19 * 2 ** (d - 1) + 103) // 17, 2, 3)
    if 17 * -root[1] != 19 * 2 ** (d - 1) + 103:
        raise RuntimeError("nonintegral root")
    graph, parent, todo = ({}, {root: None}, [root])
    exits, dead = ([], [])
    while todo:
        s = todo.pop()
        if s in graph:
            continue
        if len(graph) >= cap:
            raise RuntimeError(("incomplete family", r, len(graph), len(todo)))
        es = list(edges(s))
        graph[s] = es
        if not es:
            dead.append(s)
        for t, a, b in es:
            if t[0] <= 0 or -t[1] >= 4 ** t[0]:
                exits.append((s, t, a, b))
            if t not in parent:
                parent[t] = (s, a, b)
            if t not in graph:
                todo.append(t)
    active, stack, height, comps = ({}, [], {}, [])
    counter = 0

    def visit(s):
        nonlocal counter
        if s in height:
            return
        counter += 1
        active[s] = [counter, counter]
        stack.append(s)
        for t, a, b in graph[s]:
            if t in height:
                continue
            if t not in active:
                visit(t)
                if t in active:
                    active[s][1] = min(active[s][1], active[t][1])
            else:
                active[s][1] = min(active[s][1], active[t][0])
        if active[s][0] == active[s][1]:
            comp = []
            while True:
                t = stack.pop()
                comp.append(t)
                if t == s:
                    break
            members = set(comp)
            hh = len(comp) + max(
                [height[t] for v in comp for t, a, b in graph[v] if t not in members]
                + [0]
            )
            for v in comp:
                height[v] = hh
                del active[v]
            if len(comp) > 1:
                comps.append(comp)

    visit(root)
    row = {
        "r": r,
        "d": d,
        "states": len(graph),
        "dead": len(dead),
        "exits": exits,
        "min_debt": min(s[0] for s in graph),
        "max_debt": max(s[0] for s in graph),
        "scc_height": height[root],
        "cycles": comps,
        "left_defect_edges": sum(
            (bool(kick(s[2], a)) for s, es in graph.items() for t, a, b in es)
        ),
    }
    if exits or comps or len(graph) != (27, 188, 2744, 12663, 85625)[r]:
        raise AssertionError("declared complete internal-family component")
    print(json.dumps(row), flush=True)
    return row


def main():
    result = []
    for r in range(int(sys.argv[2]) if len(sys.argv) > 2 else 5):
        result.append(test(r))
        output_path("family_graph.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
