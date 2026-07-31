#!/usr/bin/env python3
"""Independent Probe-A verifier using subgroup membership, not quotient labels.

The primary probe diagonalizes the local-dlog relation lattice and performs
coordinate BFS.  This verifier instead represents a coset by an arbitrary
unit residue and tests equality of two representatives with the generalized
CRT `diagonal_member` predicate from the finite-alphabet evidence.  Thus its
class deduplication and BFS do not use the primary probe's quotient labels,
transform matrix, or distance computation.
"""

from __future__ import annotations

import json
import math
from collections import Counter, deque
from pathlib import Path

import membership_engine as me
import probe


def unique_classes(values: list[int], d: int, parts) -> list[int]:
    representatives: list[int] = []
    for value in values:
        value %= d
        if math.gcd(value, d) != 1:
            continue
        if not any(
            me.diagonal_member(value * pow(old, -1, d) % d, parts)
            for old in representatives
        ):
            representatives.append(value)
    return representatives


def verify_rung(primary: dict) -> dict:
    a, kappa = primary["rung"]
    k = probe.SPINE.index((a, kappa))
    fac = {int(p): int(e) for p, e in primary["factorization"].items()}
    d = abs(2**a - 3**kappa)
    assert me.product(fac) == d
    parts = me.components(fac)
    order = math.lcm(*(part["order"] for part in parts))
    phi = me.product(me.phi_factors(fac))
    assert order == primary["order_D_2"]
    assert phi // order == primary["index"]

    qs = probe.q_inventory(k)
    ds = probe.earlier_conductors(k)
    units_q = [q for q in qs if math.gcd(q, d) == 1]
    units_d = [q for q in ds if math.gcd(q, d) == 1]

    # Raw multiplicative representatives for the exact same symmetric E-9
    # generating set as the primary probe.
    raw_generators = [-1, 3] + units_q
    base = unique_classes(raw_generators, d, parts)
    base = [g for g in base if not me.diagonal_member(g, parts)]
    symmetric = unique_classes(
        base + [pow(g, -1, d) for g in base], d, parts
    )

    reps = [1]
    distances = [0]
    queue = deque([0])
    while queue:
        i = queue.popleft()
        for g in symmetric:
            value = reps[i] * g % d
            found = None
            for j, old in enumerate(reps):
                if me.diagonal_member(value * pow(old, -1, d) % d, parts):
                    found = j
                    break
            if found is None:
                reps.append(value)
                distances.append(distances[i] + 1)
                queue.append(len(reps) - 1)

    hist = dict(sorted(Counter(distances).items()))
    diameter = max(distances)
    assert len(reps) == primary["index"]
    assert diameter == primary["E9_exact_Cayley_diameter"]
    assert {str(x): n for x, n in hist.items()} == primary["E9_distance_histogram"]
    assert sum(n for x, n in hist.items() if x <= 2) == primary[
        "E9_ball_length_le_2_cosets"
    ]

    forward_values = [
        eta * q * pow(3, gamma, d)
        for eta in (1, -1)
        for q in units_q
        for gamma in range(kappa)
    ]
    inverse_d_values = [
        eta * pow(q, -1, d) * pow(3, gamma, d)
        for eta in (1, -1)
        for q in units_d
        for gamma in range(kappa)
    ]
    forward_count = len(unique_classes(forward_values, d, parts))
    inverse_d_count = len(unique_classes(inverse_d_values, d, parts))
    assert forward_count == primary["forward_anchor_cosets"]
    assert inverse_d_count == primary["inverse_D_anchor_cosets"]

    return {
        "rung": [a, kappa],
        "method": "raw residues + generalized-CRT diagonal membership",
        "index": len(reps),
        "forward_anchor_cosets": forward_count,
        "inverse_D_anchor_cosets": inverse_d_count,
        "E9_exact_Cayley_diameter": diameter,
        "E9_distance_histogram": {str(x): n for x, n in hist.items()},
        "matches_primary": True,
    }


def main() -> None:
    primary = json.loads(Path("result.json").read_text())
    rows = [verify_rung(row) for row in primary["rungs"]]
    result = {"status": "PASS", "rows": rows}
    Path("verification.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n"
    )
    print("INDEPENDENT MEMBERSHIP VERIFICATION PASS")
    for row in rows:
        print(
            f"{tuple(row['rung'])}: I={row['index']} "
            f"forward={row['forward_anchor_cosets']} "
            f"inverse-D={row['inverse_D_anchor_cosets']} "
            f"diam={row['E9_exact_Cayley_diameter']} "
            f"hist={row['E9_distance_histogram']}"
        )


if __name__ == "__main__":
    main()
