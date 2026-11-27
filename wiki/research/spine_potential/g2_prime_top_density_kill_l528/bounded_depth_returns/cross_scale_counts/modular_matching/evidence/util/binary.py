"""Exact binary refinement tables over the complete guarded cylinders."""

from collections import Counter
from fractions import Fraction

from . import cylinders as arithmetic
from .cylinders import require
from .matching import matching_count


def complete_prefix_test():
    bands = []
    for b in range(3, 47):
        F, _ = arithmetic.future_set(b)
        P, _, _ = arithmetic.past_set(b)
        bands.append((b, [a // 4 for a in F], [p // 4 for p in P]))
    counts = {b: {} for b in range(3, 47)}
    for k in range(2, 46):
        modulus = 2**k
        aggregates = {}
        total = 0
        for b, F, P in bands:
            fs = Counter(a % modulus for a in F)
            ps = Counter(p % modulus for p in P)
            for u, f in fs.items():
                for v, p in ps.items():
                    r = (u - v) % modulus
                    n = f * p
                    d2 = -n * (f + p - 1)
                    d3 = 2 * n * (f * f + p * p + 3 * f * p - 3 * f - 3 * p + 2)
                    values = aggregates.setdefault(r, [0, 0, 0])
                    a, c2, c3 = values
                    total -= a**3 + 3 * a * c2 + c3
                    values[0] += n
                    values[1] += d2
                    values[2] += d3
                    a, c2, c3 = values
                    total += a**3 + 3 * a * c2 + c3
            counts[b][k] = total
    output = []
    for b, byk in counts.items():
        rows = []
        for k in range(2, b - 1):
            mu, nxt = (byk[k], byk[k + 1])
            require(
                (4 * nxt - mu) % 3 == 0, "Exact obligation: (4 * nxt - mu) % 3 == 0"
            )
            W = (4 * nxt - mu) // 3
            rows.append(
                {
                    "k": k,
                    "T": mu,
                    "T_next": nxt,
                    "W": W,
                    "defect16": max(0, 16 * W - mu),
                }
            )
        worst = max(rows, key=lambda r: r["defect16"], default={})
        A = Fraction(worst.get("defect16", 0), 16 * b * b)
        output.append({"B": b, "A_needed": str(A), "worst": worst, "rows": rows})
        require(A <= 2, "finite binary allowance A=2")
    winner = max(output, key=lambda r: Fraction(r["A_needed"]))
    require(
        Fraction(winner["A_needed"]) == Fraction(5311, 2704), "maximum binary allowance"
    )
    require(
        sum(len(row["rows"]) for row in output) == 946, "binary inequality coverage"
    )
    return output


def larger_matching_test():
    bands = []
    out = []
    for b in range(3, 55):
        F, _ = arithmetic.future_set(b)
        P, _, _ = arithmetic.past_set(b)
        bands.append(([a // 4 for a in F], [p // 4 for p in P]))
        if b not in (50, 54):
            continue
        rows = []
        old = matching_count(bands, 2)[0]
        for k in range(2, b - 1):
            new = matching_count(bands, k + 1)[0]
            require(
                (4 * new - old) % 3 == 0, "Exact obligation: (4 * new - old) % 3 == 0"
            )
            W = (4 * new - old) // 3
            row = {
                "k": k,
                "T": old,
                "T_next": new,
                "W": W,
                "defect16": max(0, 16 * W - old),
            }
            rows.append(row)
            require(
                row["defect16"] <= 32 * b * b, "extended finite binary allowance A=2"
            )
            old = new
            if not old:
                break
        worst = max(rows, key=lambda r: r["defect16"])
        record = {
            "B": b,
            "pairs": sum(len(F) * len(P) for F, P in bands),
            "rows": rows,
            "worst": worst,
            "A_needed": str(Fraction(worst["defect16"], 16 * b * b)),
            "first_empty": rows[-1]["k"] + 1 if not old else None,
        }
        out.append(record)
    return out
