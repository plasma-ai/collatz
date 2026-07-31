#!/usr/bin/env python3
"""Exact driver for the quantitative band-to-digit criterion.

Exhaustively checks the high-/low-lift algebra on small affine data, verifies
the full-coset sufficient form, and evaluates the exact recurrence-frontier
quantities on all three named word controls.

Firing mutations:
  M1 drops the necessary -S_N correction from the exact identity;
  M2 applies a reduced coset representative on a high lift.

Standard library only; output destination is configurable.
"""

from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path

from transfer_common import carry_data, named_words


def coset(p: int, c: int) -> list[int]:
    b = c % p
    states = [b]
    nxt = 2 * b % p
    while nxt != b:
        states.append(nxt)
        nxt = 2 * nxt % p
    return states


def least_l_for_floor(p: int, a: int) -> int:
    """Least L >= 0 such that a >= P/2^L, by exact integer comparison."""
    length = 0
    while (a << length) < p:
        length += 1
    return length


def affine_data(p: int, c: int, h: int):
    q = 1 << h
    rbar = (-c) * pow(p, -1, q) % q
    numerator = p * rbar + c
    assert numerator % q == 0
    a = numerator // q
    return q, rbar, a


def exhaustive_affine(max_modulus: int, max_h: int):
    cases = high = low = 0
    correction_mutations = high_coset_mutations = 0
    high_witnesses = []
    for p in range(3, max_modulus + 1, 2):
        for c in range(1, 4 * p):
            if math.gcd(c, p) != 1:
                continue
            for h in range(1, max_h + 1):
                q, rbar, a = affine_data(p, c, h)
                s = Fraction(c, p)
                assert Fraction(q * a, p) - s == rbar

                # M1: omitting S falsely raises the lower bound.
                if Fraction(q * a, p) > rbar:
                    correction_mutations += 1

                if a >= p:
                    high += 1
                    assert Fraction(rbar) >= q - s
                    reduced = a % p
                    # M2: the reduced coset point is not the lifted endpoint.
                    if reduced != a:
                        high_coset_mutations += 1
                        if len(high_witnesses) < 5:
                            high_witnesses.append(
                                {
                                    "P": p,
                                    "C": c,
                                    "H": h,
                                    "rbar": rbar,
                                    "lifted_a": a,
                                    "reduced_a": reduced,
                                }
                            )
                else:
                    low += 1
                    canonical = c * pow(q, -1, p) % p
                    assert a == canonical
                    minimum = min(coset(p, c))
                    assert a >= minimum
                    ell = least_l_for_floor(p, minimum)
                    assert Fraction(minimum, p) >= Fraction(1, 1 << ell)
                    assert Fraction(rbar) >= Fraction(q, 1 << ell) - s
                cases += 1
    assert correction_mutations == cases
    assert high_coset_mutations == high and high > 0
    return {
        "cases": cases,
        "low_lifts": low,
        "high_lifts": high,
        "drop_S_mutation_fires": correction_mutations,
        "drop_lift_mutation_fires": high_coset_mutations,
        "high_lift_witnesses": high_witnesses,
    }


def named_checks():
    count = 330
    report = {}
    for name, (depths, gaps) in named_words(count).items():
        rows = []
        for n in [1, 2, 3, 4, 10, 25, 50, 75, 100, 150, 220, 300]:
            h, dsum, c = carry_data(depths, gaps, n)
            p = 3**dsum
            q, rbar, a = affine_data(p, c, h)
            s = Fraction(c, p)
            assert Fraction(q * a, p) - s == rbar
            low_lift = a < p
            if low_lift:
                assert a == c * pow(q, -1, p) % p
            else:
                assert Fraction(rbar) >= q - s

            anchored_l = least_l_for_floor(p, a)
            f = h - anchored_l
            lower = Fraction(q, 1 << anchored_l) - s
            assert Fraction(rbar) >= lower
            # When the theorem's asymptotic condition is numerically active,
            # verify the claimed bit-frontier consequence.
            active = (1 << max(f, 0)) >= 2 * s if f >= 0 else False
            if active:
                assert rbar >= (1 << max(f - 1, 0))
                assert rbar.bit_length() >= f
            rows.append(
                {
                    "N": n,
                    "H": h,
                    "D": dsum,
                    "low_lift": low_lift,
                    "anchored_L": anchored_l,
                    "F=H-L": f,
                    "rbar_bits": rbar.bit_length(),
                    "frontier_implication_active": bool(active),
                    "C_over_P_integer_part": c // p,
                }
            )
        report[name] = rows
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-modulus", type=int, default=95)
    parser.add_argument("--max-h", type=int, default=11)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("quantitative_criterion_results.json"),
    )
    args = parser.parse_args()
    exhaustive = exhaustive_affine(args.max_modulus, args.max_h)
    named = named_checks()
    assert all(row["frontier_implication_active"] for rows in named.values() for row in rows)

    result = {
        "result": "PASS",
        "arithmetic": "exact integers and Fraction; no floats in verdicts",
        "exhaustive_affine": exhaustive,
        "named_corner_words": named,
        "criterion": {
            "identity": "rbar = Q*a/P - C/P",
            "high_lift": "a>=P => rbar>=Q-B",
            "low_lift": "a>=P/2^L => rbar>=2^(H-L)-B",
            "conclusion": "H-L -> infinity implies unbounded rbar and a diverging one-bit frontier",
        },
        "mutations": {
            "M1_drop_C_over_P": {
                "status": "FIRED",
                "count": exhaustive["drop_S_mutation_fires"],
            },
            "M2_reduce_high_lift": {
                "status": "FIRED",
                "count": exhaustive["drop_lift_mutation_fires"],
                "witnesses": exhaustive["high_lift_witnesses"],
            },
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        "PASS affine transfer identity and lift dichotomy: "
        f"{exhaustive['cases']} exhaustive cases "
        f"({exhaustive['low_lifts']} low, {exhaustive['high_lifts']} high)"
    )
    print("PASS full-coset floor implies anchored quantitative lower bound")
    print("PASS recurrence-frontier implication on greedy, member c, and constant control")
    print(
        "PASS mutations fired: dropped correction "
        f"{exhaustive['drop_S_mutation_fires']}, reduced high lift "
        f"{exhaustive['drop_lift_mutation_fires']}"
    )
    print(f"PASS wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

