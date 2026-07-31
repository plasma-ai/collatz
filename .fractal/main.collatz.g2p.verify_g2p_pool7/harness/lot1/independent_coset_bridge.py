#!/usr/bin/env python3
"""Independent exact audit of T1 and the corrected periodic bridge.

This is intentionally not a port of either committed evidence driver.
T1 is checked by explicit subgroup enumeration and prime-by-prime
denominator cancellation.  The bridge is reconstructed in the reverse
direction as a block-affine identity over exact rationals.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from itertools import product
from math import gcd


def v_p(n: int, p: int) -> int:
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def order_and_subgroup(a: int, modulus: int) -> tuple[int, set[int]]:
    """Enumerate <a> directly; no phi/order factorization is used."""
    if modulus == 1:
        return 1, {0}
    assert gcd(a, modulus) == 1
    seen: set[int] = set()
    x = 1
    while x not in seen:
        seen.add(x)
        x = x * a % modulus
    assert x == 1
    return len(seen), seen


def pattern_data(pattern: tuple[int, ...]) -> tuple[int, int, int, int, int]:
    delta = sum(pattern)
    shift = len(pattern) + delta
    c = 0
    s = 0
    for depth in pattern:
        s += 1 + depth
        c = 3**depth * c + 2**s
    assert s == shift
    f = 3**delta - 2**shift
    assert f != 0
    g = gcd(c, abs(f))
    return delta, shift, c, f, g


def allowed_window(pattern: tuple[int, ...]) -> set[int]:
    vals = {0}
    offset = 0
    for depth in pattern:
        width = 1 + depth
        vals = {v + (r << offset) for v in vals for r in range(0, 1 << width, 2)}
        offset += width
    return {v // 2 for v in vals}


def bridge_checks() -> int:
    checks = 0
    for length in range(1, 7):
        for pattern in product((1, 2), repeat=length):
            delta, shift, c, f, _ = pattern_data(pattern)
            prefix = 4 + delta
            cumulative = []
            dsum = 0
            for depth in pattern:
                dsum += depth
                cumulative.append(dsum)

            # Three deterministic reverse-digit choices, including both edges.
            choices = [
                tuple(0 for _ in pattern),
                tuple((1 << (1 + d)) - 2 for d in pattern),
                tuple(2 if d == 1 else 4 for d in pattern),
            ]
            q_window = allowed_window(pattern)
            for remainders in choices:
                terminal = Fraction(-2, 3 ** (prefix + delta))
                u = terminal
                for i in range(length - 1, -1, -1):
                    depth = pattern[i]
                    width = 1 + depth
                    u = (1 << width) * (
                        u + Fraction(1, 3 ** (prefix + cumulative[i]))
                    ) + remainders[i]

                residue = 0
                offset = 0
                for depth, rem in zip(pattern, remainders):
                    residue += rem << offset
                    offset += 1 + depth

                # Direct reverse composition, derived without the author's
                # forward-map/digit-prediction routine.
                closed = (
                    (1 << shift) * terminal
                    + Fraction(c, 3 ** (prefix + delta))
                    + residue
                )
                assert u == closed

                star0 = Fraction(c, f * 3**prefix)
                star1 = Fraction(c, f * 3 ** (prefix + delta))
                digit = residue // 2
                assert residue % 2 == 0
                assert digit in q_window
                assert Fraction(u - star0, 2) == (
                    (1 << shift) * Fraction(terminal - star1, 2) + digit
                )
                checks += 1

    # The correction is load-bearing: the old full-conductor statement has a
    # nonunit numerator on this pinned witness.
    witness = (1, 1, 2, 2, 2, 2, 2, 2)
    _, _, c, f, g = pattern_data(witness)
    assert (c, f, g) == (49350364, 588665, 7)
    assert gcd(c // 2, f) == 7
    assert gcd((c // 2) // g, f // g) == 1
    return checks


def t1_checks(inject_sign_flip: bool) -> tuple[int, int, int]:
    states = 0
    patterns = 0
    proper_cosets = 0
    # Through length five includes the first proper-coset case
    # (1,2,2,2,2) while keeping direct subgroup enumeration genuinely small.
    for length in range(1, 6):
        for pattern in product((1, 2), repeat=length):
            delta, shift, c, f, g = pattern_data(pattern)
            if f <= 0:  # T1's criterion page works on supercritical patterns.
                continue
            patterns += 1
            modulus = f // g
            ord3, subgroup = order_and_subgroup(3, modulus)
            base = (c // (2 * g)) % modulus if modulus > 1 else 0
            if modulus > 1:
                assert gcd(base, modulus) == 1
                coset = {base * h % modulus for h in subgroup}
                if len(coset) < sum(gcd(x, modulus) == 1 for x in range(modulus)):
                    proper_cosets += 1
            else:
                coset = {0}

            for previous_depth in (1, 2):
                for exponent in range(previous_depth + 1, 8):
                    for b in range(1, 3 ** (exponent - previous_depth), 2):
                        a = 3**previous_depth * b + 1
                        twice_nprime = a * f + c
                        assert twice_nprime % 2 == 0
                        nprime = twice_nprime // 2

                        # Prime-by-prime 3-cancellation plus the independently
                        # computed F-cancellation.
                        v = min(exponent, v_p(nprime, 3))
                        expected_common = g * 3**v
                        actual_common = gcd(nprime, f * 3**exponent)
                        assert actual_common == expected_common
                        reduced_n = nprime // actual_common
                        reduced_q = f * 3**exponent // actual_common
                        r = exponent - v
                        assert reduced_q == modulus * 3**r
                        assert gcd(reduced_n, reduced_q) == 1

                        claimed_base = (-base) % modulus if inject_sign_flip and modulus > 1 else base
                        claimed_coset = (
                            {claimed_base * h % modulus for h in subgroup}
                            if modulus > 1
                            else {0}
                        )
                        assert reduced_n % modulus in claimed_coset, (
                            "coset membership failed",
                            pattern,
                            exponent,
                            b,
                            modulus,
                        )
                        if modulus > 1:
                            predicted = base * pow(pow(3, v, modulus), -1, modulus) % modulus
                            assert reduced_n % modulus == predicted
                            # Membership in ``coset`` is already an explicit
                            # discrete-log witness: that set was generated one
                            # multiplication by 3 at a time, not from an order
                            # formula.  Re-searching it for every state would
                            # obscure the algebra under quadratic repetition.
                            assert reduced_n % modulus in coset
                        states += 1

    for exponent in range(1, 10):
        order, _ = order_and_subgroup(2, 3**exponent)
        assert order == 2 * 3 ** (exponent - 1)
    return patterns, states, proper_cosets


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--inject-sign-flip",
        action="store_true",
        help="negative control: replace the plus coset by the twin coset",
    )
    args = parser.parse_args()
    bridge = bridge_checks()
    patterns, states, proper = t1_checks(args.inject_sign_flip)
    print(
        "independent lot-1 audit: "
        f"bridge block identities={bridge}; supercritical patterns={patterns}; "
        f"reachable-state algebra checks={states}; proper-coset patterns={proper}; "
        "ord_3^v(2) checked v=1..9"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
