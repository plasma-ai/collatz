#!/usr/bin/env python3
"""Exact controls showing what consecutive prime-hit chains do not determine."""

from fractions import Fraction
from math import gcd


def lcm(xs):
    out = 1
    for x in xs:
        out = out * x // gcd(out, x)
    return out


def main() -> None:
    # Same p=5 hit set and chain edge at the radical level, different p-adic
    # maxima and hence different lcm reciprocals.
    v1, v2 = [5, 5], [25, 25]
    assert [x % 5 == 0 for x in v1] == [x % 5 == 0 for x in v2] == [True, True]
    assert Fraction(1, lcm(v1)) == Fraction(1, 5)
    assert Fraction(1, lcm(v2)) == Fraction(1, 25)

    # Same separate p=5 and p=7 one-hit probabilities and zero recycling in
    # each two-sample population, different cross-prime coupling.
    pop_a = [[5, 1], [1, 7]]
    pop_b = [[35, 1], [1, 1]]
    for p in (5, 7):
        hits_a = sum(any(c % p == 0 for c in row) for row in pop_a)
        hits_b = sum(any(c % p == 0 for c in row) for row in pop_b)
        assert hits_a == hits_b == 1
        assert all(sum(c % p == 0 for c in row) <= 1 for row in pop_a + pop_b)
    moment_a = sum(Fraction(1, lcm(row)) for row in pop_a) / 2
    moment_b = sum(Fraction(1, lcm(row)) for row in pop_b) / 2
    assert moment_a == Fraction(6, 35)
    assert moment_b == Fraction(18, 35)

    print("[07-b] moment-bridge logical controls")
    print("same radical p=5 chain [hit,hit]: reciprocal lcm 1/5 versus 1/25")
    print("same separate p=5,p=7 first-hit laws and zero recycling: moments 6/35 versus 18/35")
    print("RESULT: PASS (prime powers and cross-prime coupling are independent obligations)")


if __name__ == "__main__":
    main()
