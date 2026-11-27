"""Exact shifted joint-cylinder queries, with both real intervals and carries.

This is the proposed carry-transfer first test, not a larger orbit census.
The query is r_b(t); in particular, the translation is never averaged away.
"""

from collections import Counter

from .cylinders import (
    direct_future,
    direct_past,
    future_set,
    past_set,
    require,
    targets,
    valuation,
)


def shifted_crt(b, translation, limit=2000000):
    X = 2**b
    lower, upper = (max(X, X + translation), min(2 * X, 2 * X + translation))
    if lower >= upper:
        return {
            "b": b,
            "translation": translation,
            "pairs": [],
            "nodes": 0,
            "singletons": 0,
            "unique_singletons": 0,
            "cuts": [],
        }
    L_target, K_target = targets(b)
    stack = [(0, 0, 0, 0, 0, 0)]
    found = set()
    candidates = set()
    nodes = singles = 0
    cuts = Counter()
    while stack:
        L, O, E, J, K, C = stack.pop()
        nodes += 1
        require(nodes <= limit, "nodes <= limit")
        A, Q = (2**L, 3**K)
        r2 = -E * pow(3**O, -1, A) % A
        r3 = (translation + C * pow(2**J, -1, Q)) % Q
        residue = r2 + A * ((r3 - r2) * pow(A, -1, Q) % Q)
        modulus = A * Q
        require(
            residue % A == r2 and residue % Q == r3,
            "residue % A == r2 and residue % Q == r3",
        )
        past_floor = (C + 4 * Q + 2**J - 1) // 2**J
        lo = max(lower, translation + past_floor)
        a = residue + (lo - residue + modulus - 1) // modulus * modulus
        if a >= upper:
            continue
        if modulus >= upper - lower:
            require(a + modulus >= upper, "a + modulus >= upper")
            p = a - translation
            singles += 1
            candidates.add(a)
            cuts[L, K] += 1
            if (
                valuation(p) in (2, 3)
                and direct_future(a, L_target)
                and direct_past(p, K_target)
            ):
                found.add((a, p))
            continue
        require(L < L_target and K < K_target, "L < L_target and K < K_target")
        if A <= Q:
            for d in (2, 3):
                stack.append((L + d + 1, O + d, 3**d * E + 2 ** (L + d), J, K, C))
        else:
            for d in (2, 3):
                stack.append(
                    (L, O, E, J + d + 1, K + d, 2 ** (d + 1) * C + 2**d * 3**K)
                )
    return {
        "b": b,
        "translation": translation,
        "pairs": sorted(found),
        "nodes": nodes,
        "singletons": singles,
        "unique_singletons": len(candidates),
        "cuts": [[L, K, count] for (L, K), count in sorted(cuts.items())],
    }


def run():
    collision_t = 1740118957192
    queries = [
        (18, 42000),
        (36, 42000),
        (46, collision_t),
        (60, 42000),
        (60, 0),
        (60, collision_t),
    ]
    results = []
    set_cache = {}
    for b, t in queries:
        result = shifted_crt(b, t)
        if b not in set_cache:
            F, _ = future_set(b)
            P, _, _ = past_set(b)
            set_cache[b] = (F, P)
        F, P = set_cache[b]
        expected = sorted(((a, a - t) for a in F if a - t in P))
        require(result["pairs"] == expected, "result['pairs'] == expected")
        results.append(result)
    require(
        results[0]["pairs"] == [(393212, 351212)],
        "results[0]['pairs'] == [(393212, 351212)]",
    )
    require(len(results[2]["pairs"]) == 2, "len(results[2]['pairs']) == 2")
    return results
