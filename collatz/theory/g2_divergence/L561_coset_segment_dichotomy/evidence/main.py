#!/usr/bin/env python3
"""Deterministic exact-arithmetic checks for L561.

The quantified mathematics is proved in ``_proof.md``.  This program checks
finite shadows of every displayed clause:

* the full orders of 2 and 8, and equality of the complete cube image with
  ``<8>``;
* exact reduction of the coset to ``{4,5}`` modulo 9;
* minimum 4 and the singleton argmin over every checked full period;
* constancy of those checked minima as the conductor grows; and
* the exact positive carry and dyadic representative identity.

``--quick`` checks every full period for ``2 <= n <= 8`` and at most 61
deterministic duality positions per conductor.  Default full mode widens the
full-period grid through ``n = 12``, checks every duality position through
``n = 10``, and checks 61 evenly spaced positions for ``n = 11,12``.
All arithmetic is exact Python integer arithmetic.  There is no RNG and there
are no Python ``assert`` statements.
"""

from __future__ import annotations

import sys
import time
from collections.abc import Callable, Sequence
from functools import cache

from tools import Checker, evidence_parser


class Requirements:
    """Count substantive checks and raise on the first discrepancy."""

    def __init__(self) -> None:
        self.count = 0

    def require(self, condition: bool, message: object = "") -> None:
        """Record one check without depending on Python optimization flags."""

        if not condition:
            raise AssertionError(message)
        self.count += 1


CHECKS = Requirements()


def period(n: int) -> int:
    """Return the claimed order of 8 modulo ``3^n``."""

    if n < 2:
        raise ValueError(("outside L561 domain", n))
    return 2 * 3 ** (n - 2)


def least_positive(residue: int, modulus: int) -> int:
    """Return the least positive representative of a nonzero residue."""

    value = residue % modulus
    CHECKS.require(1 <= value < modulus, ("nonunit or zero residue", residue, modulus))
    return value


def m_value(n: int, k: int) -> int:
    """Compute ``M_n(k)`` by two exact routes."""

    modulus = 3**n
    claimed_period = period(n)
    inverse_free = (
        ((modulus + 1) // 2) * pow(8, (-k) % claimed_period, modulus) % modulus
    )
    inverse_route = pow(2, -1, modulus) * pow(8, -k, modulus) % modulus
    CHECKS.require(
        inverse_free == inverse_route,
        ("representative route disagreement", n, k, inverse_free, inverse_route),
    )
    value = least_positive(inverse_free, modulus)
    CHECKS.require(value % 3 != 0, ("nonunit representative", n, k, value))
    return value


@cache
def period_values(n: int) -> tuple[int, ...]:
    """Return every representative in the canonical period window."""

    return tuple(m_value(n, k) for k in range(period(n)))


def subgroup_eight(n: int) -> set[int]:
    """Enumerate ``<8>`` by one complete claimed period."""

    modulus = 3**n
    claimed_period = period(n)
    subgroup: set[int] = set()
    value = 1
    for _ in range(claimed_period):
        CHECKS.require(value not in subgroup, ("early subgroup repeat", n, value))
        subgroup.add(value)
        value = value * 8 % modulus
    CHECKS.require(value == 1, ("subgroup did not close", n, value))
    return subgroup


def check_group_structure(n_values: Sequence[int]) -> str:
    """Check clause (a), including the ``n=2`` prime-divisor boundary."""

    cube_inputs = 0
    for n in n_values:
        modulus = 3**n
        group_order = 2 * 3 ** (n - 1)
        claimed_period = period(n)

        CHECKS.require(pow(2, group_order, modulus) == 1, ("2 exponent", n))
        CHECKS.require(
            pow(2, group_order // 2, modulus) != 1,
            ("2 order missing factor 2", n),
        )
        CHECKS.require(
            pow(2, group_order // 3, modulus) != 1,
            ("2 order missing factor 3", n),
        )

        CHECKS.require(pow(8, claimed_period, modulus) == 1, ("8 exponent", n))
        CHECKS.require(
            pow(8, claimed_period // 2, modulus) != 1,
            ("8 order missing factor 2", n),
        )
        if claimed_period % 3 == 0:
            CHECKS.require(
                pow(8, claimed_period // 3, modulus) != 1,
                ("8 order missing factor 3", n),
            )
        else:
            CHECKS.require(
                n == 2 and claimed_period == 2,
                ("unexpected order boundary", n, claimed_period),
            )

        cubes = {pow(unit, 3, modulus) for unit in range(1, modulus) if unit % 3}
        subgroup = subgroup_eight(n)
        cube_inputs += group_order
        CHECKS.require(len(cubes) == claimed_period, ("cube image size", n, len(cubes)))
        CHECKS.require(
            cubes == subgroup,
            ("cube image differs from <8>", n, len(cubes), len(subgroup)),
        )
        CHECKS.require(
            group_order == 3 * len(subgroup),
            ("cube subgroup index", n, group_order, len(subgroup)),
        )

    return (
        f"n={n_values[0]}..{n_values[-1]}; "
        f"{cube_inputs} unit cubes exhausted; n=2 boundary checked separately"
    )


def check_mod_nine(n_values: Sequence[int]) -> str:
    """Check clause (b) on every point of every selected full period."""

    positions = 0
    for n in n_values:
        values = period_values(n)
        residues = {value % 9 for value in values}
        CHECKS.require(residues == {4, 5}, ("mod-9 coset image", n, residues))
        for k, value in enumerate(values):
            CHECKS.require(value % 9 in {4, 5}, ("mod-9 localization", n, k, value))
            positions += 1
    return f"n={n_values[0]}..{n_values[-1]}; {positions} full-period positions"


def check_unique_minimum(n_values: Sequence[int]) -> str:
    """Check clause (c) on every selected complete period."""

    positions = 0
    for n in n_values:
        values = period_values(n)
        claimed_period = period(n)
        minimum = min(values)
        argmin = [k for k, value in enumerate(values) if value == minimum]
        CHECKS.require(minimum == 4, ("full-period minimum", n, minimum))
        CHECKS.require(argmin == [claimed_period - 1], ("unique argmin", n, argmin))
        CHECKS.require(values[claimed_period - 1] == 4, ("attainment", n))
        positions += claimed_period
    return f"n={n_values[0]}..{n_values[-1]}; {positions} full-period positions"


def check_constant_floor(n_values: Sequence[int]) -> str:
    """Check clause (d)'s finite shadow on the selected conductor grid."""

    minima = [min(period_values(n)) for n in n_values]
    CHECKS.require(set(minima) == {4}, ("nonconstant checked minima", minima))
    CHECKS.require(len(minima) == len(n_values), ("conductor coverage", minima))
    return f"n={n_values[0]}..{n_values[-1]}; checked minima={minima}"


def evenly_spaced_indices(length: int, cap: int = 61) -> tuple[int, ...]:
    """Return every index or ``cap`` deterministic indices including endpoints."""

    if length < 1 or cap < 2:
        raise ValueError(("invalid deterministic sample shape", length, cap))
    if length <= cap:
        return tuple(range(length))
    indices = tuple(index * (length - 1) // (cap - 1) for index in range(cap))
    CHECKS.require(len(indices) == cap, ("sample count", length, len(indices)))
    CHECKS.require(
        len(set(indices)) == cap, ("duplicate sample index", length, indices)
    )
    CHECKS.require(
        indices[0] == 0 and indices[-1] == length - 1, ("sample endpoints", length)
    )
    return indices


def duality_indices(n: int, quick: bool) -> tuple[int, ...]:
    """Return the declared deterministic duality grid for one conductor."""

    claimed_period = period(n)
    if not quick and n <= 10:
        return tuple(range(claimed_period))
    return evenly_spaced_indices(claimed_period)


def check_duality(n_values: Sequence[int], quick: bool) -> str:
    """Check clause (e), including the ordinary integer sign-site."""

    tested = 0
    for n in n_values:
        modulus_three = 3**n
        values = period_values(n)
        for k in duality_indices(n, quick):
            exponent = 3 * k + 1
            modulus_two = 1 << exponent
            representative = values[k]

            carry_numerator = modulus_two * representative - 1
            CHECKS.require(carry_numerator > 0, ("nonpositive carry", n, k))
            CHECKS.require(
                carry_numerator % modulus_three == 0,
                ("triadic divisibility", n, k, carry_numerator % modulus_three),
            )
            carry = carry_numerator // modulus_three
            CHECKS.require(
                modulus_two * representative == 1 + modulus_three * carry,
                ("ordinary carry equality", n, k),
            )
            CHECKS.require(0 < carry < modulus_two, ("carry range", n, k, carry))

            dyadic_inverse = pow(3**n, -1, modulus_two)
            expected = least_positive(-dyadic_inverse, modulus_two)
            CHECKS.require(
                carry == expected, ("dyadic representative", n, k, carry, expected)
            )
            CHECKS.require(
                modulus_three * carry % modulus_two == (-1) % modulus_two,
                ("dyadic congruence", n, k),
            )

            numerator = 1 + modulus_three * carry
            CHECKS.require(
                numerator % modulus_two == 0,
                ("displayed quotient divisibility", n, k),
            )
            CHECKS.require(
                numerator // modulus_two == representative,
                ("displayed quotient", n, k),
            )
            tested += 1

    expected_count = 263 if quick else 19804
    CHECKS.require(
        tested == expected_count, ("duality grid count", tested, expected_count)
    )
    return (
        f"n={n_values[0]}..{n_values[-1]}; {tested} duality positions; "
        f"{'at most 61 per conductor' if quick else 'all through n=10, then 61 each'}"
    )


def record(checker: Checker, name: str, function: Callable[[], str]) -> None:
    """Run one clause leg and report its verdict through ``Checker``."""

    try:
        detail = function()
    except AssertionError as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)
        print(f"    {detail}")


def main() -> None:
    """Run the selected bounded exact-arithmetic suite."""

    args = evidence_parser(__doc__).parse_args()
    n_values = tuple(range(2, 9 if args.quick else 13))
    started = time.monotonic()
    checker = Checker()

    record(
        checker, "(a) order and cube subgroup", lambda: check_group_structure(n_values)
    )
    record(checker, "(b) exact mod-9 localization", lambda: check_mod_nine(n_values))
    record(
        checker,
        "(c) unique full-period minimum",
        lambda: check_unique_minimum(n_values),
    )
    record(
        checker,
        "(d) constant full-period floor",
        lambda: check_constant_floor(n_values),
    )
    record(
        checker,
        "(e) exact positive carry duality",
        lambda: check_duality(n_values, args.quick),
    )

    elapsed = time.monotonic() - started
    mode = "quick" if args.quick else "full"
    print(
        f"L561 finite checks completed in {elapsed:.3f}s; "
        f"{CHECKS.count} substantive checks; mode={mode}"
    )
    sys.exit(checker.finish())


if __name__ == "__main__":
    main()
