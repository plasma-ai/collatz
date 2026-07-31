#!/usr/bin/env python3
"""Exact witnesses against the width-independent H-bound derivation."""

from __future__ import annotations

import argparse
import sys

from cluster_exact import (
    LEVELS,
    apply_seams,
    heights,
    rho_modulus,
    standard_word,
    strip_2_3,
)


def cond_plus(j: int) -> bool:
    level = LEVELS[j]
    previous = LEVELS[j - 1]
    q_next = LEVELS[j + 1].q
    gap = level.q - previous.q
    return gap >= 12 and 3 ** (5 * (gap - 12)) >= q_next ** 16


def witness(
    j: int, r: int, signs: tuple[int, ...]
) -> dict[str, int | bool | tuple[int, ...] | list[int]]:
    level = LEVELS[j]
    previous = LEVELS[j - 1]
    word = standard_word(j)
    changed = apply_seams(word, r, signs)
    path = heights(word)
    n = len(signs)
    direct_delta = 0
    for i, sign in enumerate(signs):
        exponent = path[r + i]
        power_change = (
            2 ** exponent if sign == 1 else -(2 ** (exponent - 1))
        )
        direct_delta += (
            power_change * 3 ** (level.q - 1 - r - i)
        )
    common = 2 ** (path[r] - 1) * 3 ** (level.q - r - n)
    if direct_delta % common:
        raise AssertionError("cluster did not factor")
    coefficient = direct_delta // common
    stripped, v2, v3 = strip_2_3(coefficient)
    V = path[r] - 1 + v2
    B = level.q - r - n + v3
    A = level.p + previous.p - 2
    U = 2 ** previous.p - 3 ** previous.q
    modulus = abs(2 ** level.p - 3 ** level.q)
    base_mod = rho_modulus(word, modulus)
    hit = (
        base_mod
        + stripped * pow(2, V, modulus) * pow(3, B, modulus)
    ) % modulus == 0
    return {
        "j": j,
        "r": r,
        "n": n,
        "signs": signs,
        "base_local": word[r - 1 : r + n],
        "changed_local": changed[r - 1 : r + n],
        "letter_valid": min(changed) >= 1,
        "coefficient": coefficient,
        "stripped": stripped,
        "v2": v2,
        "V": V,
        "B": B,
        "q_minus_B": level.q - B,
        "A_minus_V": A - V,
        "budget": abs(stripped) * abs(U) < 3 ** previous.q,
        "coefficient_test": 4 * abs(stripped) < 5 * level.q,
        "cond_plus": cond_plus(j),
        "case_10": V >= previous.p - 2,
        "hit": hit,
        "modulus": modulus,
        "U": U,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control", choices=("restrict_to_three_moves",), default=None
    )
    args = parser.parse_args()
    allowed_moves = 3 if args.control == "restrict_to_three_moves" else None

    four = witness(7, 52, (1, 1, 1, 1))
    nine = witness(8, 317, (-1, -1, -1, -1, -1, -1, 1, 1, 1))
    for row in (four, nine):
        print(row)

    common_requirements = all(
        bool(row[key])
        for row in (four, nine)
        for key in (
            "letter_valid",
            "budget",
            "coefficient_test",
            "cond_plus",
        )
    ) and all(int(row["A_minus_V"]) >= 1 for row in (four, nine))

    four_break = (
        int(four["q_minus_B"]) == int(four["r"]) + 4
        and bool(four["case_10"])
        and 3 ** int(four["q_minus_B"]) > 3 ** (int(four["r"]) + 3)
    )

    level_8 = LEVELS[8]
    previous_8 = LEVELS[7]
    broad_h_bound = 3 ** (previous_8.q + 10) * LEVELS[9].q
    nine_break = (
        int(nine["q_minus_B"]) == 326
        and bool(nine["case_10"])
        and 3 ** int(nine["q_minus_B"]) > broad_h_bound
    )

    within_scope = allowed_moves is None or (
        int(four["n"]) <= allowed_moves and int(nine["n"]) <= allowed_moves
    )
    finding = common_requirements and four_break and nine_break and within_scope
    if finding:
        print(
            "GENERALIZATION FINDING CONFIRMED: delta<=3 and the "
            "width-independent H envelope both fail under the candidate's "
            "stated hypotheses."
        )
        print(
            "Both witnesses are non-hits; the exhibited defect is the "
            "load-bearing derivation, not a counterexample to its conclusion."
        )
        return 0
    print(
        "GENERALIZATION FINDING ABSENT: the planted three-move scope repair "
        "excludes both wider witnesses."
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
