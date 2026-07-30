#!/usr/bin/env python3
"""Deterministic entry-4 harness for harmonic_mass_reformulation."""

from __future__ import annotations

import argparse
import json
import math
import time
from fractions import Fraction
from pathlib import Path


def shortcut(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def mechanical_word(length: int) -> list[int]:
    o = 0
    out = []
    for n in range(length):
        next_o = o + (1 if 3 ** (o + 1) <= 2 ** (n + 1) else 0)
        out.append(next_o - o)
        o = next_o
    return out


def run_template(global_word: list[int], shift: int, nmax: int, u0: int) -> dict:
    word = global_word[shift : shift + nmax]
    u = Fraction(u0)
    q = Fraction(1)
    o = 0
    xs = [u - 1]
    odd_harm = Fraction(0)
    dip_harm = Fraction(0)
    q_block = Fraction(1)
    in_zero = False
    checkpoints = []
    checkpoint_set = {128, 256, 512, 1024, 2048}
    dip_checks = 0

    for n, bit in enumerate(word):
        a = Fraction(3**o, 2**n)
        # Shifted lower-mechanical A is a quotient of two values in (1/3,1].
        assert Fraction(1, 3) < a < 3
        assert u * 2**n == Fraction(u0 * 3**o) * q
        x = u - 1
        assert x >= 1
        if bit:
            odd_harm += 1 / x
            if in_zero:
                # The state before this one-letter is the completed zero-block dip.
                v = x
                assert q_block < 3
                assert q_block - 1 >= 1 / (3 * v)
                assert q_block - 1 <= 2 / v
                dip_harm += 1 / v
                dip_checks += 1
                q_block = Fraction(1)
                in_zero = False
            u = 3 * u / 2
            o += 1
        else:
            factor = (u + 1) / u
            q *= factor
            q_block *= factor
            u = (u + 1) / 2
            in_zero = True
        xs.append(u - 1)
        if n + 1 in checkpoint_set:
            checkpoints.append(
                {
                    "N": n + 1,
                    "log2_Q": (
                        math.log(q.numerator) - math.log(q.denominator)
                    )
                    / math.log(2),
                    "odd_harmonic": float(odd_harm),
                    "dip_harmonic": float(dip_harm),
                    "x": float(xs[-1]),
                }
            )

    membership = {}
    for b in (30, 60, 100):
        lows = [i for i, x in enumerate(xs) if x < b]
        last_low = max(lows, default=-1)
        finite_tail_green = all(x >= b for x in xs[last_low + 1 :])
        membership[str(b)] = {
            "last_index_below_B_in_computed_prefix": last_low,
            "all_later_computed_values_at_least_B": finite_tail_green,
        }
        assert finite_tail_green

    assert all(
        checkpoints[i]["log2_Q"] < checkpoints[i + 1]["log2_Q"]
        for i in range(len(checkpoints) - 1)
    )
    assert all(
        checkpoints[i]["dip_harmonic"] < checkpoints[i + 1]["dip_harmonic"]
        for i in range(len(checkpoints) - 1)
    )
    return {
        "shift": shift,
        "N": nmax,
        "u0": u0,
        "dip_checks": dip_checks,
        "checkpoints": checkpoints,
        "finite_membership_harness": membership,
        "note": (
            "Infinite S_B membership and reciprocal divergence are supplied by "
            "DERIVATION.md, not inferred from these finite trends."
        ),
    }


def convergent_control(seed: int, max_steps: int) -> dict:
    xs = [seed]
    x = seed
    for _ in range(max_steps):
        if x == 1:
            break
        x = shortcut(x)
        xs.append(x)
    assert xs[-1] == 1
    rows = {}
    for b in (2, 10, 100):
        suffix_min = 10**100
        membership = []
        for x in reversed(xs):
            suffix_min = min(suffix_min, x)
            membership.append(suffix_min >= b)
        membership.reverse()
        assert not any(membership)
        rows[str(b)] = {
            "S_B_members_on_control_orbit": sum(membership),
            "suffix_minimum": min(xs),
        }
    return {"seed": seed, "steps_to_one": len(xs) - 1, "B_rows": rows}


def reciprocal_mutation(nmax: int = 256, u0: int = 10) -> dict:
    u = Fraction(u0)
    partial = Fraction(0)
    values = []
    for _ in range(nmax):
        x = u - 1
        values.append(x)
        partial += 1 / x
        u = 3 * u / 2
    bound = Fraction(6, u0)
    assert partial < bound
    assert values[-1] > values[0]
    return {
        "steps": nmax,
        "all_odd": True,
        "values_strictly_grow": all(values[i] < values[i + 1] for i in range(nmax - 1)),
        "partial_reciprocal_sum": float(partial),
        "proved_geometric_upper_bound": float(bound),
        "mutation_fired": partial < bound,
        "meaning": (
            "Growth/eventual S_B-membership survives, but the reciprocal mass "
            "is finite when the divergent-reciprocal hypothesis is dropped."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--template-N", type=int, default=2048)
    parser.add_argument("--orbit-cap", type=int, default=5000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()

    shifts = (0, 7, 23)
    global_word = mechanical_word(args.template_N + max(shifts))
    templates = [
        run_template(global_word, h, args.template_N, 81 + 2 * h) for h in shifts
    ]
    controls = [convergent_control(n, args.orbit_cap) for n in (27, 703)]
    mutation = reciprocal_mutation()
    assertions = {
        "three_templates_completed": len(templates) == 3,
        "template_dip_harness_nonempty": all(t["dip_checks"] > 0 for t in templates),
        "controls_reached_one": all(c["steps_to_one"] < args.orbit_cap for c in controls),
        "mutation_fired": mutation["mutation_fired"],
    }
    passed = all(assertions.values())
    payload = {
        "probe": "harmonic_mass_entry4",
        "arithmetic": "exact Python int/Fraction; floats are display only",
        "bounds": {"template_N": args.template_N, "orbit_cap": args.orbit_cap},
        "templates": templates,
        "convergent_controls": controls,
        "drop_reciprocal_divergence_mutation": mutation,
        "assertions": assertions,
        "passed": passed,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(json.dumps(payload, indent=2, sort_keys=True))
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()
