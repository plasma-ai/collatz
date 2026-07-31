#!/usr/bin/env python3
"""Self-contained exact census for the P-2 filing candidate.

The finite search has two parts.

1.  On the eight nondegenerate recorded spine cells and three explicitly
    *inferred* continuation cells, enumerate every odd representative in the
    minimal dyadic-deep interval

        1 <= y <= floor((D - 1) / 2^ceil(log2(ord_D(2)))).

    Membership in the diagonal subgroup <2> is decided from the supplied
    prime-power factorization: local subgroup membership plus the generalized
    CRT compatibility of local discrete logs.  The local order and the global
    order are recomputed.  Both the principal and negated cosets are checked.

2.  Independently walk the complete <2>-orbits for the two small S-unit
    counterexamples (16,17) and (29,8).

The large integer factorizations are embedded inputs.  The script checks their
products, all claimed p-1 products, all order identities, and all searched
membership conditions with exact integer arithmetic; it does not rerun a
primality prover for the embedded factors.  No floating point is used.
"""

from __future__ import annotations

import argparse
import json
import math
from collections import Counter, defaultdict
from pathlib import Path


RECORDED = "recorded"
INFERRED = "inferred-continuation"


RUNGS = [
    (5, 3, {5: 1}, RECORDED),
    (8, 5, {13: 1}, RECORDED),
    (19, 12, {23: 1, 311: 1}, RECORDED),
    (27, 17, {5: 1, 71: 1, 14303: 1}, RECORDED),
    (46, 29, {39409: 1, 44110909: 1}, RECORDED),
    (65, 41, {19: 1, 29: 1, 17021: 1, 44835377399: 1}, RECORDED),
    (84, 53, {11: 1, 467: 1, 11979433: 1, 657030219467: 1}, RECORDED),
    (
        149,
        94,
        {
            7: 3,
            30809: 1,
            1765553: 1,
            1009273943: 1,
            353617911534038093791: 1,
        },
        RECORDED,
    ),
    (
        233,
        147,
        {
            5: 1,
            73984847: 1,
            175717536307: 1,
            1541724869331146741457189065587760714621213897909: 1,
        },
        INFERRED,
    ),
    (
        317,
        200,
        {
            2593: 1,
            6791: 1,
            9400481999: 1,
            594093294959: 1,
            14077243602137953707156258394034782400207993251939495883506150537: 1,
        },
        INFERRED,
    ),
    (
        401,
        253,
        {
            53: 1,
            12182145209933: 1,
            24840804159459908896708291996598705927181998917351010223350309134812425632918684055896778188020339007421: 1,
        },
        INFERRED,
    ),
]


# Complete factorizations of p-1 for every distinct base prime above.
PM1 = {
    5: {2: 2},
    7: {2: 1, 3: 1},
    11: {2: 1, 5: 1},
    13: {2: 2, 3: 1},
    19: {2: 1, 3: 2},
    23: {2: 1, 11: 1},
    29: {2: 2, 7: 1},
    53: {2: 2, 13: 1},
    71: {2: 1, 5: 1, 7: 1},
    311: {2: 1, 5: 1, 31: 1},
    467: {2: 1, 233: 1},
    2593: {2: 5, 3: 4},
    6791: {2: 1, 5: 1, 7: 1, 97: 1},
    14303: {2: 1, 7151: 1},
    17021: {2: 2, 5: 1, 23: 1, 37: 1},
    30809: {2: 3, 3851: 1},
    39409: {2: 4, 3: 1, 821: 1},
    1765553: {2: 4, 17: 1, 6491: 1},
    9400481999: {2: 1, 73: 1, 64386863: 1},
    11979433: {2: 3, 3: 2, 379: 1, 439: 1},
    44110909: {2: 2, 3: 2, 1225303: 1},
    73984847: {2: 1, 13: 1, 2845571: 1},
    1009273943: {2: 1, 59: 1, 97: 1, 88177: 1},
    44835377399: {2: 1, 7: 3, 953: 1, 68581: 1},
    175717536307: {2: 1, 3: 1, 13: 1, 179: 1, 12585413: 1},
    594093294959: {2: 1, 199: 1, 463: 1, 3223967: 1},
    657030219467: {2: 1, 137: 1, 2397920509: 1},
    12182145209933: {2: 2, 37: 1, 263: 1, 673: 1, 465041: 1},
    353617911534038093791: {
        2: 1,
        3: 1,
        5: 1,
        883: 1,
        7621: 1,
        1751621773151: 1,
    },
    1541724869331146741457189065587760714621213897909: {
        2: 2,
        13: 1,
        61: 1,
        2708310289: 1,
        33192111851: 1,
        5406801111464230772349551: 1,
    },
    14077243602137953707156258394034782400207993251939495883506150537: {
        2: 3,
        3: 1,
        586551816755748071131510766418115933341999718830812328479422939: 1,
    },
    24840804159459908896708291996598705927181998917351010223350309134812425632918684055896778188020339007421: {
        2: 2,
        5: 1,
        17089328051: 1,
        72679288750637340365455577960215920742353823860569912069008795502150389473258652397487346321: 1,
    },
}


EXPECTED = {
    (5, 3): ([], []),
    (8, 5): ([], []),
    (19, 12): ([], []),
    (27, 17): ([], []),
    (46, 29): ([], []),
    (65, 41): ([], [65]),
    (84, 53): ([], []),
    (149, 94): ([463], []),
    (233, 147): ([4571], [1663]),
    (317, 200): ([17787], [7451]),
    (401, 253): ([], []),
}


KILLERS = [
    {
        "A": 16,
        "K": 17,
        "D": 129074627,
        "order": 609180,
        "order_factors": {2: 2, 3: 1, 5: 1, 11: 1, 13: 1, 71: 1},
        "anchor": 3,
        "anchor_witness": 322508,
        "expected_plus_roots": [35, 119],
        "expected_twin_roots": [],
    },
    {
        "A": 29,
        "K": 8,
        "D": 536864351,
        "order": 16775556,
        "order_factors": {2: 2, 3: 1, 7: 1, 19: 1, 23: 1, 457: 1},
        "anchor": 6561,
        "anchor_witness": 29,
        "expected_plus_roots": [],
        "expected_twin_roots": [19, 21],
    },
]


def product(factors: dict[int, int] | Counter[int]) -> int:
    result = 1
    for prime, exponent in factors.items():
        result *= prime**exponent
    return result


def phi_factors(factors: dict[int, int]) -> Counter[int]:
    result: Counter[int] = Counter()
    for prime, exponent in factors.items():
        assert product(PM1[prime]) == prime - 1
        result.update(PM1[prime])
        result[prime] += exponent - 1
    return result


def exact_order_from_multiple(
    base: int, modulus: int, factors: Counter[int]
) -> tuple[int, Counter[int]]:
    order = product(factors)
    assert pow(base, order, modulus) == 1
    remaining = Counter(factors)
    for prime in sorted(factors):
        while remaining[prime] and pow(base, order // prime, modulus) == 1:
            order //= prime
            remaining[prime] -= 1
    remaining += Counter()
    assert product(remaining) == order
    for prime in remaining:
        assert pow(base, order // prime, modulus) != 1
    return order, remaining


def components(factors: dict[int, int]) -> list[dict[str, int]]:
    answer = []
    for prime, exponent in factors.items():
        modulus = prime**exponent
        ff = Counter(PM1[prime])
        ff[prime] += exponent - 1
        order, _ = exact_order_from_multiple(2, modulus, ff)
        answer.append({"modulus": modulus, "order": order})
    return answer


def tiny_log(base: int, target: int, order: int, modulus: int) -> int | None:
    value = 1
    for exponent in range(order):
        if value == target:
            return exponent
        value = value * base % modulus
    return None


def local_member(value: int, parts: list[dict[str, int]]) -> bool:
    return all(
        math.gcd(value, part["modulus"]) == 1
        and pow(value, part["order"], part["modulus"]) == 1
        for part in parts
    )


def diagonal_member(value: int, parts: list[dict[str, int]]) -> bool:
    """Membership in the diagonal cyclic subgroup, via generalized CRT."""
    if not local_member(value, parts):
        return False
    reduced_logs: dict[tuple[int, int], int | None] = {}
    for left_index, left in enumerate(parts):
        for right_index in range(left_index + 1, len(parts)):
            right = parts[right_index]
            common = math.gcd(left["order"], right["order"])
            if common == 1:
                continue
            logs = []
            for index, part in ((left_index, left), (right_index, right)):
                key = (index, common)
                if key not in reduced_logs:
                    quotient = part["order"] // common
                    reduced_logs[key] = tiny_log(
                        pow(2, quotient, part["modulus"]),
                        pow(value, quotient, part["modulus"]),
                        common,
                        part["modulus"],
                    )
                logs.append(reduced_logs[key])
            if logs[0] is None or logs[0] != logs[1]:
                return False
    return True


def chains(values: list[int], anchor: int) -> list[dict[str, object]]:
    value_set = set(values)
    grouped: defaultdict[int, list[int]] = defaultdict(list)
    for value in values:
        root = value
        while root % anchor == 0 and root // anchor in value_set:
            root //= anchor
        grouped[root].append(value)
    return [
        {"root": root, "members": sorted(members)}
        for root, members in sorted(grouped.items())
    ]


def nonanchor_roots(chain_rows: list[dict[str, object]]) -> list[int]:
    return [int(row["root"]) for row in chain_rows if row["root"] != 1]


def census_rung(
    A: int, K: int, factors: dict[int, int], standing: str
) -> dict[str, object]:
    D = abs(2**A - 3**K)
    assert product(factors) == D
    assert all(math.gcd(x, y) == 1 for i, x in enumerate(factors) for y in list(factors)[i + 1 :])
    parts = components(factors)
    order = math.lcm(*(part["order"] for part in parts))
    assert pow(2, order, D) == 1
    phi = product(phi_factors(factors))
    local_product = math.prod(part["order"] for part in parts)
    v = (order - 1).bit_length()
    H = (D - 1) // 2**v
    anchor_exponent = next(
        s for s in range(1, K + 1) if diagonal_member(pow(3, s, D), parts)
    )
    anchor = 3**anchor_exponent

    plus = [
        y for y in range(1, H + 1, 2) if diagonal_member(y, parts)
    ]
    twin = [
        y for y in range(1, H + 1, 2) if diagonal_member((-y) % D, parts)
    ]
    plus_chains = chains(plus, anchor)
    twin_chains = chains(twin, anchor)
    plus_roots = nonanchor_roots(plus_chains)
    twin_roots = nonanchor_roots(twin_chains)
    assert (plus_roots, twin_roots) == EXPECTED[(A, K)]
    assert len(plus_roots) <= 1 and len(twin_roots) <= 1

    row: dict[str, object] = {
        "A": A,
        "K": K,
        "standing": standing,
        "D": D,
        "order": order,
        "index": phi // order,
        "v": v,
        "H": H,
        "anchor_exponent": anchor_exponent,
        "anchor": anchor,
        "plus": plus,
        "plus_chains": plus_chains,
        "plus_nonanchor_roots": plus_roots,
        "twin": twin,
        "twin_chains": twin_chains,
        "twin_nonanchor_roots": twin_roots,
        "compatibility_factor": local_product // order,
    }

    if (A, K) == (149, 94):
        envelope = (D - 1) // order
        local = [
            y for y in range(1, envelope + 1, 2) if local_member(y, parts)
        ]
        diagonal = [y for y in local if diagonal_member(y, parts)]
        assert len(local) == 13 and len(diagonal) == 5
        row["D_over_order_envelope"] = envelope
        row["CRT_local_to_diagonal"] = [13, 5]
        row["CRT_diagonal_values"] = diagonal
    if (A, K) == (233, 147):
        assert local_product // order == 1352
    return row


def verify_order(order: int, factors: dict[int, int], modulus: int) -> None:
    assert product(factors) == order
    assert pow(2, order, modulus) == 1
    for prime in factors:
        assert pow(2, order // prime, modulus) != 1


def orbit_killer(spec: dict[str, object]) -> dict[str, object]:
    A, K = int(spec["A"]), int(spec["K"])
    D, order = int(spec["D"]), int(spec["order"])
    assert D == abs(2**A - 3**K)
    verify_order(order, spec["order_factors"], D)  # type: ignore[arg-type]
    v = (order - 1).bit_length()
    H = (D - 1) // 2**v
    plus: set[int] = set()
    twin: set[int] = set()
    residue = 1
    for _ in range(order):
        if residue <= H and residue & 1:
            plus.add(residue)
        negative = D - residue
        if negative <= H and negative & 1:
            twin.add(negative)
        residue = residue * 2 % D
    assert residue == 1
    anchor = int(spec["anchor"])
    assert pow(2, int(spec["anchor_witness"]), D) == anchor % D
    plus_chains = chains(sorted(plus), anchor)
    twin_chains = chains(sorted(twin), anchor)
    plus_roots = nonanchor_roots(plus_chains)
    twin_roots = nonanchor_roots(twin_chains)
    assert plus_roots == spec["expected_plus_roots"]
    assert twin_roots == spec["expected_twin_roots"]
    return {
        "A": A,
        "K": K,
        "D": D,
        "order": order,
        "v": v,
        "H": H,
        "plus": sorted(plus),
        "plus_nonanchor_roots": plus_roots,
        "twin": sorted(twin),
        "twin_nonanchor_roots": twin_roots,
        "method": "complete global orbit walk",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = [census_rung(*rung) for rung in RUNGS]
    killers = [orbit_killer(spec) for spec in KILLERS]

    assert next(row for row in rows if (row["A"], row["K"]) == (149, 94))[
        "plus_nonanchor_roots"
    ] == [463]
    assert 4571 == 7 * 653
    assert 17787 == 3 * 7**2 * 11**2

    result = {
        "status": "PASS",
        "arithmetic": "exact Python integers; embedded factorization inputs",
        "scope": {
            "recorded_spine_cells": 8,
            "inferred_continuation_cells": 3,
            "maximum_scanned_head_bound": max(int(row["H"]) for row in rows),
            "complete_orbit_walk_lengths": [
                int(row["order"]) for row in killers
            ],
        },
        "rows": rows,
        "counterexamples_to_generic_S_unit_extrapolation": killers,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print("P-2 SELF-CONTAINED CENSUS PASS")
    for row in rows:
        print(
            f"({row['A']},{row['K']}) [{row['standing']}] "
            f"H={row['H']} plus_roots={row['plus_nonanchor_roots']} "
            f"twin_roots={row['twin_nonanchor_roots']} "
            f"compatibility_factor={row['compatibility_factor']}"
        )
    print("(149,94) CRT envelope local->diagonal = 13->5")
    print("(233,147) local-position compatibility factor = 1352")
    for row in killers:
        print(
            f"killer ({row['A']},{row['K']}) H={row['H']} "
            f"plus_roots={row['plus_nonanchor_roots']} "
            f"twin_roots={row['twin_nonanchor_roots']}"
        )
    print(f"WROTE {args.output}")


if __name__ == "__main__":
    main()
