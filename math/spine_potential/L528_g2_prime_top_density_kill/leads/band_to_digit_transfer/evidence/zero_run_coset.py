#!/usr/bin/env python3
"""Exact driver for the lifted zero-run/coset bridge.

The driver independently implements binary long division.  It exhausts the
canonical L568 identity on all units modulo odd P <= --max-modulus, tests
noncanonical lifted numerators, and checks the three named corner words at
their varying conductors.

Two mutations must fire:
  M1 replaces the required +C coset by -C;
  M2 discards the integer lift before the recurrence enters the canonical
     strip.

Standard library only; output destination is configurable.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from transfer_common import carry_data, named_words, v2


def long_division_states(p: int, c: int, steps: int) -> tuple[list[int], list[int]]:
    states = [c]
    digits = []
    for _ in range(steps):
        digit = states[-1] & 1
        digits.append(digit)
        states.append((states[-1] + digit * p) // 2)
    return states, digits


def canonical_orbit(p: int, b: int) -> list[int]:
    states = [b]
    nxt = (b + (b & 1) * p) // 2
    while nxt != b:
        states.append(nxt)
        nxt = (nxt + (nxt & 1) * p) // 2
    return states


def zero_run(digits: list[int], i: int) -> int:
    length = 0
    while i + length < len(digits) and digits[i + length] == 0:
        length += 1
    return length


def exhaustive_canonical(max_modulus: int):
    pairs = positions = runs = 0
    sign_mutation_fires = 0
    for p in range(3, max_modulus + 1, 2):
        for c in range(1, p):
            if math.gcd(c, p) != 1:
                continue
            states = canonical_orbit(p, c)
            period = len(states)
            ext_states, digits = long_division_states(p, c, 2 * period + 1)
            assert ext_states[:period] == states
            for i in range(period):
                assert states[i] == c * pow(2, -i, p) % p
                run = zero_run(digits, i)
                assert run == v2(states[i]) if states[i] % 2 == 0 else run == 0
                if run:
                    endpoint = ext_states[i + run]
                    assert states[i] == (1 << run) * endpoint
                    assert (1 << run) * endpoint < p
                    assert endpoint & 1
                    assert endpoint == c * pow(2, -(i + run), p) % p
                    runs += 1
                # M1: -C is the wrong state for digits of -C/P.
                wrong = (-c) * pow(2, -i, p) % p
                if (wrong & 1) != digits[i]:
                    sign_mutation_fires += 1
                positions += 1
            pairs += 1
    assert sign_mutation_fires > 0
    return {
        "unit_pairs": pairs,
        "positions": positions,
        "right_maximal_zero_runs_checked": runs,
        "sign_mutation_fires": sign_mutation_fires,
    }


def lifted_checks(max_modulus: int):
    cases = 0
    lift_mutation_fires = 0
    witnesses = []
    for p in range(3, max_modulus + 1, 2):
        for c in range(p + 1, 4 * p):
            if math.gcd(c, p) != 1:
                continue
            states, digits = long_division_states(p, c, 24)
            for i in range(24):
                assert states[i] == (c * pow(2, -i, p)) % p + (
                    states[i] // p
                ) * p
                # The displayed expression above is a tautological lift check;
                # the substantive congruence is checked separately.
                assert (states[i] - c * pow(2, -i, p)) % p == 0
                if i + 3 <= 24 and digits[i : i + 3] == [0, 0, 0]:
                    assert states[i] == 8 * states[i + 3]
            reduced = c % p
            reduced_digit = reduced & 1
            if reduced_digit != digits[0]:
                lift_mutation_fires += 1
                if len(witnesses) < 5:
                    witnesses.append(
                        {
                            "P": p,
                            "C": c,
                            "true_first_digit": digits[0],
                            "reduced_first_digit": reduced_digit,
                        }
                    )
            cases += 1
    assert lift_mutation_fires > 0
    return {
        "lifted_numerators": cases,
        "discarded_lift_mutation_fires": lift_mutation_fires,
        "witnesses": witnesses,
    }


def named_corner_checks():
    count = 230
    words = named_words(count)
    checkpoints = [1, 2, 3, 4, 10, 25, 50, 75, 120, 180, 220]
    report = {}
    for name, (depths, gaps) in words.items():
        rows = []
        for n in checkpoints:
            h, dsum, carry = carry_data(depths, gaps, n)
            p = 3**dsum
            q = 1 << h
            assert math.gcd(carry, p) == 1
            rbar = (-carry) * pow(p, -1, q) % q
            numerator = p * rbar + carry
            assert numerator % q == 0
            lifted = numerator // q

            # Direct long division reaches exactly the lifted endpoint.
            states, digits = long_division_states(p, carry, h + 24)
            assert sum(bit << i for i, bit in enumerate(digits[:h])) == rbar
            assert states[h] == lifted
            coset = carry * pow(q, -1, p) % p
            assert lifted % p == coset

            low_lift = lifted < p
            if low_lift:
                assert lifted == coset
                # From the anchored offset H, the recurrence is canonical and
                # every future zero run has the exact L568 normalization.
                for i in range(h, h + 20):
                    assert states[i] == carry * pow(2, -i, p) % p
                    run = zero_run(digits, i)
                    if run and i + run <= h + 24:
                        endpoint = states[i + run]
                        assert states[i] == (1 << run) * endpoint
                        assert (1 << run) * endpoint < p
            rows.append(
                {
                    "N": n,
                    "H": h,
                    "D": dsum,
                    "C_over_P_gt_1": carry > p,
                    "lift": lifted // p,
                    "low_lift": low_lift,
                    "endpoint_bits": lifted.bit_length(),
                    "P_bits": p.bit_length(),
                }
            )
        report[name] = rows
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-modulus", type=int, default=255)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("zero_run_coset_results.json"),
    )
    args = parser.parse_args()
    canonical = exhaustive_canonical(args.max_modulus)
    lifted = lifted_checks(min(args.max_modulus, 95))
    named = named_corner_checks()

    # The member c tests must actually exercise C>P; otherwise the most
    # dangerous normalization branch was not covered.
    assert any(row["C_over_P_gt_1"] for row in named["member_c"])
    assert all(row["low_lift"] for rows in named.values() for row in rows)

    result = {
        "result": "PASS",
        "arithmetic": "exact integers only",
        "canonical_exhaustion": canonical,
        "lifted_recurrence": lifted,
        "named_corner_words": named,
        "mutations": {
            "M1_wrong_sign": {
                "status": "FIRED",
                "count": canonical["sign_mutation_fires"],
            },
            "M2_discard_integer_lift": {
                "status": "FIRED",
                "count": lifted["discarded_lift_mutation_fires"],
                "witnesses": lifted["witnesses"],
            },
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        "PASS canonical zero-run/coset bridge: "
        f"{canonical['unit_pairs']} unit pairs, {canonical['positions']} positions"
    )
    print(
        "PASS lifted long division and integer-lift fence: "
        f"{lifted['lifted_numerators']} lifted numerators"
    )
    print(
        "PASS mutations fired: wrong sign "
        f"{canonical['sign_mutation_fires']}, discarded lift "
        f"{lifted['discarded_lift_mutation_fires']}"
    )
    print("PASS varying-conductor controls: greedy, member c, constant/twin")
    print(f"PASS wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
