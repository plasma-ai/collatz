#!/usr/bin/env python3
"""Independent exact checks for Lemma P1 and its splitting interpretation.

The finite-field splitting check uses an explicit sieve and brute root counts
for x^ell - 3 over F_p.  It therefore does not share the author's
multiplicative-order/factorization route.  Empirical densities are printed as
exact fractions; they are evidence about the bounded sample, not a proof of
Chebotarev.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from typing import Optional


P1_INSTANCES = (
    # p, ell^e, Delta, S
    (1_971_023, 19, 25, 38),
    (458_651, 5, 19, 30),
    (59_783_440_459, 7, 23, 35),
)
SPLITTING_EXPONENTS = (5, 7, 11, 19)  # 11 is fresh relative to the page gate.


def sieve(limit: int) -> list[int]:
    flags = bytearray(b"\x01") * (limit + 1)
    if limit >= 0:
        flags[0] = 0
    if limit >= 1:
        flags[1] = 0
    p = 2
    while p * p <= limit:
        if flags[p]:
            start = p * p
            flags[start : limit + 1 : p] = b"\x00" * (
                (limit - start) // p + 1
            )
        p += 1
    return [i for i, flag in enumerate(flags) if flag]


def p1_instances(mutate: bool) -> None:
    for index, (p, m, delta, S) in enumerate(P1_INSTANCES):
        assert S % m == 0, (p, "m does not divide S")
        # All recorded m are prime, so gcd(delta,m)=1 is delta % m != 0.
        assert delta % m != 0, (p, "m divides Delta")
        assert (p - 1) % m == 0, (p, "p is not 1 mod m")
        assert (pow(3, delta, p) - pow(2, S, p)) % p == 0, (
            p,
            "p does not divide 3^Delta-2^S",
        )
        residue = pow(3, (p - 1) // m, p)
        expected = 2 if mutate and index == 0 else 1
        assert residue == expected, (
            f"P1 p={p}, m={m}: residue={residue}, expected={expected}"
        )
        print(
            f"PASS P1 raw instance p={p} m={m} Delta={delta} S={S}: "
            f"3^((p-1)/m) mod p = {residue}"
        )


def splitting_census(primes: list[int], ell: int) -> tuple[int, int, int]:
    eligible = [p for p in primes if p not in (3, ell)]
    in_progression = 0
    split = 0
    for p in eligible:
        congruent = (p - 1) % ell == 0
        if congruent:
            in_progression += 1
        residue_test = congruent and pow(3, (p - 1) // ell, p) == 1

        # Completely independent finite-field primitive: count every root of
        # x^ell - 3.  For p == 1 mod ell the count must be either 0 or ell.
        root_count = 0
        if congruent:
            root_count = sum(pow(x, ell, p) == 3 for x in range(p))
            assert root_count in (0, ell), (ell, p, root_count)
        polynomial_splits = congruent and root_count == ell
        assert residue_test == polynomial_splits, (
            ell,
            p,
            residue_test,
            root_count,
        )
        if polynomial_splits:
            split += 1
    return len(eligible), in_progression, split


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime-bound", type=int, required=True)
    parser.add_argument("--mutate-p1", action="store_true")
    args = parser.parse_args(argv)
    if not 100 <= args.prime_bound <= 100_000:
        parser.error("--prime-bound must lie in [100,100000]")
    try:
        p1_instances(args.mutate_p1)
        primes = sieve(args.prime_bound)
        for ell in SPLITTING_EXPONENTS:
            total, progression, split = splitting_census(primes, ell)
            observed_all = Fraction(split, total)
            chebotarev = Fraction(1, ell * (ell - 1))
            observed_progression = Fraction(split, progression)
            conditional_target = Fraction(1, ell)
            print(
                f"PASS split criterion ell={ell}, primes<={args.prime_bound}: "
                f"unramified={total} progression={progression} split={split}; "
                f"observed_all={observed_all}, Chebotarev_target={chebotarev}; "
                f"observed_given_progression={observed_progression}, "
                f"conditional_target={conditional_target}"
            )
        print(
            "PASS method split: Eratosthenes sieve + exhaustive roots of "
            "x^ell-3 over each finite field; all ratios exact Fractions"
        )
        return 0
    except AssertionError as exc:
        print(f"FAIL independent P1/splitting tooth: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
