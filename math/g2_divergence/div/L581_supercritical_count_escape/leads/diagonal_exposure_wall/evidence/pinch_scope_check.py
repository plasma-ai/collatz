# 4.8
"""Exact counterexamples to the unqualified positivity sentence in PINCH C.

The adopted draft proves a floor for Z^+[a,a+d_a) only when d_a >= 3, but
Statement C then says that Z^+ >= 1 at every a >= bitlength(n).  This driver
checks two shallow late cells with Z^+ = 0 and one deep late control with
Z^+ = 1.  It also computes the diagonal cost independently.

This is a finite refutation of the universal sentence as written, not a
refutation of the corrected d_a >= 3 statement.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def v2(x: int) -> int:
    if x <= 0:
        raise ValueError
    return (x & -x).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_word(seed: int, steps: int) -> tuple[list[int], list[int]]:
    word: list[int] = []
    values = [seed]
    for _ in range(steps):
        word.append(values[-1] & 1)
        values.append(T(values[-1]))
    return word, values


def compose(word: list[int]) -> tuple[int, int]:
    odd = 0
    carry = 0
    for j, bit in enumerate(word):
        if bit:
            carry = 3 * carry + (1 << j)
            odd += 1
    return odd, carry


def q_mod(word: list[int], length: int) -> int:
    odd, carry = compose(word)
    modulus = 1 << length
    return (-carry * pow(pow(3, odd, modulus), -1, modulus)) % modulus


def cell(seed: int, a: int) -> dict[str, int | bool]:
    word, values = orbit_word(seed, a + 16)
    d = v2(values[a] + 1)
    q_anchor = q_mod(word[:a], a + d)
    z_cost = sum(
        ((q_anchor >> (a + s)) & 1) ^ word[a + s] for s in range(d)
    )
    # Diagonal e_t is recomputed at each t from q_t, rather than importing
    # EXPOSURE-INERT.
    diagonal = 0
    for t in range(a, a + d):
        q_t = q_mod(word[:t], t + 1)
        diagonal += ((q_t >> t) & 1) ^ word[t]
    odd_a = sum(word[:a])
    unit = pow(pow(3, odd_a, 1 << d), -1, 1 << d)
    formula = d - unit.bit_count()
    return {
        "seed": seed,
        "a": a,
        "seed_bitlength": seed.bit_length(),
        "late": a >= seed.bit_length(),
        "x_a": values[a],
        "d_a": d,
        "O_a": odd_a,
        "unit_mod_2d": unit,
        "Z_plus": z_cost,
        "formula_rhs": formula,
        "Delta_plus": diagonal,
        "identity_holds": z_cost == formula,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("q4_pinch_scope_results.json"),
    )
    args = parser.parse_args()

    shallow_d1 = cell(1, 2)
    shallow_d2 = cell(25, 6)
    deep_control = cell(27, 18)
    rows = [shallow_d1, shallow_d2, deep_control]

    assert all(row["late"] and row["identity_holds"] for row in rows)
    assert shallow_d1["d_a"] == 1 and shallow_d1["Z_plus"] == 0
    assert shallow_d2["d_a"] == 2 and shallow_d2["Z_plus"] == 0
    assert deep_control["d_a"] == 4 and deep_control["Z_plus"] == 1
    assert all(row["Delta_plus"] == 0 for row in rows)

    payload = {
        "iteration": "4.8",
        "arithmetic": "exact Python integers",
        "claim_refuted": (
            "unqualified Statement C sentence Z^+[a,a+d_a) >= 1 for every "
            "a >= bitlength(n)"
        ),
        "corrected_scope_surviving": "the displayed positivity proof assumes d_a >= 3",
        "cells": rows,
        "verdict": "UNQUALIFIED_PINCH_C_POSITIVITY_REFUTED",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print("4.8")
    for row in rows:
        print(
            "seed={seed} a={a} bitlen={seed_bitlength} x_a={x_a} "
            "d={d_a} Z={Z_plus} Delta={Delta_plus}".format(**row)
        )
    print(payload["verdict"])
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
