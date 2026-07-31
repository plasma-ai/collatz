#!/usr/bin/env python3
"""Independent exact checks for the escape-time-complexity-floor lot.

The main primitive is reverse/dyadic: parity words are lifted directly to
their unique residue classes.  The frozen evidence instead scans forward
orbit prefixes from a seed range.  Separate combinatorial enumeration checks
the counting and Lemma-Q extremal steps without using any Collatz orbit.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations, product


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def bits_of(x: int, length: int) -> tuple[int, ...]:
    out: list[int] = []
    for _ in range(length):
        out.append(x & 1)
        x = shortcut(x)
    return tuple(out)


def cylinder_residue(bits: tuple[int, ...]) -> int:
    """Construct the unique residue modulo 2^len(bits) algebraically."""

    residue = 0
    odd_count = 0
    carry = 0
    for i, wanted in enumerate(bits):
        numerator = 3**odd_count * residue + carry
        assert numerator % (1 << i) == 0
        if ((numerator >> i) & 1) != wanted:
            residue += 1 << i
        numerator = 3**odd_count * residue + carry
        assert ((numerator >> i) & 1) == wanted
        if wanted:
            carry = 3 * carry + (1 << i)
            odd_count += 1
    return residue


def parity_bijection(max_length: int = 12) -> tuple[int, int]:
    checked = 0
    total_residues = 0
    for length in range(1, max_length + 1):
        residues: set[int] = set()
        for bits in product((0, 1), repeat=length):
            residue = cylinder_residue(bits)
            assert 0 <= residue < 1 << length
            assert bits_of(residue + (1 << length), length) == bits
            residues.add(residue)
            checked += 1
        assert len(residues) == 1 << length
        total_residues += len(residues)
    return checked, total_residues


def counting_occupancy(max_x: int = 128, max_n: int = 8) -> int:
    checks = 0
    for x_max in range(1, max_x + 1):
        for n in range(1, max_n + 1):
            modulus = 1 << n
            counts = [
                sum(1 for x in range(1, x_max + 1) if x % modulus == residue)
                for residue in range(modulus)
            ]
            assert max(counts) == -(-x_max // modulus)
            checks += 1
    return checks


def extremal_even_sets() -> tuple[int, int, Fraction, int]:
    """Brute-force every subset of {2,4,...,16} and compare with W_E."""

    universe = tuple(range(2, 18, 2))
    subset_checks = 0
    for count in range(len(universe) + 1):
        expected = Fraction(1)
        for r in range(1, count + 1):
            expected *= 1 + Fraction(1, 2 * r + 1)
        seen_max = Fraction(0)
        for chosen in combinations(universe, count):
            value = Fraction(1)
            for even_x in chosen:
                value *= 1 + Fraction(1, even_x + 1)
            seen_max = max(seen_max, value)
            assert value <= expected
            subset_checks += 1
        assert seen_max == expected

    bound_checks = 0
    w = Fraction(1)
    first_over_two = 0
    first_over_two_value = Fraction(0)
    for count in range(1, 257):
        w *= 1 + Fraction(1, 2 * count + 1)
        assert 3 * w * w >= 2 * count + 3
        assert w * w <= 2 * count + 1
        if not first_over_two and w > 2:
            first_over_two = count
            first_over_two_value = w
        bound_checks += 1
    assert first_over_two == 4
    assert first_over_two_value == Fraction(128, 63)
    return subset_checks, bound_checks, first_over_two_value, first_over_two


def run_budget(max_length: int = 12) -> tuple[int, int]:
    checks = 0
    equality = 0
    for length in range(1, max_length + 1):
        for bits in product((0, 1), repeat=length):
            ones = sum(bits)
            longest = 0
            run = 0
            for bit in bits:
                if bit:
                    run += 1
                    longest = max(longest, run)
                else:
                    run = 0
            if longest == 0:
                continue
            assert (longest + 1) * ones <= longest * (length + 1)
            checks += 1
            if (longest + 1) * ones == longest * (length + 1):
                equality += 1
    return checks, equality


def holds_kappa(seed: int, n: int, m: int) -> bool:
    return (seed + 1) * 3**m <= 2 ** (n + m)


def frozen_capped_kappa_algorithm(seed: int, n: int) -> int:
    """The frozen routine's loop, including its silent 4096 cap."""

    m = -1
    candidate = 0
    while holds_kappa(seed, n, candidate):
        m = candidate
        candidate += 1
        if candidate > 4096:
            break
    return m + 1


def exact_kappa_floor(seed: int, n: int) -> int:
    """1 + the largest admissible m, by exact exponential search."""

    low = 0
    high = 1
    while holds_kappa(seed, n, high):
        high *= 2
    while low + 1 < high:
        middle = (low + high) // 2
        if holds_kappa(seed, n, middle):
            low = middle
        else:
            high = middle
    assert holds_kappa(seed, n, low)
    assert not holds_kappa(seed, n, high)
    return low + 1


def repair_controls() -> tuple[int, int, int, int]:
    # Keep the actual fractional exponent: 4*(1 + (1/4)*2) = 6.
    cap_lhs = 2**6
    cap_rhs = 4**4
    assert cap_lhs == 64 < 256 == cap_rhs
    assert 2**2 == 2 + 2
    period = "10" + "110" * 3
    assert len(period) == 11 and period.count("1") == 7
    assert 3**7 == 2187 > 2048 == 2**11
    for length in range(1, 65):
        stream = period * (length // len(period) + 2)
        assert len({stream[i : i + length] for i in range(len(period))}) <= 11
    return cap_lhs, cap_rhs, 3**7, 2**11


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--require-q-le-2",
        action="store_true",
        help="red input: demand the false constant replacement Q<=2",
    )
    parser.add_argument(
        "--expect-capped-kappa-exact",
        action="store_true",
        help="red input: demand that the frozen silent-cap result be exact",
    )
    args = parser.parse_args()

    words, residues = parity_bijection()
    print(
        f"PARITY_BIJECTION lengths=1..12 words={words}"
        f" unique_residues={residues}"
    )

    occupancy = counting_occupancy()
    print(f"COUNTING_OCCUPANCY X=1..128 N=1..8 checks={occupancy}")

    subsets, bounds, q_witness, witness_e = extremal_even_sets()
    print(
        f"LEMMA_Q_EXTREMAL subsets={subsets} bound_checks={bounds}"
        f" first_Q_gt_2_E={witness_e}"
        f" first_Q_gt_2_num={q_witness.numerator}"
        f" first_Q_gt_2_den={q_witness.denominator}"
    )

    budget_checks, budget_equalities = run_budget()
    print(
        f"RUN_BUDGET lengths=1..12 checks={budget_checks}"
        f" equality_witnesses={budget_equalities}"
    )

    capped = frozen_capped_kappa_algorithm(2, 10000)
    exact = exact_kappa_floor(2, 10000)
    assert capped == 4097
    assert exact == 17093
    assert holds_kappa(2, 10000, capped)
    assert not holds_kappa(2, 10000, exact)
    print(
        "KAPPA_CAP_COUNTEREXAMPLE"
        f" seed=2 N=10000 frozen_return={capped} exact_floor={exact}"
        f" returned_candidate_still_admissible={int(holds_kappa(2, 10000, capped))}"
        f" first_inadmissible_m={exact}"
    )

    cap_lhs, cap_rhs, drift_lhs, drift_rhs = repair_controls()
    print(
        f"CAP_MEMBER_CONTROLS fourth_power_lhs={cap_lhs}"
        f" fourth_power_rhs={cap_rhs} strict_boundary=4=4"
        f" drift_lhs={drift_lhs} drift_rhs={drift_rhs}"
        " period_complexity_cap=11"
    )

    if args.require_q_le_2:
        print(
            "REJECTED_RED_INPUT requested=Q_le_2"
            f" witness_E={witness_e}"
            f" witness_num={q_witness.numerator}"
            f" witness_den={q_witness.denominator}"
        )
        return 1
    if args.expect_capped_kappa_exact:
        print(
            "REJECTED_RED_INPUT requested=frozen_kappa_exact"
            f" frozen_return={capped} exact_floor={exact}"
        )
        return 1

    print("LOT5_INDEPENDENT_CORE_PASS_ARTIFACT_CAP_REFUTED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
