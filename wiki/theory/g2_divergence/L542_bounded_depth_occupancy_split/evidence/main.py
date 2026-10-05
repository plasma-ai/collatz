#!/usr/bin/env python3
"""Exact finite evidence for L542's occupancy displays.

What this checks
----------------
1. For B=1..8, F_B(n) is both the recurrence in the statement and the
   brute-force count of length-n binary words avoiding 1^(B+1), throughout
   a finite exhaustive range.
2. The rational generating function

     G_B(z)=(1+...+z^B)/(1-z-...-z^(B+1))

   gives G_B(1/2)=2^(B+2)-2 and hence

     sum_(j>=0) F_B(j+1) 2^-j = 2^(B+3)-6.

   Exact partial sums are accompanied by a certified geometric tail.
   Appending a block of h=B+1 bits offers at most 2^h-1 choices, so the
   weighted h-step ratio is q=(2^h-1)/2^h<1.
3. For every odd seed below 2^14 and B=1..5, the maximal distinct prefix
   before its first depth violation/repetition satisfies the stated
   per-block F_B cap and the reciprocal-mass bound.  This corroborates but
   does not prove the universal orbit theorem.
4. For x=4k+1, 1<=k<2^16, the next odd Syracuse point is below x; the exact
   algebra is 3x+1=4(3k+1).

All verdicts use Python integers and ``Fraction``.  Deterministic; expected
runtime a few seconds.  Exit 0 means these checks passed.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import sys
import time

from tools import Checker, evidence_parser


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def syracuse(x: int) -> int:
    y = 3 * x + 1
    return y >> v2(y)


def f_values(B: int, through: int) -> list[int]:
    """F_B(n): length-n words avoiding 1^(B+1)."""
    values = [1]
    for n in range(1, through + 1):
        if n <= B:
            values.append(1 << n)
        else:
            values.append(sum(values[n - r] for r in range(1, B + 2)))
    return values


def brute_word_count(B: int, n: int) -> int:
    forbidden = "1" * (B + 1)
    if n == 0:
        return 1
    return sum(
        forbidden not in format(word, f"0{n}b") for word in range(1 << n)
    )


def check_word_counts(checker: Checker) -> None:
    for B in range(1, 9):
        through = min(15, B + 9)
        values = f_values(B, through)
        checker.check(
            f"B={B}: recurrence equals exhaustive avoidance count, n=0..{through}",
            all(values[n] == brute_word_count(B, n) for n in range(through + 1)),
        )


def check_generating_functions(checker: Checker) -> None:
    cutoff = 128
    for B in range(1, 9):
        h = B + 1
        values = f_values(B, cutoff + h + 1)

        numerator = sum(Fraction(1, 2**r) for r in range(B + 1))
        denominator = 1 - sum(Fraction(1, 2**r) for r in range(1, B + 2))
        g_half = numerator / denominator
        total = 2 * (g_half - 1)
        claimed = Fraction(2 ** (B + 3) - 6)
        checker.check(
            f"B={B}: G_B(1/2)=2^(B+2)-2 and mass constant exact",
            g_half == 2 ** (B + 2) - 2 and total == claimed,
        )

        # Target term for n=j+1 is b_n=2 F_B(n) 2^-n.
        partial = sum(
            (Fraction(2 * values[n], 2**n) for n in range(1, cutoff + 2)),
            Fraction(0),
        )
        remainder = total - partial
        q = Fraction((1 << h) - 1, 1 << h)
        first_residue_terms = sum(
            (
                Fraction(2 * values[cutoff + 1 + r], 2 ** (cutoff + 1 + r))
                for r in range(1, h + 1)
            ),
            Fraction(0),
        )
        tail_bound = first_residue_terms / (1 - q)
        checker.check(
            f"B={B}: positive remainder has certified h-step geometric tail",
            0 < remainder <= tail_bound and 0 < q < 1,
        )

        # Direct finite verification of the block-extension inequality used
        # by the tail proof.
        checker.check(
            f"B={B}: F(n+h) <= (2^h-1)F(n), n=0..{cutoff}",
            all(
                values[n + h] <= ((1 << h) - 1) * values[n]
                for n in range(cutoff + 1)
            ),
        )

    print("    generating functions and geometric tails certified for B=1..8")


def bounded_depth_prefix(seed: int, B: int, max_steps: int = 256) -> list[int]:
    x = seed
    seen: set[int] = set()
    prefix: list[int] = []
    for _ in range(max_steps):
        if x in seen or v2(x + 1) > B:
            break
        seen.add(x)
        prefix.append(x)
        x = syracuse(x)
    return prefix


def check_orbit_prefixes(checker: Checker) -> None:
    for B in range(1, 6):
        # j never exceeds about 30 in this scan, but allocate generously.
        values = f_values(B, 80)
        cap_ok = True
        mass_ok = True
        longest = 0
        for seed in range(1, 1 << 14, 2):
            prefix = bounded_depth_prefix(seed, B)
            longest = max(longest, len(prefix))
            occupancy = Counter(x.bit_length() - 1 for x in prefix)
            cap_ok = cap_ok and all(
                count <= values[j + 1] for j, count in occupancy.items()
            )
            mass = sum((Fraction(1, x) for x in prefix), Fraction(0))
            mass_ok = mass < 2 ** (B + 3) - 6
            if not (cap_ok and mass_ok):
                break
        checker.check(
            f"B={B}: all odd seeds <2^14 obey caps on maximal tested prefixes",
            cap_ok and mass_ok,
        )
        print(f"    B={B}: longest bounded-depth distinct prefix={longest}")


def check_depth_one(checker: Checker) -> None:
    exact_factorization = True
    strict_descent = True
    for k in range(1, 1 << 16):
        x = 4 * k + 1
        exact_factorization = exact_factorization and 3 * x + 1 == 4 * (3 * k + 1)
        strict_descent = strict_descent and syracuse(x) <= 3 * k + 1 < x
    checker.check(
        "depth-one algebra 3(4k+1)+1=4(3k+1), 1<=k<2^16",
        exact_factorization,
    )
    checker.check(
        "depth-one next odd point is strictly smaller, 1<=k<2^16",
        strict_descent,
    )
    checker.check(
        "equality endpoint x=1 is the odd fixed point",
        syracuse(1) == 1 and v2(1 + 1) == 1,
    )


def main() -> None:
    evidence_parser(
        "Verify L542's exact (B+1)-bonacci convention, generating-function "
        "mass identity and tail, small bounded-depth orbit prefixes, and "
        "uniform-depth-one descent."
    ).parse_args()
    checker = Checker()
    started = time.monotonic()

    check_word_counts(checker)
    check_generating_functions(checker)
    check_orbit_prefixes(checker)
    check_depth_one(checker)

    print(f"L542 exact checks completed in {time.monotonic() - started:.3f}s")
    sys.exit(checker.finish())


if __name__ == "__main__":
    main()
