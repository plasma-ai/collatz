"""Exact graph/path diagnostics, with no inference from shortest BFS depths.

Usage: python graphs.py evidence_dir [max_face_debt]
All output is scratch; guards fail rather than certify a component.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from outputs import output_path
from util.order_grammar import edges


def component(root, reverse=True, inside=True):
    graph = {}
    todo = [root]
    while todo:
        s = todo.pop()
        if s in graph:
            continue
        es = []
        for t, a, b in edges(s, reverse, False):
            if inside and t[1] < 0 and (-t[1] >= 4 ** t[0]):
                continue
            if not reverse and s == root and (t[1] >= 0):
                continue
            es.append((t, a, b))
            if t not in graph:
                todo.append(t)
        graph[s] = es
        if len(graph) > 100000:
            raise RuntimeError(("incomplete", root))
    return graph


def longest(graph, root):
    done, stack, gray = ({}, [], set())

    def visit(s):
        if s in gray:
            raise ValueError(("cycle", stack[stack.index(s) :] + [s]))
        if s in done:
            return done[s]
        gray.add(s)
        stack.append(s)
        ans = (0, [])
        for t, a, b in graph[s]:
            n, path = visit(t)
            if n + 1 > ans[0]:
                ans = (n + 1, [(s, t, a, b)] + path)
        stack.pop()
        gray.remove(s)
        done[s] = ans
        return ans

    return visit(root)


def pure(edge):
    s, _t, a, b = edge
    return a == (1, 1, 2, 2)[s[2]] and b == (1, 1, 2, 2)[s[3]]


def compress(path, reverse=False):
    if reverse:
        path = [(t, s, a, b) for s, t, a, b in reversed(path)]
    runs = []
    for edge in path:
        isp = pure(edge)
        if not runs or runs[-1]["pure"] != isp:
            runs.append(
                {"pure": isp, "start": edge[0], "end": edge[1], "left": "", "right": ""}
            )
        rr = runs[-1]
        rr["end"] = edge[1]
        rr["left"] += str(edge[2])
        rr["right"] += str(edge[3])
    return runs


if __name__ == "__main__":
    cases = [
        (5, -1205, 1, 1),
        (8, -157387, 2, 0),
        (9, -750393, 2, 3),
        (10, -1776511, 2, 0),
    ]
    report = []
    for s in cases:
        g = component(s)
        try:
            n, path = longest(g, s)
            row = {
                "root": s,
                "size": len(g),
                "longest": n,
                "runs": compress(path, True),
            }
        except ValueError as exc:
            row = {"root": s, "size": len(g), "cycle": exc.args}
        print(json.dumps(row), flush=True)
        report.append(row)
    output_path("graphs.json").write_text(json.dumps(report, indent=2) + "\n")
