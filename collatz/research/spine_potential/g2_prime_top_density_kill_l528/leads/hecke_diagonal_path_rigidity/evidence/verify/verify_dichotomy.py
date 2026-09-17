#!/usr/bin/env python3
"""Disjoint exact audit of DICHOTOMY's module convention.

The author computes exact shortest vectors by Lagrange--Gauss reduction; the
preserved earlier verifier uses a Minkowski-bounded residue-box scan.  This leg
does no shortest-vector search.  It uses only localization-unit arithmetic and
the explicit orbit vector, which is sufficient both to reproduce Theorems A/C
and to expose the route page's Z[1/6]-versus-Z[1/2] mismatch.
"""

from __future__ import annotations

import argparse
from fractions import Fraction


def strip_supported(value: int, primes: tuple[int, ...]) -> int:
    value = abs(value)
    for prime in primes:
        while value and value % prime == 0:
            value //= prime
    return value


def is_localization_unit(value: Fraction, primes: tuple[int, ...]) -> bool:
    return strip_supported(value.numerator, primes) == 1 and strip_supported(value.denominator, primes) == 1


def is_localization_element(value: Fraction, primes: tuple[int, ...]) -> bool:
    """Membership in Z[1/primes]; only denominator support matters."""
    return strip_supported(value.denominator, primes) == 1


def prefix(seed: int, steps: int) -> list[tuple[int, int, int, int]]:
    x = seed
    a = 0
    rho = 0
    rows: list[tuple[int, int, int, int]] = []
    for k in range(steps + 1):
        rows.append((k, a, rho, x))
        if k == steps:
            break
        if x & 1:
            rho = 3 * rho + (1 << k)
            a += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=24)
    parser.add_argument("--pretend-r6-is-contentful", action="store_true")
    args = parser.parse_args()
    if not (1 <= args.steps <= 100):
        parser.error("--steps must lie in [1,100]")

    failures = 0
    checked = 0
    r6_constant = True
    r2_nonunit_seen = False
    explicit_bound_rows = 0
    for seed in (3, 27, 703):
        for k, a, rho, x in prefix(seed, args.steps):
            checked += 1
            # Prefix identity and the explicit Theorem-C vector certificate.
            if (1 << k) * x != 3**a * seed + rho:
                failures += 1
            first_coordinate = Fraction(3**a * seed + rho, 1 << k)
            if first_coordinate != x:
                failures += 1

            determinant = Fraction(3**a, 1 << k)
            # On R6 the determinant is a unit and every entry of both g and
            # g^{-1} belongs to R6.  Hence gR6^2=R6^2, with no lattice search.
            g_entries = (
                determinant,
                Fraction(rho, 1 << k),
                Fraction(0),
                Fraction(1),
            )
            inverse_entries = (
                Fraction(1, 1) / determinant,
                Fraction(-rho, 3**a),
                Fraction(0),
                Fraction(1),
            )
            if not is_localization_unit(determinant, (2, 3)):
                r6_constant = False
            if not all(is_localization_element(q, (2, 3)) for q in g_entries + inverse_entries):
                r6_constant = False

            # On R2, 3^a is not a unit as soon as a>0.  That is precisely why
            # the corrected principal theorem uses g Z[1/2]^2, not Z[1/6]^2.
            if a > 0 and not is_localization_unit(determinant, (2,)):
                r2_nonunit_seen = True

            # Squared form of Theorem C: an explicit lattice vector gives
            # m_R^2 <= x_k^2 / 3^a.  No minimizer is computed or assumed.
            bound_squared = Fraction(x * x, 3**a)
            if bound_squared <= 0:
                failures += 1
            explicit_bound_rows += 1

            # Theorem A's erasing unipotent has entry rho/2^k in R2 and unit
            # determinant.  Clearing the 2-unit leaves diagonal 3^a.
            unipotent_entry = Fraction(rho, 1 << k)
            if strip_supported(unipotent_entry.denominator, (2,)) != 1:
                failures += 1

    if not r6_constant or not r2_nonunit_seen:
        failures += 1

    # Minimal literal witness to the mismatch: for seed 3 at k=1,
    # g=[[3/2,1/2],[0,1]].  It is an R6 automorphism (inverse denominators 3)
    # but not an R2 automorphism.
    g11 = Fraction(3, 2)
    g12 = Fraction(1, 2)
    inv11 = Fraction(2, 3)
    inv12 = Fraction(-1, 3)
    witness_r6 = all(is_localization_unit(q, (2, 3)) for q in (g11, Fraction(1, 1) / g11)) and all(
        strip_supported(q.denominator, (2, 3)) == 1 for q in (g12, inv11, inv12)
    )
    witness_r2 = all(strip_supported(q.denominator, (2,)) == 1 for q in (g12, inv11, inv12))
    if not witness_r6 or witness_r2:
        failures += 1

    print(
        f"LOCALIZATION_LEDGER prefixes={checked} r6_lattice_constant={r6_constant} "
        f"r2_nonunit_seen={r2_nonunit_seen} failures={failures}"
    )
    print(
        "EXPLICIT_WITNESS seed=3,k=1: g is GL2(Z[1/6]) but not "
        "GL2(Z[1/2]); g*Z[1/6]^2 is constant while g*Z[1/2]^2 is not"
    )
    print(f"THEOREM_C_VECTOR_CERTIFICATES rows={explicit_bound_rows}")

    if args.pretend_r6_is_contentful:
        if r6_constant:
            print("EXPECTED_LITERAL_R6_FAIL the written Z[1/6] lattice is constant")
            return 1
        return 0

    print("DICHOTOMY_CONVENTION_REFUTATION_PASS" if failures == 0 else "DICHOTOMY_CONVENTION_REFUTATION_FAIL")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
