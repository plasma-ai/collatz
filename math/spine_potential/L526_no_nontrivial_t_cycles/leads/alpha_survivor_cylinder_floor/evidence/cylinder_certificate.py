#!/usr/bin/env python3
"""Exact certificate for a surviving perpetuity cylinder.

Cylinder: g=5; every crossing jump delta_i=1; every intervening run h_i=2.
Then alpha_n is a prefix of q^6 sum_{i>=0}(8/9)^i, hence <64/81,
and the cylinder probability is 2^(-3n-4).  This is an exact asymptotic
floor on sigma_n and beats 9^-n from n=24 onward.
"""

import argparse
from fractions import Fraction


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-depth", type=int, required=True)
    args = ap.parse_args()
    assert 1 <= args.max_depth <= 10000
    q = Fraction(2, 3)
    limit = Fraction(64, 81)
    first_beats = None
    g4_first_death = None
    for n in range(1, args.max_depth + 1):
        alpha = sum(q**6 * Fraction(8, 9)**i for i in range(n))
        closed = limit * (1 - Fraction(8, 9)**n)
        probability = Fraction(1, 2 ** (3 * n + 4))
        assert alpha == closed < limit < 1
        assert probability == Fraction(1, 64) * Fraction(1, 2)**n * Fraction(1, 4)**(n - 1)
        alpha_g4 = sum(q**5 * Fraction(8, 9)**i for i in range(n))
        if alpha_g4 > 1 and g4_first_death is None:
            g4_first_death = n
        if probability > Fraction(1, 9**n) and first_beats is None:
            first_beats = n
    assert first_beats == 24
    assert g4_first_death == 16
    print("[02-B]+[06-F] exact surviving-cylinder certificate")
    print(f"checked depths 1..{args.max_depth}")
    print("alpha_n = (64/81)*(1-(8/9)^n) < 64/81 < 1")
    print("cylinder probability = 2^(-3n-4) = (1/16)*8^(-n)")
    print(f"first n with cylinder probability > 9^(-n): {first_beats}")
    print(f"mutation control g=4 first has alpha_n>1 at n={g4_first_death}")
    print("net census multiplier over each h=2 crossing: 9/8 > 1")
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
