#!/usr/bin/env python3
"""Exact search/certificate for contractive periodic perpetuity cylinders."""

import argparse
from fractions import Fraction


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-period", type=int, required=True)
    args = ap.parse_args()
    assert 1 <= args.max_period <= 500
    candidates = []
    for n in range(1, args.max_period + 1):
        H = n
        while pow(3, H) <= pow(2, n + H):
            H += 1
        candidates.append((Fraction(n + H, n), n, H))
    candidates.sort()
    exponent, n, H = candidates[0]

    # Explicit 7-crossing, 12-band certificate: five h=2 followed by two h=1.
    hs = [2] * 5 + [1] * 2
    P = Fraction(1)
    period_sum = Fraction(0)
    for h in hs:
        period_sum += P
        P *= 2 * Fraction(2, 3) ** h  # delta=1
    assert P == Fraction(2**19, 3**12) < 1
    assert pow(3, 11) < pow(2, 18)  # one less total h is noncontractive
    g = 0
    while Fraction(2, 3) ** (g + 1) * period_sum / (1 - P) > 1:
        g += 1
    alpha_inf = Fraction(2, 3) ** (g + 1) * period_sum / (1 - P)
    assert alpha_inf <= 1
    assert pow(3, 12) > pow(2, 19)

    print("[02-B]+[06-F] periodic-cylinder exact search")
    print(f"search bound: 1<=period<={args.max_period}")
    print(f"best code exponent in search: (n+H)/n={exponent} at (n,H)=({n},{H})")
    print("first ten:")
    for e, nn, hh in candidates[:10]:
        print(f"  n={nn:3d} H={hh:3d} exponent={e}")
    print("explicit period: n=7 H=12, h=(2,2,2,2,2,1,1), delta=1")
    print(f"period multiplier={P}; minimum g={g}; alpha_infinity={alpha_inf}")
    print("mutation control: H=11 gives 2^18/3^11>1 (noncontractive)")
    print("period probability cost=2^-19; band census factor=3^12; exact net >1")
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
