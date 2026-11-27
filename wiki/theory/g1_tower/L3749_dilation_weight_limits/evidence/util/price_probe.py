"""First test of dilation-averaged common outer weights.

Exact grouped Fourier counts give the L2 error of the averaged weight from
its spatially constant part. Prices are exploratory 1024-bit phase samples.
"""

import json
import math
import random
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np


def orbit(n, m, a, c):
    xs = [n]
    while len(xs) < m:
        x = xs[-1]
        xs.append(x // 2 if x % 2 == 0 else (a * x + c) // 2)
    return xs


def variance(xs, a, K):
    groups = defaultdict(Counter)
    for t, x in enumerate(xs):
        for r, y in enumerate(xs):
            d = x - y
            if d:
                v = 0
                while d % a == 0:
                    d //= a
                    v += 1
                groups[t - r, d][v] += 1
    total = 0
    for counts in groups.values():
        for v, cv in counts.items():
            for w, cw in counts.items():
                total += cv * cw * max(0, K - abs(v - w))
    return Fraction(total, K * K), len(groups)


def test(n, m, a=3, c=1, U=256, L=512):
    xs = orbit(n, m, a, c)
    Ks = [1, 4, 16, 64, 256]
    den = 1 << 1024
    rng = random.Random(15015)
    phases = [rng.getrandbits(1024) for _ in range(U)]
    totals = {K: np.zeros(3) for K in Ks}
    for lo in range(0, U, 16):
        ps = phases[lo : lo + 16]

        def values(mult, ps=ps):
            coef = np.zeros((len(ps), L), complex)
            for t, x in enumerate(xs):
                angles = np.array([((p * mult * x) % den) / den for p in ps])
                coef[:, t] = np.exp(2j * np.pi * angles)
            return np.fft.ifft(coef, axis=1) * L

        V = 1 + abs(values(2)) ** 2
        accum = np.zeros_like(V)
        power = 1
        for j in range(max(Ks)):
            accum += abs(values(power)) ** 2
            K = j + 1
            if K in Ks:
                W = 1 + accum / K
                totals[K] += np.array(
                    [np.log(W).sum(), (V / W).sum(), np.log(V).sum()]
                ) / (U * L)
            power *= a
    rows = []
    for K in Ks:
        var, groups = variance(xs, a, K)
        lj, ratio, mass = totals[K]
        rows.append(
            {
                "K": K,
                "variance_numerator": var.numerator,
                "variance_denominator": var.denominator,
                "variance": float(var),
                "groups": groups,
                "price": float(lj + math.log(ratio)),
                "mass": float(mass),
                "log_weight": float(lj),
                "ratio": float(ratio),
            }
        )
    return {
        "n": n,
        "m": m,
        "a": a,
        "c": c,
        "distinct": len(set(xs)) == m,
        "U": U,
        "L": L,
        "unfiltered_price": math.log(m + 1),
        "rows": rows,
    }


if __name__ == "__main__":
    (Path(__file__).parents[1] / "output").mkdir(exist_ok=True)
    results = []
    for args in [
        (5, 4, 3, 1),
        (27, 33, 3, 1),
        (9785245695, 33, 3, 1),
        (1, 32, 3, 1),
        (5, 33, 3, -1),
        (13, 35, 5, 1),
    ]:
        row = test(*args)
        results.append(row)
        print(json.dumps(row), flush=True)
    (Path(__file__).parents[1] / "output" / "probe.json").write_text(
        json.dumps(results, indent=2) + "\n"
    )
