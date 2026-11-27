"""Exact cross-checks for the mixed-scale determinant and machine scan."""

from shared_exact import need, OUTPUT, UTIL
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import random
import struct
import subprocess
import sys

from shared_exact import cycle, load, floor_log2, annular, coefficients


def run():
    here = OUTPUT
    _, _, d, ns, xs = cycle(load("W1"))
    ls, us = annular(xs)
    hs = list(map(floor_log2, xs))
    H = max(hs)
    count = 0
    rng = random.Random(2308)
    for _ in range(2000):
        ids = sorted(rng.sample(range(len(ns)), 3), key=hs.__getitem__)
        i, j, k = ids
        a, b = hs[j] - hs[i], hs[k] - hs[j]
        if a == 0 or b == 0:
            continue
        R = (1 << a) - 1
        g = (1 << gcd(a, b)) - 1
        C = (1 << a) * (ns[i] - ns[j])
        E = ns[j] - (ns[i] << a)
        B = (C << b) + E + R * ns[k]
        ordered, cs = coefficients(ids, ls, us)
        actual = sum(c * ls[z] * ns[z] for z, c in zip(ordered, cs))
        expected = (B << (b + H - hs[k])) // g
        need(
            abs(actual) == abs(expected),
            "mixed_validation: abs(actual) == abs(expected)",
        )
        count += 1

    M, M2 = 3**39, 1 << 128
    patterns = [(1, 0, 0, 0, 0)]
    for _ in range(60):
        e = rng.randrange(M2)
        patterns.append(
            (
                rng.randrange(1, 1 << 36),
                rng.randrange(M),
                rng.randrange(M),
                e % (1 << 64),
                e >> 64,
            )
        )
    highs = [(0, 0, 0, 0)]
    for _ in range(80):
        n = rng.randrange(M2)
        highs.append((rng.randrange(M), rng.randrange(M), n % (1 << 64), n >> 64))
    z2 = z3 = 0
    for R, A, B, elo, ehi in patterns:
        for weight, n3, nlo, nhi in highs:
            z2 += (elo + (ehi << 64) + R * (nlo + (nhi << 64))) % M2 == 0
            z3 += (A * weight + R * n3 + B) % M == 0
    inp = here / "mixed_scan_validation.bin"
    with inp.open("wb") as fp:
        fp.write(struct.pack("<3Q", len(patterns), len(highs), M))
        for row in patterns:
            fp.write(struct.pack("<5Q", *row))
        for row in highs:
            fp.write(struct.pack("<4Q", *row))
    scan = json.loads(
        subprocess.run(
            [str(here / "mixed_triangles_scan"), str(inp)],
            check=True,
            capture_output=True,
            text=True,
        ).stdout
    )
    need(
        scan["zero_mod2_128"] == z2 and scan["zero_mod3_39"] == z3 and z2 and z3,
        "mixed_validation: scan['zero_mod2_128'] == z2 and scan['zero_mod3_39'] == z3 and z2 and z3",
    )
    out = dict(
        literal_determinant_identities=count,
        synthetic_modular_comparisons=len(patterns) * len(highs),
        exact_python_zero_counts=[z2, z3],
        machine_scan=scan,
    )
    (here / "mixed_validation.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out))
