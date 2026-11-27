"""Bound shortest inverse paths by weighted SCC condensation, all faces e<=10.

For a condensation path, sum component sizes. Every shortest path is simple,
so this sum bounds its vertices despite arbitrarily repeatable cycles.
Memoized Tarjan components avoid recomputing overlapping inverse trees.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from outputs import output_path


def encode(s):
    d, L, p, q = s
    if not (0 < d < 256 and L < 0):
        raise AssertionError("0 < d < 256 and L < 0")
    return -L << 12 | d << 4 | p << 2 | q


def decode(z):
    return (z >> 4 & 255, -(z >> 12), z >> 2 & 3, z & 3)


from util.order_grammar import edges


def run(emax):
    heights = {}
    active = {}
    stack = []
    counter = 0
    cycles = []

    def children(s):
        es = []
        for t, a, b in edges(s, True):
            if t[1] >= 0:
                raise RuntimeError(("seed", s, t))
            if -t[1] < 4 ** t[0]:
                es.append(encode(t))
        return es

    def visit(key):
        nonlocal counter
        if key in heights:
            return
        ix = counter
        counter += 1
        es = children(decode(key))
        active[key] = [ix, ix, es]
        stack.append(key)
        for child in es:
            if child in heights:
                continue
            if child not in active:
                visit(child)
                if child in active:
                    active[key][1] = min(active[key][1], active[child][1])
            else:
                active[key][1] = min(active[key][1], active[child][0])
        if active[key][0] == active[key][1]:
            comp = []
            while True:
                v = stack.pop()
                comp.append(v)
                if v == key:
                    break
            members = set(comp)
            h = 0
            for v in comp:
                for child in active[v][2]:
                    if child not in members:
                        if not child in heights:
                            raise AssertionError("child in heights")
                        h = max(h, heights[child])
            h += len(comp)
            if len(comp) > 1:
                cycles.append([decode(v) for v in comp])
            for v in comp:
                heights[v] = h
                del active[v]
        if len(heights) > 10000000:
            raise RuntimeError("memory guard: no complete assertion")

    result = []
    for e in range(1, emax + 1):
        faces = 0
        maxradius = 0
        arg = None
        for M in range(4**e + 1, 3 * 4**e + 2 ** (e - 1), 2):
            for p in (1, 2):
                for q in range(4):
                    s = (e, -M, p, q)
                    ps = children(s)
                    if not ps:
                        continue
                    faces += 1
                    for key in ps:
                        visit(key)
                    bound = max(heights[key] for key in ps)
                    if bound > maxradius:
                        maxradius, arg = (bound, s)
        row = {
            "e": e,
            "faces": faces,
            "shortest_radius_upper": maxradius,
            "arg": arg,
            "cached_inside_states": len(heights),
            "cyclic_components": len(cycles),
        }
        print(json.dumps(row), flush=True)
        result.append(row)
        expected_faces = (8, 28, 112, 436, 1728, 6868, 27392, 109396, 437248, 1748308)
        expected_heights = (4, 3, 7, 13, 11, 16, 19, 29, 29, 31)
        if not faces == expected_faces[e - 1]:
            raise AssertionError("faces == expected_faces[e - 1]")
        if not maxradius == expected_heights[e - 1]:
            raise AssertionError("maxradius == expected_heights[e - 1]")
        if not maxradius <= 4 * e:
            raise AssertionError("maxradius <= 4 * e")
    output_path("face_radius.json").write_text(
        json.dumps({"rows": result, "cycles": cycles}, indent=2) + "\n"
    )


if __name__ == "__main__":
    run(int(sys.argv[2]) if len(sys.argv) > 2 else 10)
