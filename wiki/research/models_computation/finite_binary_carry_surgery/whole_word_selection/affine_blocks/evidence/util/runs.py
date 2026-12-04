"""Finite scalar run replacements with complete affine phase comparisons."""

import itertools
from fractions import Fraction as F

from .checks import require


def affine(w):
    a, b = (F(1), F(0))
    phases = [(a, b)]
    for bit in w:
        a, b = (3 * a / 2, (3 * b + 1) / 2) if bit == "1" else (a / 2, b / 2)
        phases.append((a, b))
    return (a, b, phases)


def numerator(w):
    a, b, _ = affine(w)
    return int(b * 2 ** len(w))


def cap_threshold(w, v):
    n = len(w) // 4
    _, _, src = affine(w)
    _, _, dst = affine(v)
    A, B = src[4 * (n - 1) + 2]
    ratio = F(numerator(v), numerator(w))
    lower = F(0)
    for a, b in dst:
        slope = A - a * ratio
        if slope <= 0:
            return None
        lower = max(lower, (b - B) / slope)
    return (ratio, lower, A, B)


def check():
    rows = []
    for n in range(1, 6):
        w = "1101" * n
        S = numerator(w)
        require(S == 23 * (27**n - 16**n) // 11, "S == 23 * (27 ** n - 16 ** n) // 11")
        found = []
        for ones in itertools.combinations(range(1, 4 * n), 3 * n - 1):
            positions = {0, *ones}
            v = "".join(("1" if j in positions else "0" for j in range(4 * n)))
            Sv = numerator(v)
            if Sv % 23:
                continue
            cap = cap_threshold(w, v)
            if cap is None:
                continue
            ratio, threshold, _, _ = cap
            found.append(
                {"v": v, "S": Sv, "ratio": str(ratio), "threshold": str(threshold)}
            )
        found.sort(key=lambda r: (F(r["threshold"]), F(r["ratio"]), r["v"]))
        row = {
            "blocks": n,
            "w": w,
            "S": S,
            "candidates": len(found),
            "best": found[:12],
        }
        rows.append(row)
        pass
    require(
        [row["candidates"] for row in rows] == [0, 0, 2, 21, 144],
        "finite scalar run counts",
    )
    require(
        [row["threshold"] for row in rows[2]["best"]] == ["0", "0"],
        "both three-run repairs cap all positive inputs",
    )
    return {"scalar_run_counts": [row["candidates"] for row in rows]}
