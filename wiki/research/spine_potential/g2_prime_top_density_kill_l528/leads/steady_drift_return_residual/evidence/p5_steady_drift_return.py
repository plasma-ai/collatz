#!/usr/bin/env python3
"""Exact finite evidence for the P5 depth-{2,3} steady-drift system.

The driver checks the literal shortcut orbit block-by-block, the mantissa
recurrence and residue tables, and an exhaustive prefix-cylinder tree through
a configurable number of blocks.  It explicitly does not prove that every
positive integer exits.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from exact_word_tools import (
    append_parity_block,
    least_prefix_realizer,
    shortcut_T,
    v2,
)


HERE = Path(__file__).resolve().parent


def code_word(code: int, length: int) -> list[int]:
    return [2 + ((code >> (length - 1 - i)) & 1) for i in range(length)]


def check_honest_prefix(x0: int, depths: list[int]) -> tuple[int, list[dict[str, int]]]:
    x = x0
    rows = []
    for i, d in enumerate(depths):
        assert x > 0 and x & 1
        z = x + 1
        assert v2(z) == d
        u = z >> d
        y = x
        for _ in range(d):
            assert y & 1
            y = shortcut_T(y)
        assert y % 2 == 0
        y = shortcut_T(y)  # the single gap step
        z_next = y + 1
        recurrence = (3**d * u + 1) // 2
        assert z_next == recurrence
        rows.append({"d": d, "z": z, "u": u, "z_next": z_next})
        x = y
        if i + 1 < len(depths):
            assert x & 1
    return x, rows


def transition_tables() -> dict[str, object]:
    raw = {}
    joint = {}
    next_three_adic = {}
    for d in (2, 3):
        for dp in (2, 3):
            modulus = 1 << (dp + 2)  # 16 for v=3, 32 for v=4
            residues = [u for u in range(1, modulus, 2) if v2(3**d * u + 1) == dp + 1]
            assert len(residues) == 1
            key = f"{d}->{dp}"
            raw[key] = {"modulus": modulus, "u_residue": residues[0]}

            # Once the current state is itself a return image, reduction of
            # the previous recurrence mod 3 gives this current-state class.
            current_mod3 = 2 if d == 2 else 1
            joint_modulus = 3 * modulus
            joint_residues = [
                u for u in range(1, joint_modulus, 2)
                if u % modulus == residues[0] and u % 3 == current_mod3
            ]
            assert len(joint_residues) == 1
            joint[key] = {"modulus": joint_modulus, "u_residue": joint_residues[0]}

            mod3d = 3**d
            forced = pow(1 << (dp + 1), -1, mod3d)
            next_three_adic[key] = {"modulus": mod3d, "u_next_residue": forced}
    return {
        "raw_2_adic": raw,
        "joint_mod_3_times_2power": joint,
        "forced_output_3_adic": next_three_adic,
    }


def cylinder_tree(max_blocks: int) -> dict[str, object]:
    # state: carry, odd_count, clock, least_x, terminal_zero_lift_run, code
    states = [(0, 0, 0, 0, 0, 0)]
    levels = []
    selected: dict[int, tuple[int, list[int]]] = {}
    total_literal_checks = 0
    for level in range(1, max_blocks + 1):
        new_states = []
        min_x = None
        min_code = 0
        max_zero = -1
        max_zero_example = None
        zero_edges = 0
        for carry, odd, clock, parent_x, zero_run, code in states:
            for d in (2, 3):
                c2, o2, n2 = append_parity_block(carry, odd, clock, d)
                x2 = least_prefix_realizer(c2, o2, n2)
                code2 = (code << 1) | (d - 2)
                if level == 1:
                    tau = None
                    zr2 = 0
                else:
                    assert x2 >= parent_x
                    assert (x2 - parent_x) % (1 << clock) == 0
                    tau = (x2 - parent_x) >> clock
                    zr2 = zero_run + 1 if tau == 0 else 0
                    zero_edges += int(tau == 0)
                if min_x is None or x2 < min_x:
                    min_x, min_code = x2, code2
                if zr2 > max_zero:
                    max_zero = zr2
                    max_zero_example = (x2, code2)
                if level <= 10:
                    check_honest_prefix(x2, code_word(code2, level))
                    total_literal_checks += 1
                new_states.append((c2, o2, n2, x2, zr2, code2))
        assert min_x is not None and max_zero_example is not None
        min_depths = code_word(min_code, level)
        selected[level] = (min_x, min_depths)
        levels.append({
            "blocks": level,
            "cylinders": len(new_states),
            "minimum_least_x": min_x,
            "minimum_least_z": min_x + 1,
            "minimum_word": min_depths,
            "max_terminal_zero_lift_run": max_zero,
            "zero_lift_edges": zero_edges,
            "max_zero_example_x": max_zero_example[0],
            "max_zero_example_word": code_word(max_zero_example[1], level),
        })
        states = new_states

    # Literal rechecks at every recorded minimum, including the deep levels.
    for x, ds in selected.values():
        check_honest_prefix(x, ds)
        total_literal_checks += 1
    return {
        "levels": levels,
        "literal_prefix_checks": total_literal_checks,
        "interpretation": (
            "least representatives are nested; a zero lift means the same positive integer "
            "extends one more block. Finite maxima do not imply a uniform bound"
        ),
    }


def seed_census(limit: int) -> dict[str, object]:
    lengths = Counter()
    best = (-1, 0, [], 0, 0)
    recurrence_checks = 0
    for z0 in range(1, limit + 1):
        z = z0
        ds = []
        while len(ds) < 128:
            d = v2(z)
            if d not in (2, 3):
                break
            u = z >> d
            z2 = (3**d * u + 1) // 2
            # Cross-check against the literal T block at every admitted step.
            x2, rows = check_honest_prefix(z - 1, [d])
            assert x2 + 1 == z2 and rows[0]["z_next"] == z2
            recurrence_checks += 1
            ds.append(d)
            z = z2
        lengths[len(ds)] += 1
        if len(ds) > best[0]:
            best = (len(ds), z0, ds, z, v2(z))
    return {
        "z0_range": [1, limit],
        "survival_length_counts": dict(sorted(lengths.items())),
        "longest": {
            "blocks": best[0],
            "z0": best[1],
            "depth_word": best[2],
            "exit_z": best[3],
            "exit_depth": best[4],
        },
        "literal_recurrence_checks": recurrence_checks,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, default=HERE / "p5_steady_drift_return.json")
    ap.add_argument("--max-blocks", type=int, default=18)
    ap.add_argument("--seed-limit", type=int, default=1 << 20)
    args = ap.parse_args()
    assert 4 <= args.max_blocks <= 20
    assert 1000 <= args.seed_limit <= (1 << 23)

    tables = transition_tables()
    tree = cylinder_tree(args.max_blocks)
    census = seed_census(args.seed_limit)

    # Sign mutation: at z=40 (x=39), d=3 and the literal plus block gives
    # z'=68.  Replacing the even-step +1 by -1 gives 67 and leaves the orbit.
    z, d, u = 40, 3, 5
    plus = (3**d * u + 1) // 2
    minus = (3**d * u - 1) // 2
    x_after, _ = check_honest_prefix(z - 1, [d])
    assert x_after + 1 == plus == 68
    assert minus == 67 and minus != plus

    # Scope mutation: v2 >= 3 is not enough.  z=28 has d=2 and moves to
    # z'=32 of depth 5, outside the {2,3} family.
    relaxed_z = 28
    relaxed_next = (9 * (relaxed_z >> 2) + 1) // 2
    assert relaxed_next == 32 and v2(relaxed_next) == 5

    result = {
        "status": "PASS",
        "standing": "finite exact evidence only; the infinite exclusion remains open",
        "return_identity": "3^d u + 1 = 2^(d_next+1) u_next, d,d_next in {2,3}",
        "transition_tables": tables,
        "prefix_cylinders": tree,
        "positive_seed_census": census,
        "mutations": {
            "flip_plus_deposit": {
                "rejected": True,
                "witness_z": z,
                "literal_plus_next": plus,
                "mutated_minus_next": minus,
            },
            "replace_exact_depth_by_at_least_3": {
                "rejected": True,
                "witness_z": relaxed_z,
                "next_z": relaxed_next,
                "next_depth": 5,
            },
        },
        "scope": (
            "all 2^J depth cylinders through J=max_blocks and all positive z0 through seed_limit; "
            "no extrapolation to an infinite path"
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        f"P5 DRIVER PASS: tree through {args.max_blocks} blocks; seeds z<= {args.seed_limit}; "
        "2/2 mutations rejected; finite scope only"
    )
    print(f"output: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
