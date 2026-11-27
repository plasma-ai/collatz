"""First test for mixed/pure decomposition on every seed through debt 14.

Exhausts the same finite seed range, records graph cycles and actual paths.
Does not infer all-length control from the finite range.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from outputs import output_path
from util.order_grammar import edges


def valuation(n, p):
    if not n:
        raise AssertionError("n")
    u = 0
    while n % p == 0:
        n //= p
        u += 1
    return u


def pure_run(s):
    start = s
    path = []
    while True:
        nxt = [
            (t, a, b)
            for t, a, b in edges(s)
            if a == (1, 1, 2, 2)[s[2]] and b == (1, 1, 2, 2)[s[3]]
        ]
        if not len(nxt) <= 1:
            raise AssertionError("len(nxt) <= 1")
        if not nxt:
            break
        t, a, b = nxt[0]
        if t[0] <= 0:
            break
        path.append((s, t, a, b))
        s = t
        if len(path) > 1000:
            raise RuntimeError(("unclosed pure run", start))
    return path


def build(dmax):
    g, roots, parent = ({}, [], {})
    for d in range(3, dmax + 1):
        for L in range(1, (2**d - 2) // 3 + 1, 2):
            for p in range(4):
                for q in range(4):
                    roots.append((d, L, p, q))
    todo = list(roots)
    for root in roots:
        parent[root] = None
    while todo:
        s = todo.pop()
        if s in g:
            continue
        es = []
        for t, a, b in edges(s):
            if s[1] > 0 and t[1] >= 0:
                continue
            if not t[0] > 0:
                raise AssertionError(("zero debt", s, t))
            if not -t[1] < 4 ** t[0]:
                raise AssertionError(("cone exit", s, t))
            es.append((t, a, b))
            if t not in parent:
                parent[t] = (s, a, b)
            if t not in g:
                todo.append(t)
        g[s] = es
        if len(g) > 3000000:
            raise RuntimeError("node cap")
    return (g, roots, parent)


def history(s, parent):
    path = []
    while parent[s]:
        prev, a, b = parent[s]
        path.append((prev, s, a, b))
        s = prev
    return list(reversed(path))


def main(dmax):
    g, roots, parent = build(dmax)
    print("graph", len(g), "roots", len(roots), flush=True)
    index, low, onstack, stack, cycles = ({}, {}, set(), [], [])

    def scc(s):
        index[s] = low[s] = len(index)
        onstack.add(s)
        stack.append(s)
        for t, a, b in g[s]:
            if t not in index:
                scc(t)
                low[s] = min(low[s], low[t])
            elif t in onstack:
                low[s] = min(low[s], index[t])
        if low[s] == index[s]:
            comp = []
            while True:
                t = stack.pop()
                onstack.remove(t)
                comp.append(t)
                if t == s:
                    break
            if len(comp) > 1 or any((t == s for t, a, b in g[s])):
                cycles.append(comp)

    for s in g:
        if s not in index:
            scc(s)
    pure_max = (0, None)
    residuals = []
    nonr2 = []
    for s in g:
        if s[1] >= 0:
            continue
        pp = pure_run(s)
        if len(pp) > pure_max[0]:
            pure_max = (len(pp), s)
        n = len(pp) // 4
        if n:
            d, L, p, q = s
            constants = (73, 101, 143, 103)
            K = 2**d * constants[p] - constants[q]
            U = 17 * -L + K
            v2 = valuation(U, 2)
            if not v2 >= 6 * n + 1:
                raise AssertionError((s, U, n))
            residuals.append((v2 - 6 * n, s, n, U // 64**n))
        if n:
            end = pp[-1][1]
            todo = [(end, [])]
            seen = set()
            while todo:
                t, trans = todo.pop()
                if t in seen:
                    continue
                seen.add(t)
                if trans:
                    pp2 = pure_run(t)
                    if len(pp2) >= 4:
                        nonr2.append(
                            {
                                "start": s,
                                "n": n,
                                "end": end,
                                "transition": trans,
                                "next": t,
                                "nprime": len(pp2) // 4,
                                "history": history(s, parent),
                            }
                        )
                        break
                for u, a, b in g.get(t, []):
                    if a != (1, 1, 2, 2)[t[2]]:
                        continue
                    todo.append((u, trans + [(t, u, a, b)]))
    if len(nonr2) != 4:
        raise AssertionError("declared right-only reset transitions")
    result = {
        "dmax": dmax,
        "states": len(g),
        "roots": len(roots),
        "cyclic_components": cycles,
        "max_pure_edges": pure_max,
        "residual_counts": {
            r: sum(t[0] == r for t in residuals)
            for r in sorted({t[0] for t in residuals})
        },
        "residual_example": residuals[:5],
        "j0_transitions": len(nonr2),
        "examples": nonr2[:10],
    }
    output_path("seed_ledger.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps({k: v for k, v in result.items() if k not in ("examples",)}),
        flush=True,
    )
    if nonr2:
        print("first_j0", json.dumps(nonr2[0]), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[2]) if len(sys.argv) > 2 else 14)
