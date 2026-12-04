"""Cubical unit-carry chain map: exact differential and actual-height exits.

These are full integer-coordinate cubes, not claimed legal firing cubes.
The first test determines whether this enlargement has the desired trace.
"""

import json
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
import carry_boundary as carry


def add(output, key, value):
    if key is not None:
        output[key] += value
        if not output[key]:
            del output[key]


class Complex:
    def __init__(self, q, m, c, H):
        self.det, self.x = carry.profile(q, m, c)
        self.D = abs(self.det)
        self.r = len(q)
        self.H = H
        self.gen = carry.generator(q, m, self.det)
        self.u = int(self.x[0] * self.det) * pow(m ** (self.r - 1), -1, self.D) % self.D
        self.rho_cache = {}
        self.kappa_cache = {}

    def rho(self, g):
        if g not in self.rho_cache:
            self.rho_cache[g] = tuple((carry.fraction(g * v) for v in self.gen))
        return self.rho_cache[g]

    def kappa(self, g):
        if g not in self.kappa_cache:
            gp = (g + self.u) % self.D
            k = tuple((v + s - t for v, s, t in zip(self.x, self.rho(g), self.rho(gp))))
            if not (carry.integral(k) and min(k) >= 0):
                raise AssertionError("carry_chains.py: obligation at source line 46")
            self.kappa_cache[g] = tuple((int(v) for v in k))
        return self.kappa_cache[g]

    def project(self, g, n, mask):
        if min(n) < 0:
            raise ValueError("The cube is below its positive orthant")
        upper = self.H if g == 0 else self.H - 1
        return (g, n, mask) if max(n) <= upper else None

    def boundary(self, cell):
        g, n, mask = cell
        result = defaultdict(int)
        sign = 1
        for i in range(self.r):
            if mask >> i & 1:
                face = mask ^ 1 << i
                plus = list(n)
                plus[i] += 1
                add(result, self.project(g, tuple(plus), face), sign)
                add(result, self.project(g, n, face), -sign)
                sign = -sign
        return dict(result)

    def unit(self, cell):
        g, n, mask = cell
        nn = tuple((v + k for v, k in zip(n, self.kappa(g))))
        return self.project((g + self.u) % self.D, nn, mask)

    def apply_boundary(self, chain):
        result = defaultdict(int)
        for cell, coefficient in chain.items():
            for image, sign in self.boundary(cell).items():
                add(result, image, coefficient * sign)
        return dict(result)

    def apply_unit(self, chain):
        result = defaultdict(int)
        for cell, coefficient in chain.items():
            add(result, self.unit(cell), coefficient)
        return dict(result)

    def check(self, cell):
        if not not self.apply_boundary(self.boundary(cell)):
            raise AssertionError("carry_chains.py: obligation at source line 90")
        image = self.unit(cell)
        left = {} if image is None else self.boundary(image)
        right = self.apply_unit(self.boundary(cell))
        if not left == right:
            raise AssertionError("carry_chains.py: obligation at source line 94")
        return (int(image is not None), int(bool(left)))


def test(name, q, m=3, c=1, full=False):
    _, x = carry.profile(q, m, c)
    actual_height = max((carry.floor(v) + (v.denominator != 1) for v in x))
    rows = []
    heights = (0, 1, 2) if full else (actual_height, actual_height + 1)
    for H in heights:
        chain = Complex(q, m, c, H)
        checked = nonzero_images = nonzero_boundaries = 0
        if full:
            for g in range(chain.D):
                width = H + int(g == 0)
                for n in product(range(width), repeat=chain.r):
                    for mask in range(1 << chain.r):
                        alive, d_alive = chain.check((g, n, mask))
                        checked += 1
                        nonzero_images += alive
                        nonzero_boundaries += d_alive
        else:
            groups = {0, 1 % chain.D, chain.D - 1, chain.u, -chain.u % chain.D}
            i = max(range(chain.r), key=lambda j: x[j])
            j = (i + 1) % chain.r
            masks = {0, 1 << i, 1 << j, 1 << i | 1 << j}
            if chain.r <= 9:
                masks.add((1 << chain.r) - 1)
            for g in groups:
                cap = H if g == 0 else H - 1
                if cap < 0:
                    continue
                target_cap = H if (g + chain.u) % chain.D == 0 else H - 1
                starts = {tuple([0] * chain.r), tuple([cap] * chain.r)}
                cut = tuple((max(0, min(cap, target_cap - k)) for k in chain.kappa(g)))
                starts.add(cut)
                for axis in (i, j):
                    n = list(cut)
                    n[axis] = min(cap, n[axis] + 1)
                    starts.add(tuple(n))
                for n in starts:
                    for mask in masks:
                        alive, d_alive = chain.check((g, n, mask))
                        checked += 1
                        nonzero_images += alive
                        nonzero_boundaries += d_alive
        rows.append(
            {
                "H": H,
                "cells_checked": checked,
                "nonzero_unit_images": nonzero_images,
                "nonzero_commuting_boundaries": nonzero_boundaries,
            }
        )
    return {"name": name, "checks": rows}


def main():
    fixtures = [
        ("terminal", (4,), 3, 1),
        ("rational_19_over_5", (2, 2, 8), 3, 1),
        ("rational_5_over_7", (2, 8), 3, 1),
        ("production_five_A", (2, 2, 32), 5, 1),
        ("production_five_B", (2, 8, 8), 5, 1),
        ("minus_three_1", (2,), 3, -1),
        ("minus_three_2", (2, 4), 3, -1),
        ("minus_three_7", (2, 2, 2, 4, 2, 2, 16), 3, -1),
        ("threshold_ten", (2, 2, 2, 2, 4, 4, 2, 4, 10), 3, 1),
    ]
    results = []
    for args in fixtures:
        if len(args[1]) <= 3:
            results.append(test(*args, full=True))
        results.append(test(*args, full=False))
    for name in ("wide_word.json", "prime_word.json"):
        word = carry.load_word(name)
        results.append(test(name, tuple((2**a for a in word))))
    if not (F(2) > 1 and carry.tail(F(2), 2) == 1):
        raise AssertionError("carry_chains.py: obligation at source line 168")
    if not carry.tail(F(1), 2) == 0:
        raise AssertionError("carry_chains.py: obligation at source line 171")
    for a in (2, 3):
        if not 1 + carry.tail(F(0) - 1, a) == 0:
            raise AssertionError("carry_chains.py: obligation at source line 173")
        if not 1 + carry.tail(F(1) - 1, a) == 1:
            raise AssertionError("carry_chains.py: obligation at source line 174")
        if not 1 + carry.tail(F(-1) - 1, a) == 0:
            raise AssertionError("carry_chains.py: obligation at source line 175")
        for y in range(-2, 4):
            fy = 1 + carry.tail(F(y) - 1, a)
            if not int(y >= 1) == int(fy >= 1):
                raise AssertionError("carry_chains.py: obligation at source line 178")
        for y in range(-3, 3):
            if not int(y >= 0) == int(carry.tail(F(y), a) >= 0):
                raise AssertionError("carry_chains.py: obligation at source line 180")
    output = {
        "fixtures": results,
        "upper_boundary_contraction_counterexample": {
            "terminal_q": 4,
            "H": 1,
            "discarded_y": 2,
            "binary_tail": 1,
        },
        "conjugate_identity_obstruction": {
            "q": 4,
            "m": 3,
            "x": 1,
            "raw_binary_edge": [1, 0],
            "distinct_centered_components": [1, 0],
            "centered_return_edge": [-1, 0],
            "distinct_raw_components": [-1, 0],
        },
    }
    (HERE / "carry_chains.json").write_text(json.dumps(output, indent=2) + "\n")
    print("all d^2 and unit-boundary checks passed")
    print(
        "cells",
        sum((row["cells_checked"] for result in results for row in result["checks"])),
    )
    print(
        "nonzero commuting boundaries",
        sum(
            (
                row["nonzero_commuting_boundaries"]
                for result in results
                for row in result["checks"]
            )
        ),
    )


if __name__ == "__main__":
    main()
