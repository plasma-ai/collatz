#!/usr/bin/env python3
"""Exact breadth probe for the D=2 Mersenne-shadow lead E2."""

from __future__ import annotations

import argparse
import json


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def split_three_part(m: int) -> tuple[int, int]:
    a = 0
    while m % 3 == 0:
        a += 1
        m //= 3
    return a, m


def is_climbing_block(x: int) -> bool:
    """A D=2 block with (t,g)=(2,1)."""
    if x <= 0 or not x & 1 or v2(x + 1) != 2:
        return False
    m = (x + 1) // 4
    return v2(9 * m - 1) == 1


def next_climbing_endpoint(x: int) -> int:
    assert is_climbing_block(x)
    y = (9 * x + 5) // 8
    assert y & 1
    return y


def actual_run(x: int) -> tuple[int, int]:
    r = 0
    y = x
    while is_climbing_block(y):
        y = next_climbing_endpoint(y)
        r += 1
    return r, y


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-x-exclusive", type=int, required=True)
    args = ap.parse_args()
    assert args.max_x_exclusive >= 3

    checked = 0
    dictionary_failures: list[dict[str, int]] = []
    exit_failures: list[dict[str, int]] = []
    run_histogram: dict[int, int] = {}
    max_run = 0
    max_run_witness = 0

    collar_states = 0
    collar_hits = 0
    minimum_proxy_margin: int | None = None
    minimum_proxy_witness: dict[str, int] | None = None

    # Exact c=1 prediction:
    # r initial climbing blocks iff v2(x+5) >= 3r+1.
    for x in range(1, args.max_x_exclusive, 2):
        checked += 1
        actual, endpoint = actual_run(x)
        predicted = max(0, (v2(x + 5) - 1) // 3)
        run_histogram[actual] = run_histogram.get(actual, 0) + 1
        if actual > max_run:
            max_run, max_run_witness = actual, x
        if actual != predicted and len(dictionary_failures) < 10:
            dictionary_failures.append(
                {"x": x, "actual": actual, "predicted": predicted}
            )

        if actual:
            expected_endpoint = (pow(9, actual) * (x + 5)) // pow(8, actual) - 5
            if endpoint != expected_endpoint and len(exit_failures) < 10:
                exit_failures.append(
                    {
                        "x": x,
                        "run": actual,
                        "endpoint": endpoint,
                        "expected": expected_endpoint,
                    }
                )

            # Test the exact finite proxy used by collar_inertness under the
            # survey's proposed identification d=t=2.
            d = 2
            m = (x + 1) // 4
            _, m_tilde = split_three_part(m)
            lhs = 16 * m_tilde.bit_length() * d.bit_length() ** 2
            margin = lhs - d
            collar_states += 1
            if lhs <= d:
                collar_hits += 1
            if minimum_proxy_margin is None or margin < minimum_proxy_margin:
                minimum_proxy_margin = margin
                minimum_proxy_witness = {
                    "x": x,
                    "d": d,
                    "m": m,
                    "m_tilde": m_tilde,
                    "lhs": lhs,
                    "rhs": d,
                    "lhs_minus_rhs": margin,
                }

    # Mutation controls pin the O(1) in the modulus to c=1.
    mutation_c0 = {
        "x": 3,
        "congruent_mod_2^(3r)": (3 + 5) % 8 == 0,
        "has_one_climbing_block": is_climbing_block(3),
    }
    mutation_c2 = {
        "x": 11,
        "congruent_mod_2^(3r+2)": (11 + 5) % 32 == 0,
        "has_one_climbing_block": is_climbing_block(11),
    }

    result = {
        "bound": {"max_x_exclusive": args.max_x_exclusive},
        "checked_positive_odd_x": checked,
        "dictionary": {
            "exact_claim": (
                "at least r consecutive (t,g)=(2,1) blocks from x "
                "iff x == -5 (mod 2^(3r+1))"
            ),
            "equivalent_run_formula": (
                "run(x)=max(0,floor((v2(x+5)-1)/3))"
            ),
            "failures": dictionary_failures,
            "run_histogram": {
                str(k): v for k, v in sorted(run_histogram.items())
            },
            "maximum_run": max_run,
            "maximum_run_first_witness": max_run_witness,
        },
        "exit_law": {
            "claim": (
                "after L climbing blocks, y+5=9^L(x+5)/8^L"
            ),
            "failures": exit_failures,
        },
        "collar_proxy_under_d_equals_t_equals_2": {
            "tested_states_with_a_climbing_block": collar_states,
            "hits": collar_hits,
            "minimum_failure_margin": minimum_proxy_witness,
            "interpretation": (
                "the survey's bounded-d claim reverses the collar scaling: "
                "the proxy requires small mantissa height relative to d, "
                "and d=2 makes the collar empty"
            ),
        },
        "mutation_controls": {
            "c=0_is_too_weak": mutation_c0,
            "c=2_is_too_strong": mutation_c2,
        },
    }
    print(json.dumps(result, indent=2, sort_keys=True))

    assert not dictionary_failures
    assert not exit_failures
    assert mutation_c0["congruent_mod_2^(3r)"]
    assert not mutation_c0["has_one_climbing_block"]
    assert not mutation_c2["congruent_mod_2^(3r+2)"]
    assert mutation_c2["has_one_climbing_block"]
    assert collar_states > 0
    assert collar_hits == 0


if __name__ == "__main__":
    main()
