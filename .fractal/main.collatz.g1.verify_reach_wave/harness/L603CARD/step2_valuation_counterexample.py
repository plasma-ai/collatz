#!/usr/bin/env python3
"""Exact counterexample to L603 Step 2's claimed 3-adic valuation."""

from __future__ import annotations

import argparse
from fractions import Fraction


def valuation(integer: int, prime: int) -> int:
    if integer == 0:
        raise ValueError("the valuation of zero is undefined")
    integer = abs(integer)
    result = 0
    while integer % prime == 0:
        result += 1
        integer //= prime
    return result


def rational_valuation(value: Fraction, prime: int) -> int:
    return valuation(value.numerator, prime) - valuation(value.denominator, prime)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--e", type=int, default=2)
    args = parser.parse_args()
    if args.e < 1:
        raise SystemExit("e must be positive")

    # K=1, d_n=n+1 and g_n=e: a=b=1, c=0.
    a = b = 1
    c = 0
    e = args.e
    A = a
    C = c
    B = b
    E = e
    W = b
    G = 0
    B_s = B + a
    F_s = E
    X = Fraction(2 ** (W + G), 3**W)
    lower_point = Fraction(2 ** (B_s + F_s), 3**B_s)
    upper_point = (2**c) * lower_point
    lower_coefficient = X
    upper_coefficient = -(2**e) * X
    combined = lower_coefficient + upper_coefficient
    claimed_v3 = -W
    actual_v3 = rational_valuation(combined, 3)
    omitted_v3 = valuation(1 - 2**e, 3)

    valid = (
        A > 0
        and C >= 0
        and all(a * n + b >= 1 and c * n + e >= 1 for n in range(64))
    )
    refutation = (
        valid
        and lower_point == upper_point
        and combined != 0
        and actual_v3 != claimed_v3
    )
    print(f"input: K=1, (a,b,c,e)=(1,1,0,{e})")
    print(f"schedule: d_n=n+1, g_n={e}; hypotheses_valid={valid}")
    print(f"q=3^{A}/2^{A+C}={Fraction(3**A, 2 ** (A + C))}")
    print(f"lower_point={lower_point}; upper_point={upper_point}; coincide={lower_point == upper_point}")
    print(f"X={X}; combined=X*(1-2^e)={combined}; nonzero={combined != 0}")
    print(f"claimed v_3=-W={claimed_v3}")
    print(f"actual v_3(combined)={actual_v3}")
    print(f"omitted v_3(1-2^e)={omitted_v3}")
    print("aggregate_nonzero=" + str(combined != 0))
    print("STEP2_VALUATION_REFUTATION_REPRODUCED=" + str(refutation))
    return 0 if refutation else 1


if __name__ == "__main__":
    raise SystemExit(main())
