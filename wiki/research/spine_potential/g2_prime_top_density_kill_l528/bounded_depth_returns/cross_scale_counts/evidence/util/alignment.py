"""Locate exactly where aligned energy needs joint binary/ternary survival."""

from collections import Counter

from .cylinders import future_set, past_set, require


def prefix_ok(z, length):
    x = z - 1
    run = 0
    for _ in range(length):
        if x % 2:
            run += 1
            if run > 3:
                return False
            x = (3 * x + 1) // 2
        else:
            if run not in (2, 3):
                return False
            run = 0
            x //= 2
    return True


def run():
    rows = []
    for b in (18, 22, 40, 46, 54, 60):
        F, _ = future_set(b)
        P, _, _ = past_set(b)
        j = (b + 4) // 5
        q = 2**j
        counts = Counter((a % q for a in F))
        allowed = {p for p in P if prefix_ok(p, j)}
        matched = {p for p in P if counts[p % q]}
        require(matched <= allowed, "matched <= allowed")
        pairs = sum((counts[p % q] for p in P))
        require(
            pairs == sum((counts[p % q] for p in allowed)),
            "pairs == sum((counts[p % q] for p in allowed))",
        )
        require(all((prefix_ok(a, j) for a in F)), "all((prefix_ok(a, j) for a in F))")
        row = {
            "b": b,
            "j": j,
            "future_size": len(F),
            "past_size": len(P),
            "past_partial_future": len(allowed),
            "past_matched": len(matched),
            "future_prefix_residues": len(counts),
            "maximum_future_multiplicity": max(counts.values(), default=0),
            "aligned_pairs": pairs,
            "aligned_past_witnesses": sorted(matched),
        }
        rows.append(row)
    return rows
