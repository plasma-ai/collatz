#!/usr/bin/env python3
"""Independent exact-arithmetic reproduction leg for frozen claim L611.

This verifier deliberately does not import or execute the author's evidence
driver.  It reconstructs the ESS exponent by prime-factor arithmetic, proves
the rank of the W=1 S-unit tuple group by fraction-free elimination, and
generates the standing saturation hops by a closed-form anchor jump rather
than by walking shortcut-T orbits.

The computation checks the import/specialization seam.  It does not prove the
published ESS or Evertse--Gyory theorems.
"""

# Keeper copy of the pooled docket harness leg (verify_l611.py, freeze pin
# 837cce4d), adopted onto this card as evidence/verify/main.py. The leg is
# self-contained (no repository paths, standard library only), runs from this
# directory with python3, and needed no adaptation beyond this note; the
# checks themselves are unedited.

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from math import prod


EXPECTED_LOG_B = {
    1: 793_437_161_472,
    2: 86_093_442_000_000_000_000_000,
    3: 98_022_344_406_257_600_133_435_742_733_991_936,
    4: 595_156_957_869_992_413_006_407_429_985_415_319_034_622_115_840,
}
SATURATION_EXPONENTS = (64, 257, 1024, 2000)
SATURATION_OFFSETS = (1, 3, 5)


@dataclass
class Recorder:
    checks: list[tuple[str, bool, str]]

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        self.checks.append((name, bool(condition), detail))
        suffix = f"  {detail}" if detail else ""
        print(f"{'PASS' if condition else 'FAIL'}  {name}{suffix}")


def factor_integer(value: int) -> dict[int, int]:
    """Return the exact prime factorization by bounded trial division."""
    if value < 1:
        raise ValueError("factor_integer expects a positive integer")
    factors: dict[int, int] = {}
    divisor = 2
    remainder = value
    while divisor * divisor <= remainder:
        while remainder % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            remainder //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if remainder > 1:
        factors[remainder] = factors.get(remainder, 0) + 1
    return factors


def merge_factorizations(*parts: dict[int, int]) -> dict[int, int]:
    merged: dict[int, int] = {}
    for part in parts:
        for prime, exponent in part.items():
            merged[prime] = merged.get(prime, 0) + exponent
    return merged


def scale_factorization(
    factors: dict[int, int], multiplier: int
) -> dict[int, int]:
    return {prime: exponent * multiplier for prime, exponent in factors.items()}


def product_tree(values: list[int]) -> int:
    """Multiply through a balanced product tree, not a single power call."""
    if not values:
        return 1
    layer = values
    while len(layer) > 1:
        layer = [
            prod(layer[index : index + 2])
            for index in range(0, len(layer), 2)
        ]
    return layer[0]


def integer_from_factorization(factors: dict[int, int]) -> int:
    prime_powers: list[int] = []
    for prime, exponent in sorted(factors.items()):
        value = 1
        for _ in range(exponent):
            value *= prime
        prime_powers.append(value)
    return product_tree(prime_powers)


def ess_log_bound_by_factors(n: int, rank: int) -> tuple[int, dict[int, int]]:
    base_factors = factor_integer(6 * n)
    power_factors = scale_factorization(base_factors, 3 * n)
    factors = merge_factorizations(power_factors, factor_integer(rank + 1))
    return integer_from_factorization(factors), factors


def fraction_free_rank(matrix: list[list[int]]) -> int:
    """Compute rank over Q by exact integer row elimination."""
    if not matrix:
        return 0
    rows = [row[:] for row in matrix]
    row_count = len(rows)
    column_count = len(rows[0])
    pivot_row = 0
    for column in range(column_count):
        pivot = next(
            (index for index in range(pivot_row, row_count)
             if rows[index][column] != 0),
            None,
        )
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        pivot_value = rows[pivot_row][column]
        for index in range(row_count):
            if index == pivot_row or rows[index][column] == 0:
                continue
            multiplier = rows[index][column]
            rows[index] = [
                pivot_value * entry - multiplier * pivot_entry
                for entry, pivot_entry in zip(rows[index], rows[pivot_row])
            ]
        pivot_row += 1
        if pivot_row == row_count:
            break
    return pivot_row


def v2(value: int) -> int:
    if value <= 0:
        raise ValueError("v2 expects a positive integer")
    return (value & -value).bit_length() - 1


@dataclass(frozen=True)
class Hop:
    source: int
    d: int
    m: int
    g: int
    d_next: int
    m_next: int


def closed_form_anchor_hop(source: int) -> Hop:
    """Generate one anchor hop without advancing the shortcut map."""
    if source <= 0 or source % 2 == 0:
        raise ValueError("source must be a positive odd anchor")
    d = v2(source + 1)
    m = (source + 1) >> d
    run_end = 3**d * m - 1
    g = v2(run_end)
    next_anchor = run_end >> g
    d_next = v2(next_anchor + 1)
    m_next = (next_anchor + 1) >> d_next
    return Hop(source, d, m, g, d_next, m_next)


def weighted_terms(hop: Hop, carry_sign: int) -> list[Fraction]:
    denominator = hop.m * 3**hop.d
    return [
        Fraction(hop.m_next * 2 ** (hop.d_next + hop.g), denominator),
        Fraction(1, denominator),
        Fraction(carry_sign * 2**hop.g, denominator),
    ]


def no_nonempty_zero_subsum(terms: list[Fraction]) -> bool:
    for mask in range(1, 1 << len(terms)):
        subtotal = sum(
            (term for index, term in enumerate(terms) if mask >> index & 1),
            Fraction(0),
        )
        if subtotal == 0:
            return False
    return True


def valuation_of_fraction(value: Fraction, prime: int) -> int:
    numerator = abs(value.numerator)
    denominator = value.denominator
    result = 0
    while numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


def w1_generator_matrix() -> list[list[int]]:
    """Valuation vectors at (2,3) for the d, g, d' generators."""
    return [
        [0, -1, 0, -1, 0, -1],  # d: (3^-1, 3^-1, 3^-1)
        [1, 0, 0, 0, 1, 0],     # g: (2, 1, 2)
        [1, 0, 0, 0, 0, 0],     # d': (2, 1, 1)
    ]


def tuple_valuation_vector(hop: Hop) -> list[int]:
    variables = [
        Fraction(2 ** (hop.d_next + hop.g), 3**hop.d),
        Fraction(1, 3**hop.d),
        Fraction(2**hop.g, 3**hop.d),
    ]
    return [
        valuation_of_fraction(variable, prime)
        for variable in variables
        for prime in (2, 3)
    ]


def generated_valuation_vector(hop: Hop) -> list[int]:
    generators = w1_generator_matrix()
    coefficients = (hop.d, hop.g, hop.d_next)
    return [
        sum(coefficient * generator[column]
            for coefficient, generator in zip(coefficients, generators))
        for column in range(len(generators[0]))
    ]


def run(args: argparse.Namespace) -> int:
    recorder = Recorder([])
    mutation = args.mutation
    advertised_min_n = 3 if mutation == "n-ge-3" else 1
    advertised_rank_shift = -1 if mutation == "rank-two" else 0
    carry_sign = 1 if mutation == "carry-sign" else -1

    selected_exponents = tuple(
        exponent for exponent in SATURATION_EXPONENTS
        if exponent <= args.saturation_max_n
    )
    recorder.check(
        "boundary_inventory_nonempty",
        bool(selected_exponents),
        f"N={selected_exponents}, offsets={SATURATION_OFFSETS}",
    )

    constant_rows: list[str] = []
    constants_ok = True
    factorizations_ok = True
    for w in range(1, args.max_factor_w + 1):
        n = 2 * w + 1
        advertised_rank = n + advertised_rank_shift
        exponent, factors = ess_log_bound_by_factors(n, advertised_rank)
        expected = EXPECTED_LOG_B[w]
        constants_ok &= exponent == expected
        factorizations_ok &= (
            integer_from_factorization(factors) == exponent
            and factor_integer(exponent) == factors
        )
        constant_rows.append(
            f"W={w}:n={n}:rank={advertised_rank}:log_B={exponent}"
        )
    recorder.check(
        "factor_synthesized_BW_displays",
        constants_ok,
        "; ".join(constant_rows),
    )
    recorder.check(
        "prime_factor_round_trip",
        factorizations_ok,
        "all factor maps reconstruct and refactor exactly",
    )

    b1, b1_factors = ess_log_bound_by_factors(
        3, 3 + advertised_rank_shift
    )
    recorder.check(
        "B1_equals_4_times_18_to_9",
        b1 == 4 * 18**9 == EXPECTED_LOG_B[1],
        f"log_B1={b1}, factors={b1_factors}",
    )

    domain_probes = (1, 2, 3)
    recorder.check(
        "ESS_domain_includes_n_1_and_n_2",
        all(n >= advertised_min_n for n in domain_probes),
        f"advertised_min_n={advertised_min_n}, probes={domain_probes}",
    )

    generator_rank = fraction_free_rank(w1_generator_matrix())
    advertised_rank = 3 + advertised_rank_shift
    recorder.check(
        "W1_group_rank_within_advertised_bound",
        generator_rank <= advertised_rank,
        f"matrix_rank={generator_rank}, advertised_rank={advertised_rank}",
    )

    hop_checks = 0
    hop_identity_ok = True
    nondegeneracy_ok = True
    group_generation_ok = True
    source_depth_rows: list[str] = []
    for exponent in selected_exponents:
        for offset in SATURATION_OFFSETS:
            source = 2**exponent - offset
            hop = closed_form_anchor_hop(source)
            hop_checks += 1
            identity = (
                hop.m_next * 2 ** (hop.d_next + hop.g)
                == hop.m * 3**hop.d + 2**hop.g - 1
            )
            terms = weighted_terms(hop, carry_sign)
            hop_identity_ok &= identity and sum(terms, Fraction(0)) == 1
            nondegeneracy_ok &= no_nonempty_zero_subsum(terms)
            group_generation_ok &= (
                tuple_valuation_vector(hop)
                == generated_valuation_vector(hop)
            )
            source_depth_rows.append(
                f"2^{exponent}-{offset}:d={hop.d}:g={hop.g}:"
                f"d_next={hop.d_next}"
            )
    recorder.check(
        "closed_form_saturation_hop_identity",
        hop_identity_ok,
        f"{hop_checks} hops; carry_sign={carry_sign}",
    )
    recorder.check(
        "saturation_solutions_nondegenerate",
        nondegeneracy_ok,
        f"{hop_checks} exact three-term subset scans",
    )
    recorder.check(
        "saturation_tuples_generated_by_rank3_group",
        group_generation_ok,
        "; ".join(source_depth_rows),
    )

    all_pass = all(passed for _, passed, _ in recorder.checks)
    print("arithmetic: Python int and fractions.Fraction only")
    print(
        "disjoint route: prime-factor synthesis + fraction-free matrix rank "
        "+ closed-form anchor jumps"
    )
    print(f"checks: {sum(passed for _, passed, _ in recorder.checks)}/"
          f"{len(recorder.checks)}")
    print(f"RESULT {'PASS' if all_pass else 'FAIL'}")
    return 0 if all_pass else 1


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--saturation-max-n",
        type=int,
        default=2000,
        help="include fixed saturation exponents no larger than this cap",
    )
    parser.add_argument(
        "--max-factor-w",
        type=int,
        choices=range(1, 5),
        default=4,
        help="largest W whose pinned numeric display is reconstructed",
    )
    parser.add_argument(
        "--mutation",
        choices=("none", "rank-two", "n-ge-3", "carry-sign"),
        default="none",
        help="named falsifying input; each non-none choice must make the leg red",
    )
    args = parser.parse_args()
    if args.saturation_max_n < min(SATURATION_EXPONENTS):
        parser.error("--saturation-max-n must be at least 64")
    return args


if __name__ == "__main__":
    raise SystemExit(run(parse_args()))
