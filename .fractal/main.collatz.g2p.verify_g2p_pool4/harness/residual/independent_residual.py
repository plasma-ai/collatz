#!/usr/bin/env python3
"""Disjoint exact-arithmetic audit of the post-FLOOR residual lead.

The author legs advance a short list of seeds by the shortcut map.  This
program instead:

* checks the two logical equivalences by exhaustive Boolean models;
* generates actual finite orbit segments *word first*, solving the unique
  parity-cylinder congruence and evaluating every state from a closed affine
  formula, never by a forward orbit iterator;
* searches the ghost tame boundary from large N downward using integer
  inequalities only (no logarithm or floating point);
* constructs exact sequence countermodels to the instrument-shape inference.

The finite cylinder enumeration is corroboration, not a proof of a universal
orbit statement.  The sequence countermodels and Boolean checks are finite
certificates of logical defects; their infinite-family proofs are stated in
the verification report and README.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import sys
from fractions import Fraction
from pathlib import Path


CARD = Path(
    "math/spine_potential/L528_g2_prime_top_density_kill/"
    "leads/post_floor_residual/_index.md"
)
CARD_SHA256 = "e3034996be515c346d58462755ff8308f20b8c99493e77ba97a465477ec77eea"

MUTATIONS = (
    "none",
    "drop_nt_ground",
    "drop_bound_factors",
    "erase_regrouping",
    "erase_sparse_occupancy",
    "erase_ghost_boundary",
    "package_unconditional",
)


def v2(n: int) -> int:
    """Two-adic valuation of a positive integer."""
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def verify_card(frozen_root: Path) -> tuple[bool, list[str]]:
    """Bind the run to the frozen statement bytes."""
    digest = hashlib.sha256((frozen_root / CARD).read_bytes()).hexdigest()
    return digest == CARD_SHA256, [f"card_sha256={digest}"]


def logical_equivalence(mutation: str) -> tuple[bool, list[str]]:
    """Exhaust the one-witness Boolean reduction behind PF-H2-minus."""
    failures: list[str] = []
    admissible = 0
    for div, h2, floor, nt in itertools.product((False, True), repeat=4):
        # L683 and L325(e) supply these two implications on divergent orbits.
        tier_one_ground = (not div or floor) and (not div or nt)
        if mutation == "drop_nt_ground":
            tier_one_ground = not div or floor
        if not tier_one_ground:
            continue
        admissible += 1
        l528_holds = not (div and h2)
        pf_h2_minus_holds = not (div and h2 and floor and nt)
        if l528_holds != pf_h2_minus_holds:
            failures.append(
                "countermodel "
                f"Div={div},H2={h2},F={floor},NT={nt}: "
                f"L528={l528_holds},PF={pf_h2_minus_holds}"
            )
    return not failures, [
        f"admissible_boolean_models={admissible}",
        *[f"FAIL: {item}" for item in failures[:4]],
    ]


def affine_prefixes(word: tuple[int, ...]) -> tuple[list[int], list[int]]:
    """Return a_j,b_j with 2^j x_j = a_j x_0 + b_j.

    The prescribed bit at position j is the parity of x_j.  For an odd bit,
    a,b become 3a,3b+2^j; for an even bit they are unchanged.
    """
    a_values = [1]
    b_values = [0]
    a = 1
    b = 0
    for j, bit in enumerate(word):
        if bit:
            a = 3 * a
            b = 3 * b + (1 << j)
        a_values.append(a)
        b_values.append(b)
    return a_values, b_values


def cylinder_residue(word: tuple[int, ...]) -> int:
    """Solve the terminal affine congruence modulo 2^len(word)."""
    a_values, b_values = affine_prefixes(word)
    modulus = 1 << len(word)
    return (-b_values[-1] * pow(a_values[-1], -1, modulus)) % modulus


def closed_segment(word: tuple[int, ...], representative: int) -> list[int]:
    """Evaluate a parity-cylinder representative without iterating T."""
    if not word:
        raise ValueError("word must be nonempty")
    modulus = 1 << len(word)
    residue = cylinder_residue(word)
    base = residue if residue else modulus
    x0 = base + representative * modulus
    a_values, b_values = affine_prefixes(word)
    values: list[int] = []
    for j in range(len(word) + 1):
        numerator = a_values[j] * x0 + b_values[j]
        denominator = 1 << j
        if numerator % denominator:
            raise ArithmeticError(("nonintegral affine row", word, x0, j))
        value = numerator // denominator
        if value <= 0:
            raise ArithmeticError(("nonpositive affine row", word, x0, j))
        values.append(value)
        if j < len(word) and value % 2 != word[j]:
            raise ArithmeticError(("wrong cylinder parity", word, x0, j))
    return values


def bound_reproduction(
    max_word_length: int, representatives: int, mutation: str
) -> tuple[bool, list[str]]:
    """Check the mantissa/clock display on word-first exact segments."""
    failures: list[str] = []
    checked = 0
    endpoint_identities = 0
    value_noncollapse_examples = 0
    first_value_example: str | None = None

    for length in range(1, max_word_length + 1):
        for word in itertools.product((0, 1), repeat=length):
            for representative in range(representatives):
                values = closed_segment(word, representative)
                x0 = values[0]
                x1 = values[-1]
                odd_count = sum(word)
                A = Fraction(3**odd_count, 1 << length)
                P = Fraction(1)
                for bit, value in zip(word, values):
                    if bit:
                        P *= 1 + Fraction(1, 3 * value)
                if Fraction(x1, x0) != A * P:
                    failures.append(
                        f"endpoint ledger mismatch word={word},x0={x0}"
                    )
                    continue
                endpoint_identities += 1

                d0 = v2(x0 + 1)
                d1 = v2(x1 + 1)
                V = max(d0, d1)
                m0 = (x0 + 1) >> d0
                m1 = (x1 + 1) >> d1
                ratio = Fraction(m1, m0)
                extra = 0 if mutation == "drop_bound_factors" else 1
                lower = Fraction(1, 1 << (V + extra)) * A
                upper = (1 << (V + extra)) * P * A
                if not (lower <= ratio <= upper):
                    failures.append(
                        "bound failure "
                        f"word={word},x0={x0},x1={x1},V={V},"
                        f"ratio={ratio},lower={lower},upper={upper}"
                    )
                checked += 1

            # A fixed word has one clock A but multiple representatives and
            # hence multiple absolute values and generally different P.
            if representatives >= 2:
                first = closed_segment(word, 0)
                second = closed_segment(word, 1)
                if first[0] != second[0]:
                    value_noncollapse_examples += 1
                    if first_value_example is None:
                        first_value_example = (
                            f"word={word}, x0={first[0]} vs {second[0]}"
                        )

    details = [
        f"word_first_segments={checked}",
        f"endpoint_product_identities={endpoint_identities}",
        f"same_clock_distinct_absolute_value_examples={value_noncollapse_examples}",
        f"first_absolute_value_example={first_value_example}",
    ]
    details.extend(f"FAIL: {item}" for item in failures[:5])
    return not failures, details


def instrument_countermodels(
    max_block_power: int, max_scale: int, mutation: str
) -> tuple[bool, list[str]]:
    """Certify exact countermodels to two asserted equivalences."""
    failures: list[str] = []

    # Regroup a_j=2^-j into blocks, placing each block's entire mass at its
    # right endpoint.  The total series is unchanged, while the endpoint
    # ratio c_j/a_j = 2^(block length)-1 is unbounded.
    ratios: list[int] = []
    for k in range(1, max_block_power + 1):
        block_length = 1 << (k - 1)
        ratio = 1 if mutation == "erase_regrouping" else (1 << block_length) - 1
        ratios.append(ratio)
    regrouping_witness = (
        len(ratios) >= 4
        and all(left < right for left, right in zip(ratios, ratios[1:]))
        and ratios[-1] > (1 << max_block_power)
    )
    if not regrouping_witness:
        failures.append(
            "nonlocal equal-mass regrouping did not exhibit unbounded "
            "pointwise c_j/a_j"
        )

    # At scale j, take n_j=ceil(2^j/j) cells.  Their mass is at least
    # n_j/2^(j+1) >= 1/(2j), but n_j/2^j -> 0.  The exact finite checks below
    # exercise the inequalities used by the analytic proof.
    sparse_ok = True
    ratios_scaled: list[Fraction] = []
    for j in range(1, max_scale + 1):
        n_j = 1 << j if mutation == "erase_sparse_occupancy" else (
            ((1 << j) + j - 1) // j
        )
        mass_floor = Fraction(n_j, 1 << (j + 1))
        density = Fraction(n_j, 1 << j)
        ratios_scaled.append(density)
        if mass_floor < Fraction(1, 2 * j):
            sparse_ok = False
        if mutation != "erase_sparse_occupancy" and density > (
            Fraction(1, j) + Fraction(1, 1 << j)
        ):
            sparse_ok = False
    if mutation == "erase_sparse_occupancy":
        sparse_ok = sparse_ok and ratios_scaled[-1] < Fraction(1, 4)
    else:
        sparse_ok = sparse_ok and ratios_scaled[-1] < Fraction(1, 4)
    if not sparse_ok:
        failures.append(
            "sparse divergent-mass occupancy witness was erased or violated"
        )

    details = [
        f"regrouping_block_powers={max_block_power}",
        f"largest_exact_endpoint_ratio_bits={ratios[-1].bit_length()}",
        f"sparse_scales={max_scale}",
        f"last_sparse_density={ratios_scaled[-1]}",
        "analytic_domination_countermodel: a_j=1/j, c_j=1/j^2 "
        "(c<=a; sum(a)=infinity; sum(c)<infinity)",
        "analytic_occupancy_countermodel: "
        "n_j=ceil(2^j/j), mass>=1/(2j), n_j/2^j->0",
    ]
    details.extend(f"FAIL: {item}" for item in failures[:4])
    return not failures, details


def ghost_boundary(max_width: int, mutation: str) -> tuple[bool, list[str]]:
    """Search each all-one tame boundary from the proven upper bound 2W."""
    failures: list[str] = []
    rows: dict[int, int | None] = {}
    start_width = 1 if mutation == "erase_ghost_boundary" else 0
    empty_width_zero_found = False
    for W in range(start_width, max_width + 1):
        last: int | None = None
        # Since 3^2>2^3, log_2(3)-1>1/2, so no tame N exceeds 2W.
        for N in range(2 * W, 0, -1):
            if 3**N <= (1 << (N + W)):
                last = N
                break
        rows[W] = last
        if W == 0 and last is None:
            empty_width_zero_found = True
        sentinel = 0 if last is None else last
        if not (3**sentinel <= (1 << (sentinel + W))):
            failures.append(f"lower ghost boundary failed at W={W}")
        if not (3 ** (sentinel + 1) > (1 << (sentinel + 1 + W))):
            failures.append(f"upper ghost boundary failed at W={W}")
    if not empty_width_zero_found:
        failures.append(
            "the W=0 tame set was not exposed as empty; the page's literal "
            "'last tame time = 0' boundary witness disappeared"
        )
    details = [
        f"reverse_widths={start_width}..{max_width}",
        f"last_tame_or_none={rows}",
        f"W0_empty={empty_width_zero_found}",
        "corrected_law=max(T_W union {0}); literal max(T_0) is undefined",
    ]
    details.extend(f"FAIL: {item}" for item in failures[:4])
    return not failures, details


def package_logic(mutation: str) -> tuple[bool, list[str]]:
    """Check the filing rule and exhibit why PACKAGE needs its dependency."""
    failures: list[str] = []
    countermodels: list[tuple[bool, bool, bool]] = []
    conditional_models = 0
    for base, extras, package in itertools.product((False, True), repeat=3):
        # base = Div and H2; extras = F and NT.
        if base and not extras:
            continue
        no_base = not base
        with_package_exclusion = not (base and extras and package)
        if with_package_exclusion and not no_base:
            countermodels.append((base, extras, package))
        if not base or package:
            conditional_models += 1
            if with_package_exclusion != no_base:
                failures.append(
                    "equivalence failed even with base=>PACKAGE: "
                    f"{base, extras, package}"
                )
    if mutation == "package_unconditional":
        if countermodels:
            failures.append(
                "mutant treats with-PACKAGE exclusion as unconditional; "
                f"countermodel={countermodels[0]}"
            )
    elif countermodels != [(True, True, False)]:
        failures.append(f"unexpected PACKAGE countermodels={countermodels}")
    return not failures, [
        f"countermodels_without_base_implies_package={countermodels}",
        f"models_with_base_implies_package={conditional_models}",
        *[f"FAIL: {item}" for item in failures[:4]],
    ]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", type=Path, required=True)
    parser.add_argument("--max-word-length", type=int, required=True)
    parser.add_argument("--representatives", type=int, required=True)
    parser.add_argument("--max-block-power", type=int, required=True)
    parser.add_argument("--max-scale", type=int, required=True)
    parser.add_argument("--max-width", type=int, required=True)
    parser.add_argument("--mutation", choices=MUTATIONS, required=True)
    args = parser.parse_args()
    if min(
        args.max_word_length,
        args.representatives,
        args.max_block_power,
        args.max_scale,
        args.max_width,
    ) < 1:
        parser.error("all enumeration bounds must be positive")

    checks = [
        ("frozen bytes", *verify_card(args.frozen_root)),
        ("PF-H2-minus Boolean equivalence", *logical_equivalence(args.mutation)),
        (
            "word-first mantissa bound",
            *bound_reproduction(
                args.max_word_length, args.representatives, args.mutation
            ),
        ),
        (
            "instrument-shape countermodels",
            *instrument_countermodels(
                args.max_block_power, args.max_scale, args.mutation
            ),
        ),
        ("ghost reverse boundary", *ghost_boundary(args.max_width, args.mutation)),
        ("PACKAGE filing logic", *package_logic(args.mutation)),
    ]

    failed = 0
    for name, ok, details in checks:
        print(("PASS " if ok else "FAIL ") + name)
        for detail in details:
            print(f"  {detail}")
        if not ok:
            failed += 1
    print()
    if failed:
        print(f"RESIDUAL_DISJOINT_FAIL failures={failed}")
        return 1
    print("RESIDUAL_DISJOINT_PASS")
    print(
        "REFUTATION_WITNESSES: instrument equivalences; "
        "ghost W=0 last-element boundary"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
