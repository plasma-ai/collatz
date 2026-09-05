#!/usr/bin/env python3
"""Independent exact cone and par-deflation probe for LEAD 20.4-2."""

from __future__ import annotations

import argparse
import json
import time
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


def bitlen3(d: int) -> int:
    return (3**d).bit_length()


def ceil_ratio(n: int, d: int) -> int:
    return (n + d - 1) // d


def window(d: int, width_denominator: int) -> range:
    top = bitlen3(d)
    width = max(2, d // width_denominator)
    lo = max(d + 1, top - width)
    # top < (5d+2)/3 for every d in the probed range, checked by caller.
    return range(lo, top + 1)


@dataclass(frozen=True)
class DriftState:
    depth: int
    upper: Fraction
    path: tuple[int, ...]


def consume_block(carry: int, n: int, odd_mass: int, d: int) -> tuple[int, int, int]:
    p3 = 3**d
    c2 = p3 * carry + (1 << n) * (p3 - (1 << d))
    return c2, n + d + 1, odd_mass + d


def run_path(
    name: str,
    choose,
    d0: int,
    levels: int,
    width_denominator: int,
) -> tuple[list[dict], int, int]:
    d = d0
    depths = [d]
    carry = n = odd_mass = 0
    upper = Fraction(1)
    rows: list[dict] = []
    sign_mutations = drop_mutations = 0
    for u in range(1, levels + 1):
        choices = list(window(d, width_denominator))
        dp = choose(choices)
        assert dp <= (5 * d + 2) // 3
        carry, n, odd_mass = consume_block(carry, n, odd_mass, d)
        upper *= Fraction(3**d + 1, 1 << (dp + 1))
        modulus = 3**odd_mass
        inv = pow(pow(2, n + dp, modulus), -1, modulus)
        pin = ((carry + (1 << n)) * inv) % modulus
        rep = pin if pin else modulus
        lower = ceil_ratio(rep * upper.denominator, upper.numerator)
        floor_bits = lower.bit_length() - 1
        depths.append(dp)
        par = sum(depths[1:]) + u
        diff = floor_bits - par
        pin_sign = ((carry - (1 << n)) * inv) % modulus
        pin_drop = (carry * inv) % modulus
        sign_mutations += pin_sign != pin
        drop_mutations += pin_drop != pin
        rows.append(
            {
                "level": u,
                "source_depth": d,
                "landing_depth": dp,
                "odd_mass": odd_mass,
                "pin_bits": rep.bit_length() - 1,
                "m0_lower_bits": floor_bits,
                "par_letters_minus_d0": par,
                "difference": diff,
                "in_requested_interval": -8 <= diff <= 0,
            }
        )
        d = dp
    return rows, sign_mutations, drop_mutations


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--d0", type=int, required=True)
    ap.add_argument("--levels", type=int, required=True)
    ap.add_argument("--width-denominator", type=int, required=True)
    ap.add_argument("--timeout-seconds", type=float, required=True)
    ap.add_argument("--json-out", type=Path, required=True)
    args = ap.parse_args()
    assert args.d0 >= 2 and args.levels >= 1 and args.width_denominator >= 2
    deadline = time.monotonic() + args.timeout_seconds

    # At each current depth retain the exact largest possible upper multiplier
    # m_u/m_0.  It is the adversarial path for a lower bound on m_0.
    states: dict[int, DriftState] = {
        args.d0: DriftState(args.d0, Fraction(1), (args.d0,))
    }
    cone_rows: list[dict] = []
    transitions = 0
    timed_out = False
    uniform_floors: list[int] = []

    for level in range(1, args.levels + 1):
        if time.monotonic() >= deadline:
            timed_out = True
            break
        next_states: dict[int, DriftState] = {}
        best_lower: int | None = None
        best_data: dict | None = None
        for d, state in sorted(states.items()):
            choices = window(d, args.width_denominator)
            assert choices.stop - 1 <= (5 * d + 2) // 3
            modulus = 3**d
            for dp in choices:
                if transitions % 256 == 0 and time.monotonic() >= deadline:
                    timed_out = True
                    break
                upper = state.upper * Fraction(3**d + 1, 1 << (dp + 1))
                pin = pow(pow(2, dp + 1, modulus), -1, modulus)
                lower = ceil_ratio(pin * upper.denominator, upper.numerator)
                transitions += 1
                if best_lower is None or lower < best_lower:
                    best_lower = lower
                    best_data = {
                        "source_depth": d,
                        "landing_depth": dp,
                        "path": list(state.path + (dp,)),
                        "pin_bits": pin.bit_length() - 1,
                    }
                incumbent = next_states.get(dp)
                candidate = DriftState(dp, upper, state.path + (dp,))
                if incumbent is None or upper > incumbent.upper:
                    next_states[dp] = candidate
            if timed_out:
                break
        if best_lower is not None:
            floor_bits = best_lower.bit_length() - 1
            uniform_floors.append(floor_bits)
            row = {
                "level": level,
                "source_state_count": len(states),
                "landing_state_count": len(next_states),
                "transitions_cumulative": transitions,
                "uniform_m0_lower_bits": floor_bits,
                "argmin": best_data,
            }
            cone_rows.append(row)
            print("CONE " + json.dumps(row, sort_keys=True), flush=True)
        states = next_states
        if timed_out or not states:
            break

    path_results = {}
    mutation_sign = mutation_drop = 0
    if not timed_out and len(cone_rows) == args.levels:
        selectors = {
            "bottom": lambda xs: xs[0],
            "midpoint": lambda xs: xs[len(xs) // 2],
            "top": lambda xs: xs[-1],
        }
        for name, selector in selectors.items():
            rows, sm, dm = run_path(
                name,
                selector,
                args.d0,
                args.levels,
                args.width_denominator,
            )
            mutation_sign += sm
            mutation_drop += dm
            path_results[name] = rows
            print(
                "PATH "
                + json.dumps(
                    {
                        "name": name,
                        "differences": [r["difference"] for r in rows],
                        "all_in_requested_interval": all(
                            r["in_requested_interval"] for r in rows
                        ),
                    },
                    sort_keys=True,
                ),
                flush=True,
            )

    floors_strictly_increase = all(
        a < b for a, b in zip(uniform_floors, uniform_floors[1:])
    )
    all_par_checks = bool(path_results) and all(
        row["in_requested_interval"]
        for rows in path_results.values()
        for row in rows
    )
    result = {
        "parameters": vars(args) | {"json_out": str(args.json_out)},
        "arithmetic": "exact integers and Fraction",
        "transitions_tested_exhaustively_within_cone": transitions,
        "levels_completed": len(cone_rows),
        "timed_out": timed_out,
        "cone_rows": cone_rows,
        "uniform_floors_strictly_increase": floors_strictly_increase,
        "path_results": path_results,
        "all_requested_par_intervals_hold": all_par_checks,
        "pin_sign_mutations_fired": mutation_sign,
        "pin_drop_2N_mutations_fired": mutation_drop,
    }
    args.json_out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "FINAL "
        + json.dumps(
            {
                "transitions": transitions,
                "levels": len(cone_rows),
                "timed_out": timed_out,
                "floors": uniform_floors,
                "floors_strictly_increase": floors_strictly_increase,
                "all_par_checks": all_par_checks,
                "sign_mutations": mutation_sign,
                "drop_mutations": mutation_drop,
                "json_out": str(args.json_out),
            },
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
