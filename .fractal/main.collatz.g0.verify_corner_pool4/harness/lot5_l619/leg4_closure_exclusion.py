#!/usr/bin/env python3
"""Formal closure and equality-boundary attack for L619."""

from __future__ import annotations

import argparse
from fractions import Fraction


def budget(bits: tuple[int, ...]) -> tuple[Fraction, int, int]:
    odd_count = 0
    direct = Fraction(0)
    pair_numerator = 0
    for i, bit in enumerate(bits):
        if bit:
            odd_count += 1
            pair_numerator *= 3
        else:
            direct += Fraction(2**i, 3**odd_count)
            pair_numerator += 2**i
    if Fraction(pair_numerator, 3**odd_count) != direct:
        raise AssertionError("independent budget representations disagree")
    return direct, odd_count, pair_numerator


def affine_carry(bits: tuple[int, ...]) -> tuple[int, int]:
    carry = 0
    odd_count = 0
    for i, bit in enumerate(bits):
        if bit:
            carry = 3 * carry + 2**i
            odd_count += 1
    return carry, odd_count


def replay(x: int, bits: tuple[int, ...]) -> tuple[int, bool]:
    y = x
    for bit in bits:
        if y % 2 != bit:
            return y, False
        y = y // 2 if bit == 0 else (3 * y + 1) // 2
    return y, True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()

    failures: list[str] = []
    formal_words = integral_candidates = valid_closures = 0
    odd_valid = 0

    for length in range(2, 15):
        for mask in range(2**length):
            bits = tuple((mask >> i) & 1 for i in range(length))
            direct_budget, odds, _ = budget(bits)
            delta = 2**length - 3**odds
            if odds == 0 or delta <= 0:
                continue
            formal_words += 1

            rho, affine_odds = affine_carry(bits)
            if affine_odds != odds:
                failures.append(f"odd-count disagreement: {bits}")
                continue
            x = Fraction(rho, delta)
            closure_rhs = Fraction((x + 1) * delta, 3**odds)
            if closure_rhs != direct_budget:
                failures.append(f"closure identity: A={length}, bits={bits}")

            if x.denominator != 1 or x <= 0:
                continue
            integral_candidates += 1
            xi = x.numerator
            end, parity_valid = replay(xi, bits)
            if not parity_valid or end != xi:
                continue
            valid_closures += 1
            odd_valid += xi % 2

            # The closure computation and every prefix identity use only this
            # element's orbit closure.  No comparison with another cycle
            # element or minimum is made.
            prefix = ()
            for k in range(length + 1):
                bk, fk, pair = budget(prefix)
                if bk != Fraction(pair, 3**fk):
                    failures.append(f"prefix pair: x={xi}, k={k}")
                prefix = bits[: k + 1]

    # Boundary fence: equality is deliberately not sent to the exclusion
    # predicate.  The planted control changes > to >= and must kill this tuple.
    b, t0, d, f = 1, 2, 1, 0
    lhs = b * t0
    rhs = (d + 1) * 3**f
    predicate = lhs >= rhs if args.control else lhs > rhs
    if lhs != rhs or predicate:
        failures.append(
            f"equality boundary: lhs={lhs}, rhs={rhs}, predicate={predicate}"
        )

    residue_cases = 0
    for x in range(5, 2**18, 4):
        residue_cases += 1
        if (3 * x + 1) % 4 or (3 * x + 1) // 4 >= x:
            failures.append(f"mod-4 descent: x={x}")
            break

    print(
        "L619 LEG4 closure/exclusion:",
        f"{formal_words} Delta-positive formal words,",
        f"{integral_candidates} positive integral candidates,",
        f"{valid_closures} parity-valid closures ({odd_valid} odd starts),",
        f"{residue_cases} mod-4 descent cases",
    )
    if failures:
        print("first failure:", failures[0])
        if args.control:
            print("CONTROL FLIPPED: exclusion predicate > changed to >=")
        else:
            print("REAL LEG FAILED")
        return 1
    print("equality witness: b*t_0 = (D+1)*3^f = 2 is not excluded")
    print("REAL LEG PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
