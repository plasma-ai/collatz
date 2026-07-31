#!/usr/bin/env python3
"""Independent exact-integer audit of L601's T/cylinder conventions."""

from __future__ import annotations

import argparse
from fractions import Fraction


def shortcut_t(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def audit_seed(seed: int, max_depth: int, parity_after: bool) -> int:
    x = seed
    carry = 0
    odd_count = 0
    s_value = Fraction(0)
    checks = 0

    for n in range(max_depth + 1):
        lhs = (2**n) * x
        rhs = (3**odd_count) * seed + carry
        assert lhs == rhs, (
            f"cylinder mismatch seed={seed} N={n}: {lhs} != {rhs}"
        )
        assert Fraction(carry) == (3**odd_count) * s_value

        p_value = Fraction(3**odd_count, 2**n)
        div_scale = Fraction(3**odd_count + carry, 2**n)
        assert div_scale == p_value * (1 + s_value)
        assert p_value * (1 + s_value) <= x
        assert x <= seed * p_value * (1 + s_value)

        if n > 0:
            modulus = 2**n
            residue = (-carry * pow(3**odd_count, -1, modulus)) % modulus
            assert residue == seed % modulus, (
                f"residue mismatch seed={seed} N={n}: {residue} != {seed % modulus}"
            )
        checks += 5 if n > 0 else 4

        before_bit = x % 2
        next_x = shortcut_t(x)
        bit = next_x % 2 if parity_after else before_bit
        carry = (3**bit) * carry + bit * (2**n)
        odd_count += bit
        if bit:
            s_value += Fraction(2**n, 3**odd_count)
        x = next_x

    return checks


def wrong_convention_control() -> tuple[int, int]:
    seed = 2
    x1 = shortcut_t(seed)
    wrong_bit = x1 % 2
    wrong_carry = wrong_bit
    lhs = 2 * x1
    rhs = (3**wrong_bit) * seed + wrong_carry
    assert lhs != rhs
    return lhs, rhs


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--inject-parity-after",
        action="store_true",
        help="mutation control: use parity after each step (must fail)",
    )
    args = parser.parse_args()

    total = 0
    try:
        for seed in range(1, 129):
            total += audit_seed(seed, 96, args.inject_parity_after)
    except AssertionError as exc:
        print(f"RESULT=FAIL {exc}")
        return 1

    lhs, rhs = wrong_convention_control()
    print("CHECK exact-cylinder-numerics")
    print("SEEDS=1..128 DEPTHS=0..96 ARITHMETIC=int+Fraction")
    print(f"ASSERTIONS={total}")
    print(
        "WRONG_PARITY_AFTER_CONTROL seed=2 N=1 "
        f"lhs={lhs} wrong_rhs={rhs} discrepancy={lhs-rhs}"
    )
    print("RESULT=PASS parity-before conventions and all exact identities agree")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
