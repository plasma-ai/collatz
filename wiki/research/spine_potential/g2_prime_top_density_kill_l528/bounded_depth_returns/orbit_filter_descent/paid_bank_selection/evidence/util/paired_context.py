"""Exact common-slope paired-clock recodings with finite future context.

Input blocks 1101110/1110110; output any length-seven weight-five word.
For context length L, whole-cylinder integrality forces alpha=a/128**L.
All offsets in the extremum interval and all CSP branches are checked.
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

INPUT = ("1101110", "1110110")
C = (287, 251)


def carry(word):
    c = 0
    for j, bit in enumerate(word):
        if int(bit):
            c = 3 * c + 2**j
    return c


OUT = {carry(w): "".join(map(str, w)) for w in product((0, 1), repeat=7) if sum(w) == 5}


def ceildiv(a, b):
    return -((-a) // b)


class Model:
    def __init__(self, L):
        self.L = L
        self.D = 128**L
        self.size = 2**L
        self.residues = []
        self.cin = []
        self.edges = []
        for s in range(self.size):
            bits = [int(c) for c in format(s, f"0{L}b")]
            word = "".join(INPUT[b] for b in bits)
            self.residues.append((-carry(word) * pow(3**(5 * L), -1, self.D)) % self.D)
            self.cin.append(C[bits[0]])
            for f in (0, 1):
                self.edges.append((s, (2 * s + f) % self.size))

    def solve(self, a):
        D = self.D
        lo = ceildiv(a * min(C) - D * max(OUT), 115)
        hi = (a * max(C) - D * min(OUT)) // 115
        values = []
        for r in self.residues:
            residue = (-a * r) % D
            first = residue + D * ceildiv(lo - residue, D)
            values.append(list(range(first, hi + 1, D)))
        domains = [set(range(len(v))) for v in values]
        edges = []
        adjacency = [[] for _ in domains]
        for s, t in self.edges:
            allowed = set()
            for i, bs in enumerate(values[s]):
                for j, bt in enumerate(values[t]):
                    if s == t and i != j:
                        continue
                    num = 128 * bt - 243 * bs + a * self.cin[s]
                    if num % D == 0 and num // D in OUT:
                        allowed.add((i, j))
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

        return search(domains)

    def replay(self, a, offsets):
        for s, t in self.edges:
            numerator = 128 * offsets[t] - 243 * offsets[s] + a * self.cin[s]
            if not (numerator % self.D == 0):
                raise RuntimeError('Failed obligation: numerator % self.D == 0')
            word = OUT[numerator // self.D]
            # A single positive finite lift of L+1 blocks is enough to
            # calibrate the algebra against direct literal stepping.
            labels = format(s, f"0{self.L}b") + str(t % 2)
            inp = "".join(INPUT[int(e)] for e in labels)
            modulus = 2 ** len(inp)
            x = (-carry(inp) * pow(3 ** (5 * (self.L + 1)), -1, modulus)) % modulus
            while a * x + offsets[s] <= 0:
                x += modulus
            if not ((a * x + offsets[s]) % self.D == 0):
                raise RuntimeError('Failed obligation: (a * x + offsets[s]) % self.D == 0')
            y = (a * x + offsets[s]) // self.D
            for bit in word:
                if not (y % 2 == int(bit)):
                    raise RuntimeError('Failed obligation: y % 2 == int(bit)')
                y = (3 * y + 1) // 2 if y % 2 else y // 2
            xn = (243 * x + self.cin[s]) // 128
            if not (y * self.D == a * xn + offsets[t]):
                raise RuntimeError('Failed obligation: y * self.D == a * xn + offsets[t]')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lengths", nargs="*", type=int, default=[1, 2])
    args = parser.parse_args()
    rows = []
    for L in args.lengths:
        start = time.monotonic()
        model = Model(L)
        maps = []
        for a in range(1, model.D):
            b = model.solve(a)
            if b is not None:
                model.replay(a, b)
                maps.append(dict(alpha=str(Fraction(a, model.D)),
                                 offsets=[str(Fraction(x, model.D)) for x in b]))
        if not (model.solve(model.D) is not None):
            raise RuntimeError('Failed obligation: model.solve(model.D) is not None')
        row = dict(context=L, slopes_tested=model.D - 1, maps=maps,
                   seconds=round(time.monotonic() - start, 3))
        rows.append(row)
        print(json.dumps(row), flush=True)
    target = output_path("paired_context_" + "_".join(map(str, args.lengths)) + ".json")
    target.write_text(json.dumps(rows, indent=2) + "\n")
