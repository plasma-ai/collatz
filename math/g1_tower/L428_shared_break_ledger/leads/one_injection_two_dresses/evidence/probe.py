#!/usr/bin/env python3
"""Exact Fraction probe for the two bank identities."""

from __future__ import annotations

import argparse
import json
from fractions import Fraction


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-seed", type=int, default=512)
    ap.add_argument("--steps", type=int, default=256)
    ap.add_argument("--max-window", type=int, default=24)
    ap.add_argument("--max-W", type=int, default=4)
    args = ap.parse_args()
    if not (1 <= args.max_seed <= 100_000):
        raise SystemExit("--max-seed must lie in [1,100000]")
    if not (1 <= args.steps <= 10_000):
        raise SystemExit("--steps must lie in [1,10000]")
    if not (1 <= args.max_window <= args.steps):
        raise SystemExit("--max-window must lie in [1,steps]")
    if not (0 <= args.max_W <= 30):
        raise SystemExit("--max-W must lie in [0,30]")

    windows = 0
    tame_checks = 0
    tame_true = 0
    word_mutation_witness = None
    endpoint_swap_witness = None

    for seed in range(1, args.max_seed + 1):
        xs = [seed]
        for _ in range(args.steps):
            xs.append(T(xs[-1]))

        # Prefix products make every window bank a quotient.
        odd_bank = [Fraction(1)]
        even_bank = [Fraction(1)]
        odd_count = [0]
        for x in xs[:-1]:
            odd_bank.append(
                odd_bank[-1] * (Fraction(3 * x + 1, 3 * x) if x & 1 else 1)
            )
            even_bank.append(
                even_bank[-1]
                * (Fraction(x + 2, x + 1) if not (x & 1) else 1)
            )
            odd_count.append(odd_count[-1] + (x & 1))

        for e in range(args.steps):
            for k in range(e + 1, min(args.steps, e + args.max_window) + 1):
                N = k - e
                O = odd_count[k] - odd_count[e]
                P = odd_bank[k] / odd_bank[e]
                Q = even_bank[k] / even_bank[e]
                common = Fraction(2**N, 3**O)
                assert P == Fraction(xs[k], xs[e]) * common
                assert Q == Fraction(xs[k] + 1, xs[e] + 1) * common
                windows += 1

                if word_mutation_witness is None:
                    # Change O by one while keeping endpoints fixed.
                    mutated = Fraction(xs[k] + 1, xs[e] + 1) * common / 3
                    if mutated != Q:
                        word_mutation_witness = {
                            "seed": seed,
                            "e": e,
                            "k": k,
                            "O": O,
                            "mutation": "replace O by O+1",
                        }
                if endpoint_swap_witness is None:
                    mutated = Fraction(xs[e] + 1, xs[k] + 1) * common
                    if mutated != Q:
                        endpoint_swap_witness = {
                            "seed": seed,
                            "e": e,
                            "k": k,
                            "x_e": xs[e],
                            "x_k": xs[k],
                        }

        for k in range(args.steps + 1):
            Qk = even_bank[k]
            O = odd_count[k]
            for W in range(args.max_W + 1):
                tame = 3**O <= 2 ** (k + W)
                floor = Qk >= Fraction(xs[k] + 1, (2**W) * (seed + 1))
                assert tame == floor
                tame_checks += 1
                tame_true += int(tame)

    assert word_mutation_witness is not None
    assert endpoint_swap_witness is not None
    assert tame_true > 0
    print(
        json.dumps(
            {
                "bounds": {
                    "seeds": f"1..{args.max_seed}",
                    "shortcut_steps_per_seed": args.steps,
                    "window_lengths": f"1..{args.max_window}",
                    "W": f"0..{args.max_W}",
                },
                "fraction_exact_window_checks_per_identity": windows,
                "tameness_floor_equivalences": tame_checks,
                "antecedent_true_tame_cases": tame_true,
                "controls": {
                    "word_mutation_fired": True,
                    "word_mutation_witness": word_mutation_witness,
                    "endpoint_swap_fired": True,
                    "endpoint_swap_witness": endpoint_swap_witness,
                },
                "unprobed_proof_obligation": (
                    "No explicit common quantitative injection theorem was "
                    "stated from which both open H1 and H2 target laws follow."
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
