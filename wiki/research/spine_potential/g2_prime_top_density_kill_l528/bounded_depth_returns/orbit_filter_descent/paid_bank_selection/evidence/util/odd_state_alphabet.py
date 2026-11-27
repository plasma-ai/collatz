"""Exact CSP first test for odd-residue repair into all 5-of-7 words.

Search all whole-cylinder common slopes 0<alpha<17/32 for the chosen odd
modulus and one current-block look-ahead. Finite offset bounds are derived,
not imposed cutoffs. A failure is scoped to this finite arithmetic model.
"""

import argparse
from collections import deque
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def output_path(name):
    path = Path(__file__).resolve().parents[1] / "output"
    path.mkdir(exist_ok=True)
    return path / name

import time


def carry(word):
    c = 0
    for j, bit in enumerate(word):
        if bit:
            c = 3 * c + 2 ** j
    return c


OUT = {carry(w): "".join(map(str, w)) for w in product((0, 1), repeat=7) if sum(w) == 5}
C = (287, 251)
RES = [(-c * pow(243, -1, 128)) % 128 for c in C]


def ceildiv(a, b):
    return -((-a) // b)


def solve(M, a):
    D = 128 * M
    inv = pow(128, -1, M) if M > 1 else 0
    lo = ceildiv(a * min(C) - D * max(OUT), 115)
    hi = (a * max(C) - D * min(OUT)) // 115
    values = []
    for r in range(M):
        for e in (0, 1):
            x = RES[e] + 128 * (((r - RES[e]) * inv) % M)
            residue = (-a * x) % D
            first = residue + D * ceildiv(lo - residue, D)
            values.append(list(range(first, hi + 1, D)))
    domains = [set(range(len(v))) for v in values]
    edges = []
    adjacency = [[] for _ in domains]
    for r in range(M):
        for e in (0, 1):
            s = 2 * r + e
            rn = ((243 * r + C[e]) * inv) % M
            for f in (0, 1):
                t = 2 * rn + f
                allowed = set()
                for i, bs in enumerate(values[s]):
                    for j, bt in enumerate(values[t]):
                        num = 128 * bt - 243 * bs + a * C[e]
                        if num % D == 0 and num // D in OUT:
                            allowed.add((i, j))
                if s == t:
                    allowed = {(i, j) for i, j in allowed if i == j}
                if not allowed:
                    return None
                k = len(edges)
                edges.append((s, t, allowed))
                adjacency[s].append(k)
                adjacency[t].append(k)

    def propagate(ds):
        queue = deque(range(len(edges)))
        queued = set(queue)
        while queue:
            k = queue.popleft()
            queued.discard(k)
            s, t, allowed = edges[k]
            pairs = {(i, j) for i, j in allowed if i in ds[s] and j in ds[t]}
            if not pairs:
                return False
            for vertex, support in [(s, {i for i, _ in pairs}), (t, {j for _, j in pairs})]:
                narrowed = ds[vertex] & support
                if not narrowed:
                    return False
                if narrowed != ds[vertex]:
                    ds[vertex] = narrowed
                    for edge in adjacency[vertex]:
                        if edge not in queued:
                            queued.add(edge)
                            queue.append(edge)
        return True

    def search(ds):
        if not propagate(ds):
            return None
        remaining = [i for i in range(len(ds)) if len(ds[i]) > 1]
        if not remaining:
            return [values[i][next(iter(d))] for i, d in enumerate(ds)]
        vertex = min(remaining, key=lambda i: len(ds[i]))
        for value in sorted(ds[vertex]):
            branch = [set(d) for d in ds]
            branch[vertex] = {value}
            result = search(branch)
            if result is not None:
                return result
        return None

    solution = search(domains)
    if solution is not None:
        for s, t, _ in edges:
            num = 128 * solution[t] - 243 * solution[s] + a * C[s % 2]
            if num % D or num // D not in OUT:
                raise RuntimeError("bad reconstructed CSP solution")
    return solution


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("moduli", nargs="*", type=int, default=[1, 3, 5, 9, 23])
    args = parser.parse_args()
    rows = []
    for M in args.moduli:
        start = time.monotonic()
        found = None
        for a in range(1, 68 * M):
            offsets = solve(M, a)
            if offsets is not None:
                found = dict(alpha=str(Fraction(a, 128 * M)),
                             offsets=[str(Fraction(b, 128 * M)) for b in offsets])
                break
        if solve(M, 68 * M) is None:
            raise RuntimeError("known B calibration missing")
        row = dict(modulus=M, searched_slopes=a, first_below_B=found,
                   B_calibration="pass", seconds=round(time.monotonic() - start, 3))
        rows.append(row)
        print(json.dumps(row), flush=True)
    target = output_path("odd_state_alphabet_" + "_".join(map(str, args.moduli)) + ".json")
    target.write_text(json.dumps(rows, indent=2) + "\n")
