"""Literal triple/gcd check of the band-25 path obstruction and ternary terms."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd

from . import cylinders as arithmetic
from .cylinders import require
from .matching import matching_modulus
from .radix import rho


def run():
    bands = []
    edges = []
    B = 25
    for b in range(3, B + 1):
        F, _ = arithmetic.future_set(b)
        P, _, _ = arithmetic.past_set(b)
        L, K = arithmetic.targets(b)
        require(
            all(arithmetic.direct_future(a, L) for a in F),
            "Exact obligation: all((arithmetic.direct_future(a, L) for a in F))",
        )
        require(
            all(arithmetic.direct_past(p, K) for p in P),
            "Exact obligation: all((arithmetic.direct_past(p, K) for p in P))",
        )
        bands.append(([a // 4 for a in F], [p // 4 for p in P]))
        edges.extend((b, a // 4, p // 4) for a in F for p in P)
    shapes = Counter()
    ternary = {m: [0, 0, 0] for m in (4, 8, 16)}
    for triple in combinations(edges, 3):
        if len({e[1] for e in triple}) < 3 or len({e[2] for e in triple}) < 3:
            continue
        t = [a - p for _, a, p in triple]
        g = gcd(t[0] - t[1], t[0] - t[2])
        shapes[g] += 1
        for m, row in ternary.items():
            if g % m:
                continue
            q = [value // m for value in t]
            row[0] += 6
            row[1] += 2 * sum(
                (
                    3 * int((q[i] - q[j]) % 3 == 0) - 1
                    for i, j in combinations(range(3), 2)
                )
            )
            row[2] += 6 * (3 * int(sum(q) % 3 == 0) - 1)
    require(
        len(edges) == 89 and shapes[0] == 0,
        "Exact obligation: len(edges) == 89 and shapes[0] == 0",
    )

    def mu(m):
        answer = 6 * sum((n for g, n in shapes.items() if g % m == 0))
        require(
            answer == matching_modulus(bands, m),
            "literal triple/gcd count agrees with matching polynomial",
        )
        return answer

    for m, (count, pair, cubic) in ternary.items():
        require(count == mu(m), "Exact obligation: count == mu(m)")
        require(
            9 * mu(3 * m) == count + 3 * pair + cubic,
            "Exact obligation: 9 * mu(3 * m) == count + 3 * pair + cubic",
        )
    threshold = Fraction(906, 4375)
    stack = [4]
    seen = set()
    boundary = []
    while stack:
        m = stack.pop()
        if m in seen:
            continue
        seen.add(m)
        require(
            m < 2 ** (B - 1) and mu(m) > 0,
            "Exact obligation: m < 2 ** (B - 1) and mu(m) > 0",
        )
        for p in (2, 3):
            toll = max(Fraction(0), (mu(p * m) - rho[p] * mu(m)) / (B * B))
            row = {"m": m, "mu": mu(m), "p": p, "next": mu(p * m), "toll": str(toll)}
            if toll < threshold:
                stack.append(p * m)
            else:
                boundary.append(row)
    require(seen == {4, 8, 16}, "Exact obligation: seen == {4, 8, 16}")
    require(
        min(Fraction(row["toll"]) for row in boundary) == threshold,
        "Exact obligation: min((Fraction(row['toll']) for row in boundary)) == threshold",
    )
    m = 4
    path = []
    weighted = Fraction(0)
    initial_multiplier = Fraction(1)
    for p in (2, 3, 3, 2, 3, 3):
        defect = max(Fraction(0), mu(p * m) - rho[p] * mu(m))
        require(
            defect / (B * B) <= threshold,
            "Exact obligation: defect / (B * B) <= threshold",
        )
        weighted = rho[p] * weighted + defect
        initial_multiplier *= rho[p]
        path.append(
            {"m": m, "p": p, "mu": mu(m), "next": mu(p * m), "defect": str(defect)}
        )
        m *= p
    require(mu(m) == 0, "Exact obligation: mu(m) == 0")
    require(
        mu(m) <= initial_multiplier * mu(4) + weighted,
        "Exact obligation: mu(m) <= initial_multiplier * mu(4) + weighted",
    )
    while m < 2 ** (B - 1):
        weighted *= rho[2]
        initial_multiplier *= rho[2]
        m *= 2
    require(mu(m) == 0, "Exact obligation: mu(m) == 0")
    zero_count = 24 * 23 * 22
    zero_budget = Fraction(0)
    zero_multiplier = Fraction(1)
    for p in (2, 3) * 12:
        zero_budget = rho[p] * zero_budget + (1 - rho[p]) * zero_count
        zero_multiplier *= rho[p]
    require(
        zero_budget == (1 - zero_multiplier) * zero_count,
        "Exact obligation: zero_budget == (1 - zero_multiplier) * zero_count",
    )
    result = {
        "B": B,
        "labelled_pairs": len(edges),
        "unordered_matchings": sum(shapes.values()),
        "terminal_C3": 6 * shapes[0],
        "minimum_path_toll": str(threshold),
        "reachable_below_minimum": sorted(seen),
        "boundary": boundary,
        "path_at_minimum": path,
        "weighted_defect_budget": str(weighted),
        "ternary_coefficients_mu_P3_Q3": ternary,
        "zero_budget_identity_verified": True,
    }
    return result
