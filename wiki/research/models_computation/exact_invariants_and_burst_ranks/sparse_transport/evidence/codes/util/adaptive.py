"""First test: does the unequal-degree pinch survive arbitrary macro codes?

Exact rational Padé, with the evaluated remainder's nonzero valuation checked
against a tail lower bound using k>=19. This is a finite certificate test,
not an irrationality theorem for the tested infinite deterministic sequences.
"""

import json
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

from .common import require as check


def v2(q):
    q = F(q)
    if not q:
        return 10**9
    a, b = abs(q.numerator), q.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def solve(A, b):
    a = [row[:] + [rhs] for row, rhs in zip(A, b)]
    n = len(a)
    for col in range(n):
        pivot = next((i for i in range(col, n) if a[i][col]), None)
        if pivot is None:
            return None
        a[col], a[pivot] = a[pivot], a[col]
        z = a[col][col]
        a[col] = [x / z for x in a[col]]
        for i in range(n):
            if i != col and a[i][col]:
                z = a[i][col]
                a[i] = [x - z * y for x, y in zip(a[i], a[col])]
    return [row[-1] for row in a]


def run(code, m, n):
    f = [F(1)]
    for k in code:
        f.append(f[-1] * F(2 ** (k + 11), 3**k))
    Q1 = solve(
        [[f[t - k] for k in range(1, n + 1)] for t in range(m + 1, m + n + 1)],
        [-f[t] for t in range(m + 1, m + n + 1)],
    )
    if Q1 is None:
        return {"m": m, "n": n, "singular": True}
    Q = [F(1)] + Q1

    def coeff(t):
        return sum((Q[k] * f[t - k] for k in range(min(n, t) + 1)), F(0))

    if any(coeff(t) for t in range(m + 1, m + n + 1)):
        raise ValueError("linear solve failed")
    qv = sum(Q, F(0))
    pv = sum((coeff(t) for t in range(m + 1)), F(0))
    clearing = lcm(qv.denominator, pv.denominator)
    A = int(clearing * qv)
    B = int(clearing * pv)
    content = gcd(A, B)
    scale = F(clearing, content)
    A //= content
    B //= content
    values = []
    for t in range(m + n + 1, len(f)):
        if coeff(t):
            values.append((v2(scale * coeff(t)), t))
    least = min(x[0] for x in values)
    unique = [t for val, t in values if val == least]
    lower_tail = min(
        v2(scale * Q[k]) + v2(f[-1 - k]) + 30 for k in range(n + 1) if Q[k]
    )
    certified = len(unique) == 1 and lower_tail > least
    bits = max(abs(A).bit_length(), abs(B).bit_length())
    return {
        "m": m,
        "n": n,
        "integer_pair_height_bits": bits,
        "remainder_v2": least,
        "unique_least_term": unique,
        "tail_lower_v2": lower_tail,
        "valuation_certified": certified,
        "precision_minus_height_bits": least - bits,
        "code_prefix": code[: m + n + 2],
    }


def run_suite():
    assets = Path(__file__).resolve().parents[1] / "assets" / "pade_witnesses.json"
    fixture = json.loads(assets.read_text())
    codes = {
        "affine": [19 + i for i in range(96)],
        "thue_morse": [19 + i.bit_count() % 2 for i in range(96)],
        "periodic_perturbed_affine": [20 + i + (-1) ** i for i in range(96)],
        "irregular": fixture["irregular_code"],
    }
    check(
        len(codes["irregular"]) == 96
        and all(19 <= k <= 32 for k in codes["irregular"]),
        "retained irregular code domain",
    )
    check(
        all(len(code) == 96 and all(k >= 19 for k in code) for code in codes.values()),
        "direct finite code domains",
    )
    rows = {
        name: [run(code, 3 * r, 2 * r) for r in range(1, 9)]
        for name, code in codes.items()
    }
    for name, rr in rows.items():
        for i, row in enumerate(rr):
            if name == "thue_morse" and i == 4:
                check(
                    row.get("singular", False), "specified singular Thue-Morse system"
                )
            else:
                check(
                    row.get("valuation_certified", False),
                    "direct evaluated valuation certified",
                )
    for witness in fixture["direct"]:
        row = rows[witness["code"]][witness["r"] - 1]
        for key in [
            "integer_pair_height_bits",
            "remainder_v2",
            "precision_minus_height_bits",
            "unique_least_term",
            "tail_lower_v2",
        ]:
            check(row[key] == witness[key], "direct counterexample " + key)
    return rows
