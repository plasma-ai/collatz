#!/usr/bin/env python3
"""Finite Bellman probe for survey lead E3.

For a deterministic map F and cutoff N, exterior states m>N carry boundary
value m.  On [1,N] we compute the least solution of

    V_N(n) = max(n, V_N(F(n))).

Internal directed cycles are assigned their largest state.  This is exactly
the maximum state seen before the first exterior hit or repeated state.
"""

from __future__ import annotations

import argparse
import json


def shortcut(n: int, odd_multiplier: int) -> int:
    return n // 2 if n % 2 == 0 else (odd_multiplier * n + 1) // 2


def solve_truncation(n_max: int, odd_multiplier: int) -> dict[int, int]:
    value: dict[int, int] = {}

    for start in range(1, n_max + 1):
        if start in value:
            continue
        path: list[int] = []
        position: dict[int, int] = {}
        n = start
        terminal_value: int

        while True:
            if n > n_max:
                terminal_value = n
                break
            if n in value:
                terminal_value = value[n]
                break
            if n in position:
                cycle_start = position[n]
                cycle = path[cycle_start:]
                cycle_value = max(cycle)
                for x in cycle:
                    value[x] = cycle_value
                path = path[:cycle_start]
                terminal_value = cycle_value
                break
            position[n] = len(path)
            path.append(n)
            n = shortcut(n, odd_multiplier)

        for x in reversed(path):
            terminal_value = max(x, terminal_value)
            value[x] = terminal_value

    return value


def direct_stopped_max(
    start: int, n_max: int, odd_multiplier: int
) -> tuple[int, str, int]:
    seen: set[int] = set()
    n = start
    maximum = n
    steps = 0
    while n <= n_max and n not in seen:
        seen.add(n)
        maximum = max(maximum, n)
        n = shortcut(n, odd_multiplier)
        steps += 1
    maximum = max(maximum, n)
    return maximum, ("exit" if n > n_max else "repeat"), steps


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-n", type=int, required=True)
    ap.add_argument("--five-seed", type=int, required=True)
    ap.add_argument("--five-thresholds", type=str, required=True)
    args = ap.parse_args()
    assert args.max_n >= 1 and args.five_seed >= 1
    thresholds = [int(x) for x in args.five_thresholds.split(",")]
    assert thresholds and all(x >= 1 for x in thresholds)

    values = solve_truncation(args.max_n, odd_multiplier=3)
    bellman_failures: list[dict[str, int]] = []
    direct_failures: list[dict[str, int]] = []
    mutation_witness: dict[str, int] | None = None

    for n in range(1, args.max_n + 1):
        nxt = shortcut(n, 3)
        tail = values[nxt] if nxt <= args.max_n else nxt
        rhs = max(n, tail)
        if values[n] != rhs and len(bellman_failures) < 10:
            bellman_failures.append(
                {"n": n, "value": values[n], "rhs": rhs, "next": nxt}
            )
        direct, _, _ = direct_stopped_max(n, args.max_n, 3)
        if values[n] != direct and len(direct_failures) < 10:
            direct_failures.append(
                {"n": n, "value": values[n], "direct": direct}
            )
        if mutation_witness is None and values[n] != tail:
            mutation_witness = {
                "n": n,
                "value": values[n],
                "tail_value": tail,
                "next": nxt,
            }

    five_trace = []
    for bound in thresholds:
        maximum, status, steps = direct_stopped_max(
            args.five_seed, bound, odd_multiplier=5
        )
        five_trace.append(
            {
                "threshold": bound,
                "stopped_maximum": maximum,
                "status": status,
                "steps": steps,
            }
        )

    result = {
        "bounds": {
            "standard_truncation_max_n": args.max_n,
            "five_n_plus_one_seed": args.five_seed,
            "five_n_plus_one_thresholds": thresholds,
        },
        "standard_shortcut": {
            "states_checked": args.max_n,
            "bellman_failures": bellman_failures,
            "direct_stopped_orbit_max_failures": direct_failures,
            "largest_truncated_value": max(values.values()),
        },
        "mutation_control_drop_max_head": {
            "mutated_equation": "V(n)=V(T(n))",
            "first_witness_where_computed_V_violates_mutation": (
                mutation_witness
            ),
        },
        "five_n_plus_one_shortcut": {
            "warning": (
                "finite threshold exits are computational evidence only, "
                "not a proof that the seed diverges"
            ),
            "trace": five_trace,
        },
    }
    print(json.dumps(result, indent=2, sort_keys=True))

    assert not bellman_failures
    assert not direct_failures
    assert mutation_witness is not None
    assert all(row["status"] == "exit" for row in five_trace)
    assert all(
        five_trace[i]["stopped_maximum"]
        < five_trace[i + 1]["stopped_maximum"]
        for i in range(len(five_trace) - 1)
    )


if __name__ == "__main__":
    main()
