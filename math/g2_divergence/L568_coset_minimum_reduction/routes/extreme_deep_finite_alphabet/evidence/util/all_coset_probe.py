#!/usr/bin/env python3
"""Exact adversarial probe of the naive arbitrary-coset extension of P-2.

The P-2 filing candidate only claims a finite root census in the principal
and negated principal cosets.  A tempting bridge to L568's transported
``b``-cosets would strengthen that observation as follows:

    At each recorded rung, every coset of <2> among the odd units in the
    minimal-deep interval has at most two roots after division by the least
    positive power 3^s belonging to <2>.  Equivalently, even after allowing
    one root to be designated as that transported coset's anchor chain, there
    is at most one further ("nonanchor") root.

This is the most generous direct transport of the observed principal/twin
"at most one nonanchor root" law that does not assume a particular anchor
choice.  This script exhausts it on the eight recorded rungs.
It imports only the exact arithmetic and embedded factorization data from the
adjacent self-contained ``main.py`` certificate.  Finding one coset with two
roots falsifies the extension, not the narrower principal/twin census.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

from deep_census import RECORDED, RUNGS, chains, components, diagonal_member, product


def coset_partition(
    values: list[int], modulus: int, parts: list[dict[str, int]]
) -> list[list[int]]:
    """Partition ``values`` by equality modulo the diagonal subgroup <2>."""
    remaining = set(values)
    groups: list[list[int]] = []
    while remaining:
        seed = min(remaining)
        inverse = pow(seed, -1, modulus)
        group = sorted(
            value
            for value in remaining
            if diagonal_member(value * inverse % modulus, parts)
        )
        assert seed in group
        groups.append(group)
        remaining.difference_update(group)
    assert sorted(value for group in groups for value in group) == values
    return groups


def recorded_rung_probe(
    A: int, K: int, factors: dict[int, int], standing: str
) -> dict[str, Any]:
    assert standing == RECORDED
    D = abs(2**A - 3**K)
    assert product(factors) == D
    parts = components(factors)
    order = math.lcm(*(part["order"] for part in parts))
    v = (order - 1).bit_length()
    H = (D - 1) // 2**v
    anchor_exponent = next(
        s for s in range(1, K + 1) if diagonal_member(pow(3, s, D), parts)
    )
    anchor = 3**anchor_exponent
    odd_units = [y for y in range(1, H + 1, 2) if math.gcd(y, D) == 1]
    groups = coset_partition(odd_units, D, parts)

    rows: list[dict[str, Any]] = []
    for group in groups:
        chain_rows = chains(group, anchor)
        roots = [int(row["root"]) for row in chain_rows]
        rows.append({"members": group, "roots": roots})

    return {
        "A": A,
        "K": K,
        "D": D,
        "order": order,
        "v": v,
        "H": H,
        "anchor_exponent": anchor_exponent,
        "anchor": anchor,
        "odd_unit_count": len(odd_units),
        "nonempty_coset_count": len(groups),
        "maximum_root_count": max((len(row["roots"]) for row in rows), default=0),
        "cosets": rows,
        "multi_root_cosets": [row for row in rows if len(row["roots"]) > 1],
        "violating_two_root_cap_cosets": [
            row for row in rows if len(row["roots"]) > 2
        ],
    }


def find_coset(row: dict[str, Any], members: list[int]) -> dict[str, Any]:
    return next(item for item in row["cosets"] if item["members"] == members)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = [
        recorded_rung_probe(*rung)
        for rung in RUNGS
        if rung[3] == RECORDED
    ]
    indexed = {(row["A"], row["K"]): row for row in rows}

    # Two-root examples occur earlier, but the exact killing witnesses have
    # three roots: no choice of one distinguished anchor can leave <=1 other.
    assert find_coset(indexed[(46, 29)], [11, 19])["roots"] == [11, 19]
    assert find_coset(indexed[(46, 29)], [13, 23])["roots"] == [13, 23]
    assert indexed[(65, 41)]["maximum_root_count"] == 3
    assert find_coset(indexed[(65, 41)], [11, 33, 47, 71])["roots"] == [
        11,
        47,
        71,
    ]
    assert find_coset(indexed[(84, 53)], [7, 21, 31])["roots"] == [7, 31]
    assert indexed[(149, 94)]["maximum_root_count"] == 3
    assert find_coset(indexed[(149, 94)], [29, 239, 261, 1103])["roots"] == [
        29,
        239,
        1103,
    ]

    result = {
        "status": "FALSIFIED_AS_PROBED",
        "formulation": (
            "On each recorded rung, every <2>-coset among odd units in the "
            "minimal-deep interval has at most two roots after division by "
            "the least 3^s in <2>; thus designating any one root as an "
            "anchor leaves at most one nonanchor root."
        ),
        "scope": "all odd units in the minimal-deep interval on 8 recorded rungs",
        "arithmetic": "exact Python integers; factor data imported from adjacent main.py",
        "rows": rows,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")

    print("P-2 ARBITRARY-COSET TWO-ROOT CAP FALSIFIED AS PROBED")
    for row in rows:
        print(
            f"({row['A']},{row['K']}) H={row['H']} "
            f"odd_units={row['odd_unit_count']} "
            f"cosets={row['nonempty_coset_count']} "
            f"max_roots={row['maximum_root_count']}"
        )
        for item in row["multi_root_cosets"]:
            print(f"  members={item['members']} roots={item['roots']}")
    print(f"WROTE {args.output}")


if __name__ == "__main__":
    main()
