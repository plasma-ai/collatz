#!/usr/bin/env python3
"""Backward-generated exact attack on frozen section (B).

The frozen implementations start at C and iterate the lifted division state
forward.  This checker instead chooses a terminal state and a digit word, then
reconstructs all states backwards by s_i = 2*s_{i+1} - eps_i*P.  This is a
different generation direction and exposes both the intended positive-C theorem
and the literal negative-C boundary defect.

All arithmetic is Python arbitrary-precision integer or Fraction arithmetic.
There are no floating-point operations.
"""

from __future__ import annotations

import argparse
import math
from fractions import Fraction
from itertools import product


def inverse_odd_schoolbook(denominator: int, width: int) -> int:
    value = 0
    for bit in range(width):
        if ((denominator * value - 1) >> bit) & 1:
            value |= 1 << bit
        assert (denominator * value - 1) % (1 << (bit + 1)) == 0
    return value


def backward_states(p: int, terminal: int, digits: tuple[int, ...]) -> list[int]:
    states = [0] * (len(digits) + 1)
    states[-1] = terminal
    for i in range(len(digits) - 1, -1, -1):
        states[i] = 2 * states[i + 1] - digits[i] * p
    return states


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-modulus", type=int, required=True)
    parser.add_argument("--digits", type=int, required=True)
    args = parser.parse_args()
    assert 3 <= args.max_modulus <= 255
    assert 2 <= args.digits <= 12

    accepted = state_checks = run_windows = canonical_windows = 0
    sign_mutation_fires = lift_mutation_fires = 0
    for p in range(3, args.max_modulus + 1, 2):
        for terminal in range(1, p):
            for digits in product((0, 1), repeat=args.digits):
                states = backward_states(p, terminal, digits)
                c = states[0]
                if c <= 0 or math.gcd(c, p) != 1:
                    continue
                accepted += 1

                # Independent whole-prefix digit check via schoolbook inverse.
                encoded = sum(bit << i for i, bit in enumerate(digits))
                expected = -c * inverse_odd_schoolbook(p, args.digits)
                assert encoded == expected % (1 << args.digits)

                partial = 0
                for i, bit in enumerate(digits):
                    assert states[i] > 0
                    assert states[i] % 2 == bit
                    assert states[i + 1] == (states[i] + bit * p) // 2
                    partial += bit << i
                    assert c + p * partial == (1 << (i + 1)) * states[i + 1]
                    assert ((1 << i) * states[i] - c) % p == 0
                    state_checks += 1

                    wrong_sign_digit = (
                        c * inverse_odd_schoolbook(p, args.digits)
                        >> i
                    ) & 1
                    sign_mutation_fires += int(wrong_sign_digit != bit)
                    if states[i] >= p:
                        lift_mutation_fires += int((states[i] % p) % 2 != bit)

                    for ell in range(1, args.digits - i + 1):
                        zeros = all(x == 0 for x in digits[i : i + ell])
                        equality = states[i] == (1 << ell) * states[i + ell]
                        assert zeros == equality
                        run_windows += 1
                        if states[i] < p:
                            assert 0 < states[i] < p
                            end_residue = c * pow(2, -(i + ell), p) % p
                            if zeros:
                                assert states[i + ell] == end_residue
                                assert Fraction(states[i + ell], p) < Fraction(
                                    1, 1 << ell
                                )
                            hugging = (
                                states[i] == (1 << ell) * end_residue
                                and Fraction(end_residue, p)
                                < Fraction(1, 1 << ell)
                            )
                            assert zeros == hugging
                            canonical_windows += 1

    assert accepted > 0 and state_checks > 0 and run_windows > 0
    assert sign_mutation_fires > 0
    assert lift_mutation_fires > 0

    # Literal statement-boundary counterexample.  Section (B) assumes only
    # P>=3 odd and gcd(C,P)=1, and spells "canonical strip" as s_i<P.  With
    # P=3,C=-2 those displayed hypotheses hold at i=0, and the first digit is
    # zero, but s_1=-1 is not [C*2^{-1}]_3=2.  Failing input: adding the
    # missing C>0 / 0<s_i hypothesis makes `literal_counterexample` false.
    p, c = 3, -2
    eps0 = c % 2
    s1 = (c + eps0 * p) // 2
    residue = c * pow(2, -1, p) % p
    literal_counterexample = (
        p >= 3
        and p % 2 == 1
        and math.gcd(c, p) == 1
        and c < p
        and eps0 == 0
        and c == 2 * s1
        and s1 != residue
    )
    assert literal_counterexample

    # Unit-condition equivalence, generated from the closed last-summand
    # congruence rather than from the state recurrence.  Failing input:
    # replacing "g is odd" by "g is even" fails on every row.
    unit_rows = wrong_parity_mutation_fires = 0
    for h_previous in range(0, 12):
        for g_previous in range(1, 13):
            c_mod_3 = (
                pow(2, h_previous, 3) * (pow(2, g_previous, 3) - 1)
            ) % 3
            unit = c_mod_3 != 0
            assert unit == (g_previous % 2 == 1)
            wrong_parity_mutation_fires += int(unit != (g_previous % 2 == 0))
            unit_rows += 1
    assert wrong_parity_mutation_fires == unit_rows

    print(
        "LOT2 PASS intended C>0 weld by backward generation:",
        f"{accepted} paths, {state_checks} states, {run_windows} run windows,",
        f"{canonical_windows} canonical windows",
    )
    print(
        "LOT2 MUTATIONS FIRED:",
        f"wrong-sign-digits={sign_mutation_fires},",
        f"discarded-lift-parities={lift_mutation_fires},",
        f"wrong-unit-parity={wrong_parity_mutation_fires}",
    )
    print(
        "LOT2 COUNTEREXAMPLE literal s_i<P reading:",
        "P=3 C=-2 i=0 ell=1 eps0=0 s1=-1 but [C*2^-1]_P=2",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
