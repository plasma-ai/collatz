#!/usr/bin/env python3
"""Definition-first exact classification of the j=8 signed three-seam branch.

This program does not use the D1 collapse.  It starts from the literal
Bohm--Sontacchi numerator

    rho(e) = sum_{m<q} 3^(q-1-m) 2^E_m

and derives its changes under cyclic seam moves.  Non-wrap moves change one
prefix height.  A wrap move rescales every noninitial summand; the remaining
two non-wrap changes are rescaled by the same factor.  The interior branch is
exhausted by an exact 2+1 lookup and the much smaller wrap branch directly.
"""

from __future__ import annotations

import argparse
import json
import math
import platform
import random
from pathlib import Path


PQS = [
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (65, 41),
    (84, 53),
    (485, 306),
    (1054, 665),
]
CF = [1, 1, 1, 2, 2, 3, 1, 5, 2]


def standard_word(j: int) -> tuple[int, ...]:
    words = {0: (1,), 1: (2,)}
    for k in range(2, j + 1):
        words[k] = words[k - 1] * CF[k] + words[k - 2]
    return words[j]


def prefix_heights(word: tuple[int, ...] | list[int]) -> list[int]:
    heights = [0]
    for letter in word:
        heights.append(heights[-1] + letter)
    return heights


def rho_mod(word: tuple[int, ...] | list[int], modulus: int) -> int:
    """Literal rho, evaluated by Horner reassociation modulo ``modulus``."""
    height = 0
    value = 0
    for letter in word:
        if height < 0:
            raise AssertionError("negative prefix height")
        value = (3 * value + pow(2, height, modulus)) % modulus
        height += letter
    return value


def apply_moves(
    word: tuple[int, ...],
    seams: tuple[int, int, int],
    signs: tuple[int, int, int],
) -> list[int]:
    moved = list(word)
    q = len(word)
    for seam, direction in zip(seams, signs):
        moved[(seam - 1) % q] += direction
        moved[seam % q] -= direction
    return moved


def compute(mutation: str, audit_samples: int) -> dict:
    j = 8
    p, q = PQS[j]
    word = standard_word(j)
    heights = prefix_heights(word)
    signed_D = (1 << p) - 3**q
    modulus = abs(signed_D)
    inverse_two = pow(2, -1, modulus)
    failures: list[str] = []

    if len(word) != q or sum(word) != p:
        failures.append("standard-word anchor failed")
    if modulus % 2 == 0 or modulus % 3 == 0:
        failures.append("2 or 3 is not a unit modulo D")

    base_rho = rho_mod(word, modulus)
    initial = pow(3, q - 1, modulus)
    rest = (base_rho - initial) % modulus

    # A non-wrap move (s,d) changes only E_s.  The d=-1 change is
    # -3^(q-1-s)2^(E_s-1).
    increments: dict[tuple[int, int], int] = {}
    residue_table: dict[int, list[tuple[int, int]]] = {}
    for seam in range(1, q):
        positive = (
            pow(3, q - 1 - seam, modulus)
            * pow(2, heights[seam], modulus)
        ) % modulus
        for direction, residue in (
            (1, positive),
            (-1, (-positive * inverse_two) % modulus),
        ):
            increments[(seam, direction)] = residue
            residue_table.setdefault(residue, []).append((seam, direction))

    # Exhaust every triple avoiding the wrap seam by a 2+1 lookup.
    scan_base = base_rho
    if mutation == "planted_hit":
        scan_base = -sum(increments[(s, 1)] for s in (1, 2, 3)) % modulus

    interior_hits: list[tuple[int, int, int, int, int, int]] = []
    interior_queries = 0
    interior_represented = 0
    for seam1 in range(1, q - 2):
        for seam2 in range(seam1 + 1, q - 1):
            interior_represented += 8 * (q - 1 - seam2)
            for direction1 in (-1, 1):
                for direction2 in (-1, 1):
                    interior_queries += 1
                    target = (
                        -scan_base
                        - increments[(seam1, direction1)]
                        - increments[(seam2, direction2)]
                    ) % modulus
                    for seam3, direction3 in residue_table.get(target, ()):
                        if seam3 > seam2:
                            interior_hits.append(
                                (
                                    seam1,
                                    seam2,
                                    seam3,
                                    direction1,
                                    direction2,
                                    direction3,
                                )
                            )

    expected_interior = 8 * math.comb(q - 1, 3)
    if interior_represented != expected_interior:
        failures.append("interior meet-in-the-middle coverage failed")

    # If the wrap move has sign d, then E_m -> E_m-d for all 1<=m<q.
    # Thus the noninitial tail and both other seam increments are multiplied
    # by 2^(-d).  This branch has only 8*C(q-1,2) configurations.
    wrap_hits: list[tuple[int, int, int, int, int, int]] = []
    wrap_represented = 0
    if mutation != "drop_wrap":
        for wrap_direction in (-1, 1):
            scale = 2 if wrap_direction == -1 else inverse_two
            if mutation == "bad_wrap_scale" and wrap_direction == 1:
                scale = 2
            wrapped_base = (initial + scale * rest) % modulus
            for seam1 in range(1, q - 1):
                for seam2 in range(seam1 + 1, q):
                    for direction1 in (-1, 1):
                        for direction2 in (-1, 1):
                            wrap_represented += 1
                            value = (
                                wrapped_base
                                + scale
                                * (
                                    increments[(seam1, direction1)]
                                    + increments[(seam2, direction2)]
                                )
                            ) % modulus
                            if value == 0:
                                wrap_hits.append(
                                    (
                                        seam1,
                                        seam2,
                                        q,
                                        direction1,
                                        direction2,
                                        wrap_direction,
                                    )
                                )

    expected_wrap = 8 * math.comb(q - 1, 2)
    expected_all = 8 * math.comb(q, 3)
    if wrap_represented != expected_wrap:
        failures.append("wrap census is incomplete")
    if interior_represented + wrap_represented != expected_all:
        failures.append("all-cyclic census is incomplete")

    # Definition-first semantic audit.  Required examples force both wrap
    # signs; the seeded samples then exercise adjacent and nonadjacent seams.
    rng = random.Random(0xD18EC7)
    audit_cases: list[
        tuple[tuple[int, int, int], tuple[int, int, int]]
    ] = [
        ((1, 2, q), (1, 1, -1)),
        ((1, q - 1, q), (-1, 1, 1)),
        ((2, 3, 4), (1, -1, 1)),
    ]
    for _ in range(audit_samples):
        audit_cases.append(
            (
                tuple(sorted(rng.sample(range(1, q + 1), 3))),
                tuple(rng.choice((-1, 1)) for _ in range(3)),
            )
        )

    audit_mismatches = []
    for seams, signs in audit_cases:
        if q not in seams:
            formula = (
                base_rho
                + sum(increments[(s, d)] for s, d in zip(seams, signs))
            ) % modulus
        else:
            wrap_index = seams.index(q)
            wrap_direction = signs[wrap_index]
            scale = 2 if wrap_direction == -1 else inverse_two
            if mutation == "bad_wrap_scale" and wrap_direction == 1:
                scale = 2
            formula = (
                initial
                + scale * rest
                + scale
                * sum(
                    increments[(s, d)]
                    for s, d in zip(seams, signs)
                    if s != q
                )
            ) % modulus
        literal = rho_mod(apply_moves(word, seams, signs), modulus)
        if formula != literal:
            audit_mismatches.append(
                {
                    "seams": list(seams),
                    "signs": list(signs),
                    "formula_mod": formula,
                    "literal_mod": literal,
                }
            )
            if len(audit_mismatches) >= 5:
                break
    if audit_mismatches:
        failures.append(
            f"direct-rho update mismatches: {len(audit_mismatches)}"
        )

    all_hits = interior_hits + wrap_hits
    if all_hits:
        failures.append(f"divisibility survivors found: {len(all_hits)}")

    collision_groups = [
        rows for rows in residue_table.values() if len(rows) > 1
    ]
    return {
        "status": "pass" if not failures else "fail",
        "mutation": mutation,
        "python": platform.python_version(),
        "arithmetic_model": "Python unbounded integers; exact modular arithmetic",
        "level": j,
        "p": p,
        "q": q,
        "D_sign": 1 if signed_D > 0 else -1,
        "D_abs_bits": modulus.bit_length(),
        "standard_word_length": len(word),
        "standard_word_height": sum(word),
        "census_convention": "all-cyclic absolute seams 1..q",
        "literal_definition": (
            "rho=sum_{m<q} 3^(q-1-m) 2^E_m; "
            "non-wrap one-prefix update; wrap tail rescaling"
        ),
        "signed_nonwrap_increment_rows": 2 * (q - 1),
        "distinct_nonwrap_increment_residues": len(residue_table),
        "single_increment_collision_groups": len(collision_groups),
        "max_single_increment_multiplicity": max(
            len(rows) for rows in residue_table.values()
        ),
        "interior_pair_queries": interior_queries,
        "interior_represented_configurations": interior_represented,
        "wrap_direct_queries": wrap_represented,
        "wrap_represented_configurations": wrap_represented,
        "represented_configurations": interior_represented + wrap_represented,
        "expected_all_cyclic_configurations": expected_all,
        "semantic_audit_seed": "0xD18EC7",
        "semantic_audit_requested_random_samples": audit_samples,
        "semantic_audit_cases_checked": len(audit_cases),
        "semantic_audit_mismatch_count": len(audit_mismatches),
        "semantic_audit_mismatches": audit_mismatches,
        "interior_survivor_count": len(interior_hits),
        "wrap_survivor_count": len(wrap_hits),
        "survivor_count": len(all_hits),
        "survivors": [list(hit) for hit in all_hits[:100]],
        "classification": (
            "literal-rho exact residue; every interior triple tested by "
            "2+1 lookup and every wrap triple tested directly"
        ),
        "failures": failures,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("output") / "j8_direct_rho_output.json",
    )
    parser.add_argument(
        "--mutation",
        choices=("none", "planted_hit", "drop_wrap", "bad_wrap_scale"),
        default="none",
    )
    parser.add_argument("--audit-samples", type=int, default=2000)
    args = parser.parse_args()
    result = compute(args.mutation, args.audit_samples)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
