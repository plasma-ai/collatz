#!/usr/bin/env python3
"""Exact toy resultant trichotomy for the global-relation-transfer stretch."""

from __future__ import annotations

import argparse
import json
import math


PHI = {
    6: [1, -1, 1],
    18: [1, 0, 0, -1, 0, 0, 1],
    28: [1, 0, -1, 0, 1, 0, -1, 0, 1, 0, -1, 0, 1],
}


def trim(f: list[int]) -> list[int]:
    while len(f) > 1 and f[-1] == 0:
        f.pop()
    return f


def mul(f: list[int], g: list[int]) -> list[int]:
    out = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            out[i + j] += x * y
    return trim(out)


def det_bareiss(a: list[list[int]]) -> int:
    a = [row[:] for row in a]
    n = len(a)
    if n == 0:
        return 1
    sign, prev = 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * p - a[i][k] * a[k][j]) // prev
        prev = p
    return sign * a[-1][-1]


def resultant(f_low: list[int], g_low: list[int]) -> int:
    f = list(reversed(trim(f_low[:])))
    g = list(reversed(trim(g_low[:])))
    m, n = len(f) - 1, len(g) - 1
    if n < 0:
        return 0
    rows = []
    for i in range(n):
        rows.append([0] * i + f + [0] * (n - 1 - i))
    for i in range(m):
        rows.append([0] * i + g + [0] * (m - 1 - i))
    return det_bareiss(rows)


def eval_mod(f: list[int], x: int, p: int) -> int:
    y = 0
    for c in reversed(f):
        y = (y * x + c) % p
    return y


def trim_mod(f: list[int], p: int) -> list[int]:
    f = [x % p for x in f]
    while len(f) > 1 and f[-1] == 0:
        f.pop()
    return f


def rem_mod(f: list[int], g: list[int], p: int) -> list[int]:
    f = trim_mod(f, p)
    g = trim_mod(g, p)
    inv = pow(g[-1], -1, p)
    while len(f) >= len(g) and f != [0]:
        coeff = f[-1] * inv % p
        shift = len(f) - len(g)
        for i, c in enumerate(g):
            f[i + shift] = (f[i + shift] - coeff * c) % p
        f = trim_mod(f, p)
    return f


def gcd_degree_mod(f: list[int], g: list[int], p: int) -> int:
    f, g = trim_mod(f, p), trim_mod(g, p)
    while g != [0]:
        f, g = g, rem_mod(f, g, p)
    return len(f) - 1


def primes_upto(n: int) -> list[int]:
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(math.isqrt(p)) + 1))]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime-cap", required=True, type=int)
    args = parser.parse_args()
    assert 29 <= args.prime_cap <= 997
    out = []
    for d, phi in PHI.items():
        systems = {
            "global_zero": [0],
            "cyclotomic_degenerate": mul(phi, [-1, 1]),
            "generic_control": [2, 1, 1],
        }
        if d == 6:
            # The route's smallest recorded witness (T-1)(T^3+1).
            systems["recorded_R6"] = mul([-1, 1], [1, 0, 0, 1])
        for name, r in systems.items():
            if r == [0]:
                res = 0
                branch = "zero polynomial/global"
                checks = []
            else:
                res = resultant(phi, r)
                branch = "cyclotomic-degenerate" if res == 0 else "nonzero resultant"
                checks = []
                for p in primes_upto(args.prime_cap):
                    common = gcd_degree_mod(phi, r, p) > 0
                    divides = res % p == 0
                    checks.append({"p": p, "common_root_over_algebraic_closure": common, "p_divides_resultant": divides})
                    assert common == divides
            out.append({"d": d, "system": name, "R": r, "resultant": res, "branch": branch, "prime_checks": checks})

    recorded = next(r for r in out if r["system"] == "recorded_R6")
    assert recorded["resultant"] == 0 and recorded["R"] != [0]
    print(json.dumps(out, indent=2))
    print("PROBE_OK")


if __name__ == "__main__":
    main()
