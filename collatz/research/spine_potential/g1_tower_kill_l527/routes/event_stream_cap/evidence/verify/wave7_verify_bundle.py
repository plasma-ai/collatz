#!/usr/bin/env python3
"""Closed-form disjoint counterexample leg for the BUNDLE package.

The frozen author drivers enumerate positive seeds with the five-row state
machine and recompute pins by Euclidean division.  This verifier instead solves
two boundary objects in closed form: the one-step seed n=2 and the infinite
all-ones word.  No author transition routine or orbit enumeration is reused.
"""

from __future__ import annotations

import argparse


def all_ones_closed(depth: int) -> tuple[int, int, int, int, int]:
    """Return (O,C,M,q,h) for the word 1^depth from closed formulas."""
    ones = depth
    carry = 3**depth - 2**depth
    modulus = 3**depth
    augmented = carry + 2**depth
    # A=M exactly, so canonical q=0 and h=1.
    q = 0
    h = augmented // modulus
    return ones, carry, modulus, q, h


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth", type=int, default=24)
    parser.add_argument("--accept-lock-as-positive", action="store_true")
    args = parser.parse_args()
    if not (2 <= args.depth <= 200):
        parser.error("--depth must lie in [2,200]")

    failures = 0

    # Boundary counterexample to the strict inequality used in SUPPLY-ZERO's
    # proof.  For n=2 at N=1: x_1=1, M_1=1, q_1=0, h_1=2, k_1=2.
    n = 2
    N = 1
    M = 1
    q = 0
    h = 2
    k = (n + h) // (1 << N)
    if (n + h) != (1 << N) * k or k != 2:
        failures += 1
    strict_rhs_num = n + (1 << N)  # RHS n/2^N+1, stored over 2^N
    strict_claim = k * (1 << N) < strict_rhs_num
    equality_holds = k * (1 << N) == strict_rhs_num
    if strict_claim or not equality_holds:
        failures += 1
    print(
        "SUPPLY_BOUNDARY seed=2,N=1 h=2=2^N k=2 "
        "and k=n/2^N+1 (strict displayed inequality is false)"
    )

    # Closed form for w=1^infinity.  C_N=3^N-2^N, A_N=M_N, hence q_N=0
    # and h_N=+1 for every N.  The parity lock (q even at every odd letter)
    # holds forever, but nu=-1, not a positive integer.
    residues: list[int] = []
    for depth in range(1, args.depth + 1):
        ones, carry, modulus, q, h = all_ones_closed(depth)
        if carry != 3**ones - 2**depth or q != 0 or h != 1:
            failures += 1
        mod2 = 1 << depth
        nu_residue = (-carry * pow(modulus, -1, mod2)) % mod2
        residues.append(nu_residue)
        if nu_residue != mod2 - 1:
            failures += 1
    lock_holds = all_ones_closed(args.depth)[3] % 2 == 0
    if not lock_holds:
        failures += 1
    print(
        f"ALL_ONES_CLOSED depth=1..{args.depth} q=0 h=+1 "
        f"nu_tail_residues={residues[-5:]} (= -1 in Z_2)"
    )
    print(
        "PARITY_LOCK holds at every odd letter, but the word's unique seed is "
        "-1; eventual lock is not equivalent to positive realization without "
        "the missing eventual-negative-h condition"
    )

    if args.accept_lock_as_positive:
        if lock_holds and residues[-1] == (1 << args.depth) - 1:
            print("EXPECTED_LOCK_SIGN_FAIL lock admits the negative seed -1")
            return 1
        return 0

    print("BUNDLE_REFUTATION_PASS" if failures == 0 else "BUNDLE_REFUTATION_FAIL")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
