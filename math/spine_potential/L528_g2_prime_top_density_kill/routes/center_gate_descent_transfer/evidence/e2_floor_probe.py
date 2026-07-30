#!/usr/bin/env python3
"""Exact breadth probe for Lemma F's monomial-window floor."""

from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path


SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)
TARGETS = ((19, 12), (65, 41), (84, 53))
TWIN_CYCLE = (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)


def error(rung: tuple[int, int]) -> int:
    a, k = rung
    return (1 << a) - 3**k


def monomial_window(d_mod: int) -> list[tuple[int, int, int]]:
    """All (b,i,3^b 2^i) with b,i>=0 and monomial <= D/2."""
    result: list[tuple[int, int, int]] = []
    p3 = 1
    b = 0
    while 2 * p3 <= d_mod:
        value = p3
        i = 0
        while 2 * value <= d_mod:
            result.append((b, i, value))
            value *= 2
            i += 1
        p3 *= 3
        b += 1
    return result


def order_two(d_mod: int, cap: int) -> int | None:
    x = 1
    for i in range(1, cap + 1):
        x = (2 * x) % d_mod
        if x == 1:
            return i
    return None


def full_orbit_minimum(d_mod: int, u: int, sign: int, b_values: set[int]) -> dict:
    period = order_two(d_mod, d_mod)
    if period is None:
        raise AssertionError("order must be at most D")
    inv = pow(u, -1, d_mod)
    minimum = d_mod
    arg = None
    for b in sorted(b_values):
        x = sign * pow(3, b, d_mod) * inv % d_mod
        for i in range(period):
            if x < minimum:
                minimum, arg = x, (b, i)
            x = (2 * x) % d_mod
    return {"period": period, "minimum": minimum, "arg": arg}


def verify_twin_cycle() -> dict[str, object]:
    transitions = []
    carry_rows = []
    all_ok = True
    for idx, start in enumerate(TWIN_CYCLE):
        x = start
        c = 0
        ones = 0
        word = []
        orbit = []
        for j in range(11):
            orbit.append(x)
            odd = x & 1
            word.append(odd)
            if odd:
                x = (3 * x - 1) // 2
                c = 3 * c + (1 << j)
                ones += 1
            else:
                x //= 2
        expected_orbit = tuple(
            TWIN_CYCLE[(idx + j) % len(TWIN_CYCLE)] for j in range(11)
        )
        row_ok = (
            tuple(orbit) == expected_orbit
            and x == start
            and ones == 7
            and c == 139 * start
            and (3**ones - (1 << 11)) == 139
        )
        all_ok = all_ok and row_ok
        transitions.append({"start": start, "orbit": orbit, "ok": row_ok})
        carry_rows.append(
            {"start": start, "word": word, "ones": ones, "carry": c}
        )
    return {
        "cycle": TWIN_CYCLE,
        "rows": transitions,
        "carry_rows": carry_rows,
        "all_11_rotations_ok": all_ok,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-rungs", type=int, required=True)
    parser.add_argument("--max-monomials-per-cell", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.max_rungs != 3:
        parser.error("registered breadth domain has exactly three rungs")

    index = {rung: i for i, rung in enumerate(SPINE)}
    cells = []
    failures = []
    pure_mutation_hits = []
    principal_pin = None
    for rung in TARGETS:
        j = index[rung]
        prev = SPINE[j - 1]
        d_mod = abs(error(rung))
        d_prev = abs(error(prev))
        eprime = abs(
            (1 << (rung[0] - prev[0])) - 3 ** (rung[1] - prev[1])
        )
        labels = sorted(
            {
                u
                for u in (d_prev, eprime)
                if u > 1 and math.gcd(u, d_mod) == 1
            }
        )
        window = monomial_window(d_mod)
        if len(window) > args.max_monomials_per_cell:
            raise RuntimeError(
                f"monomial cap hit at {rung}: {len(window)} > "
                f"{args.max_monomials_per_cell}"
            )
        max_monomial = max(value for _, _, value in window)
        b_values = {b for b, _, _ in window}
        for u in labels:
            inv = pow(u, -1, d_mod)
            for sign in (1, -1):
                minimum = d_mod
                argmin = None
                cell_ok = True
                tightest_slack = None
                for b, i, monomial in window:
                    z = sign * monomial * inv % d_mod
                    inequality_ok = z * u >= d_mod - monomial
                    if not inequality_ok:
                        cell_ok = False
                        failures.append(
                            {
                                "rung": rung,
                                "u": u,
                                "sign": sign,
                                "b": b,
                                "i": i,
                                "monomial": monomial,
                                "z": z,
                            }
                        )
                    slack = z * u - (d_mod - monomial)
                    if tightest_slack is None or slack < tightest_slack:
                        tightest_slack = slack
                    if z < minimum:
                        minimum, argmin = z, (b, i, monomial)
                global_floor = Fraction(d_mod - max_monomial, u)
                full = None
                if d_mod == 7153:
                    full = full_orbit_minimum(
                        d_mod, u, sign, b_values
                    )
                    if u == 139 and sign == 1:
                        principal_pin = {
                            "window_minimum": minimum,
                            "window_argmin": argmin,
                            "floor": {
                                "numerator": global_floor.numerator,
                                "denominator": global_floor.denominator,
                            },
                            "coarse_D_over_2u_ceiling": (
                                d_mod + 2 * u - 1
                            )
                            // (2 * u),
                            "full_orbit": full,
                        }
                cells.append(
                    {
                        "rung": rung,
                        "D": d_mod,
                        "previous": prev,
                        "D_previous": d_prev,
                        "eprime_abs": eprime,
                        "u": u,
                        "sign": sign,
                        "monomial_count": len(window),
                        "max_monomial": max_monomial,
                        "minimum": minimum,
                        "argmin": argmin,
                        "global_floor": {
                            "numerator": global_floor.numerator,
                            "denominator": global_floor.denominator,
                        },
                        "tightest_integer_slack": tightest_slack,
                        "full_orbit_if_D7153": full,
                        "ok": cell_ok and Fraction(minimum) >= global_floor,
                    }
                )

        # Smooth-label mutation u=1.  Every positive-sign window monomial
        # gives z=M and hence quotient m=0.
        for b, i, monomial in window[: min(8, len(window))]:
            z = monomial % d_mod
            m_zero = z == monomial and z * 1 - monomial == 0
            pure_mutation_hits.append(
                {
                    "rung": rung,
                    "b": b,
                    "i": i,
                    "monomial": monomial,
                    "z": z,
                    "m_zero": m_zero,
                }
            )

    twin = verify_twin_cycle()
    all_floor_ok = not failures and all(bool(cell["ok"]) for cell in cells)
    mutation_ok = (
        all(bool(row["m_zero"]) for row in pure_mutation_hits)
        and bool(twin["all_11_rotations_ok"])
    )
    pin_ok = (
        principal_pin is not None
        and principal_pin["window_minimum"] == 361
        and principal_pin["full_orbit"]["minimum"] == 1
        and principal_pin["coarse_D_over_2u_ceiling"] == 26
    )
    outcome = (
        "survived-probe"
        if all_floor_ok and mutation_ok and pin_ok
        else "falsified-as-probed"
    )
    result = {
        "probe": "E2 Leg 1 monomial-window floor",
        "domain": {
            "rungs": TARGETS,
            "label_rule": "{previous spine conductor, |current e'|}",
            "signs": [-1, 1],
            "b_i": "all nonnegative pairs with 3^b 2^i <= D/2",
            "cell_count": len(cells),
        },
        "cells": cells,
        "failures": failures,
        "pure_monomial_mutation": pure_mutation_hits,
        "twin_17_cycle": twin,
        "principal_pin_D7153_u139": principal_pin,
        "all_floor_cells_ok": all_floor_ok,
        "mutations_ok": mutation_ok,
        "principal_pin_ok": pin_ok,
        "outcome": outcome,
        "limitation": (
            "The report did not enumerate 'accumulated non-unit eprime "
            "products'; only the stated finite label rule was probed."
        ),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"cells={len(cells)}")
    print(f"all_floor_cells_ok={all_floor_ok}")
    print(f"mutations_ok={mutation_ok}")
    print(f"principal_pin={principal_pin}")
    print(f"outcome={outcome}")
    return 0 if outcome == "survived-probe" else 1


if __name__ == "__main__":
    raise SystemExit(main())
