"""Check the repaired equal-three-arc obstruction and full-D twist identity."""

from checks import require
from output_paths import OUTPUT_DIR as OUT
from itertools import product
from math import gcd
from pathlib import Path
import json, sys
from word_core import comps, carry, heights


def euclid(a, b):
    if not b:
        return (a, 1, 0)
    g, x, y = euclid(b, a % b)
    return (g, y, x - a // b * y)


out = []
for k, a, m in [(2, 3, 3), (3, 5, 3), (4, 7, 3), (2, 4, 5), (3, 7, 5)]:
    X = 2**a
    Y = m**k
    P = X * X + X * Y + Y * Y
    words = list(comps(k, a))
    pairs = 0
    require(
        all((0 < carry(w, m) < X * Y for w in words)),
        "all((0 < carry(w, m) < X * Y for w in words))",
    )
    for u, v, w in product(words, repeat=3):
        c1 = carry(v, m)
        c2 = carry(w, m)
        s = u + v + w
        t = u + w + v
        require(
            carry(t, m) - carry(s, m) == X * (X - Y) * (c1 - c2),
            "carry(t, m) - carry(s, m) == X * (X - Y) * (c1 - c2)",
        )
        if carry(s, m) % P == carry(t, m) % P == 0:
            pairs += 1
            require(
                c1 == c2 and v == w and (s == t), "c1 == c2 and v == w and (s == t)"
            )
    out.append(
        {
            "kind": "equal_three_arcs",
            "k": k,
            "a": a,
            "m": m,
            "P": P,
            "triples": len(words) ** 3,
            "both_admitted": pairs,
            "changed_targets": 0,
        }
    )
for K, A, m in [(6, 10, 3), (9, 15, 3), (15, 25, 3), (4, 8, 5), (6, 14, 5)]:
    g = gcd(K, A)
    k = K // g
    a = A // g
    D = abs(2**A - m**K)
    _, u, v0 = euclid(k, a)
    v = -v0
    require(u * k - v * a == 1, "u * k - v * a == 1")
    rho = pow(2, a, D) * pow(pow(m, k, D), -1, D) % D
    t = pow(2, u, D) * pow(m, -v, D) % D
    tested = 0
    sample = [(1,) * (K - 1) + (A - K + 1,)]
    if (K, A, m) == (15, 25, 3):
        sample.append((1, 1, 3) * 5)
    else:
        sample = list(comps(K, A))[:3000]
    for w in sample:
        S = 0
        z = 0
        for i, e in enumerate(w):
            H = a * i - k * S
            W = u * i - v * S
            z = (z + pow(t, -H, D) * pow(rho, W, D)) % D
            S += e
        fac = pow(t, a * (K - 1), D) * pow(rho, -u * (K - 1), D) % D
        require(carry(w, m) % D == fac * z % D, "carry(w, m) % D == fac * z % D")
        tested += 1
    out.append(
        {"kind": "full_D_twist", "K": K, "A": A, "m": m, "D": D, "tested": tested}
    )
p = OUT / "three_blocks.json"
p.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out))
