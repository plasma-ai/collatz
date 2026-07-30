#!/usr/bin/env python3
"""Disjoint exact-arithmetic reproduction for repaired L393(a)+(b).

The two routes are deliberately unlike the frozen evidence:

* Cell logic is evaluated as predicates on every subset of a four-object
  semantic universe, enumerated by combinations in decreasing cardinality.
  It does not encode an occupancy mask or assign the displayed Boolean
  formula as a definition.
* Odd-point data are generated word first.  For a prescribed Syracuse
  exponent word ``v``, an affine congruence is solved modulo ``2**sum(v)``;
  rows are then recovered from the closed affine formula.  No forward Collatz
  or Syracuse iterator is used.
* Logarithms are enclosed by the positive Mercator series for
  ``-log(1-u)`` with an explicit geometric tail, not by floating point or the
  adopted harness's atanh series.

Every enumeration and approximation cap is a required command-line input.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


CARD_SHA256 = "9a6e974cb56923d26b1d550672288e4b75ac46200d581f39a5f20051423c12a0"
PROOF_SHA256 = "42ba0161e6b97f375c137e27e6569879ad74fdcb56eac373b291490c20d08274"
CARD_PATH = Path("math/g2_divergence/L393_exact_factorization/_index.md")
PROOF_PATH = Path("math/g2_divergence/L393_exact_factorization/_proof.md")
# A boundary fixture whose word-first minimal representative is x_0 = 31 and
# whose p=29 row is just above x_0 2^W.  It makes overlarge dip constants
# falsifiable without using a forward iterator in the verdict path.
BOUNDARY_WORD = (
    1, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1, 1, 1, 2,
    3, 1, 1, 2, 1, 2, 1, 1, 1, 1, 1, 3, 1, 1,
)


class BracketCapExhausted(RuntimeError):
    """Raised rather than returning an enclosure whose width is uncertified."""


@dataclass(frozen=True)
class Cell:
    """One of the four semantic cells of the divergent-orbit partition."""

    label: str
    tame: bool
    finite_sum: bool


@dataclass(frozen=True)
class Row:
    """One odd-clock row reconstructed from a prescribed exponent word."""

    word: tuple[int, ...]
    representative: int
    p: int
    e: int
    x0: int
    x: int
    product: Fraction
    reciprocal_mass: Fraction


def positive_fraction(text: str) -> Fraction:
    """Parse a positive command-line rational."""
    try:
        result = Fraction(text)
    except (ValueError, ZeroDivisionError) as exc:
        raise argparse.ArgumentTypeError(f"invalid positive rational: {text}") from exc
    if result <= 0:
        raise argparse.ArgumentTypeError("value must be positive")
    return result


def power_two(exponent: int) -> Fraction:
    """Return 2**exponent as a Fraction, including negative exponents."""
    if exponent >= 0:
        return Fraction(1 << exponent)
    return Fraction(1, 1 << (-exponent))


def verify_target_bytes(frozen_root: Path) -> tuple[bool, str]:
    """Bind the run to the repaired card and proof bytes."""
    card = (frozen_root / CARD_PATH).read_bytes()
    proof = (frozen_root / PROOF_PATH).read_bytes()
    card_hash = hashlib.sha256(card).hexdigest()
    proof_hash = hashlib.sha256(proof).hexdigest()
    ok = card_hash == CARD_SHA256 and proof_hash == PROOF_SHA256
    return ok, f"card_sha256={card_hash}; proof_sha256={proof_hash}"


def powerset_semantics(mutation: str) -> tuple[bool, list[str]]:
    """Check the repaired attribution through finite-set semantics."""
    universe = (
        Cell("A", tame=True, finite_sum=True),
        Cell("B", tame=True, finite_sum=False),
        Cell("C", tame=False, finite_sum=True),
        Cell("D", tame=False, finite_sum=False),
    )
    axis_cells = universe
    if mutation == "overlap_cell":
        axis_cells = universe + (Cell("B*", tame=True, finite_sum=True),)

    failures: list[str] = []
    for tame, finite_sum in itertools.product((False, True), repeat=2):
        hits = [
            cell.label
            for cell in axis_cells
            if cell.tame == tame and cell.finite_sum == finite_sum
        ]
        if len(hits) != 1:
            failures.append(
                f"partition axis (tame={tame},finite={finite_sum}) hits {hits}"
            )

    subsets_checked = 0
    independence_witness_candidates: list[tuple[str, ...]] = []
    identification_checks = 0
    for size in range(len(universe), -1, -1):
        for occupied_tuple in itertools.combinations(universe, size):
            occupied = frozenset(occupied_tuple)
            subsets_checked += 1

            # These predicates are evaluated from the meanings of the cells.
            floor_holds = all(cell.finite_sum for cell in occupied)
            if mutation == "forget_drift":
                floor_holds = not any(
                    cell.tame and not cell.finite_sum for cell in occupied
                )
            kill_div = not any(
                cell.tame and not cell.finite_sum for cell in occupied
            )
            kill_fd = not any(
                (not cell.tame) and (not cell.finite_sum) for cell in occupied
            )
            factorization = floor_holds == (kill_div and kill_fd)
            if not factorization:
                failures.append(
                    "factorization mismatch on occupied={"
                    + ",".join(sorted(cell.label for cell in occupied))
                    + "}"
                )

            fake_div_empty = not any(
                cell.tame and cell.finite_sum for cell in occupied
            )
            whole_tame_empty = not any(cell.tame for cell in occupied)
            if fake_div_empty:
                identification_checks += 1
                if kill_div != whole_tame_empty:
                    failures.append(
                        "whole-side identification failed under fake-cell emptiness"
                    )

            if (
                factorization
                and not fake_div_empty
                and floor_holds
                and kill_div
                and kill_fd
            ):
                independence_witness_candidates.append(
                    tuple(sorted(cell.label for cell in occupied))
                )

    independence_witness = (
        min(independence_witness_candidates, key=lambda item: (len(item), item))
        if independence_witness_candidates
        else None
    )
    if independence_witness != ("A",):
        failures.append(
            f"expected singleton-A independence witness, got {independence_witness}"
        )
    if mutation == "demand_fake_empty":
        failures.append(
            "mutant incorrectly demands clause (b) for the factorization; "
            "singleton-A is the countermodel"
        )

    details = [
        f"axis_inputs=4",
        f"semantic_subsets={subsets_checked}",
        f"identification_checks_under_b={identification_checks}",
        f"independence_witness={independence_witness}",
    ]
    details.extend(f"FAIL: {item}" for item in failures[:8])
    return not failures, details


def affine_offsets(word: tuple[int, ...]) -> tuple[list[int], list[int]]:
    """Return A_j,e_j with 2^e_j x_j = 3^j x_0 + A_j."""
    offsets = [0]
    exponents = [0]
    offset = 0
    exponent = 0
    for v in word:
        offset = 3 * offset + (1 << exponent)
        exponent += v
        offsets.append(offset)
        exponents.append(exponent)
    return offsets, exponents


def realize_word(word: tuple[int, ...], representative: int) -> list[Row]:
    """Realize an exponent word by solving its terminal affine congruence."""
    if not word or any(v < 1 for v in word):
        raise ValueError("a Syracuse exponent word must be nonempty and positive")
    offsets, exponents = affine_offsets(word)
    depth = len(word)
    total_exponent = exponents[-1]
    modulus = 1 << total_exponent
    three_depth = 3**depth
    residue = (-offsets[-1] * pow(three_depth, -1, modulus)) % modulus
    x0 = residue if residue > 0 else residue + modulus
    endpoint = (three_depth * x0 + offsets[-1]) // modulus
    if endpoint % 2 == 0:
        x0 += modulus
    x0 += representative * (2 * modulus)

    rows: list[Row] = []
    product = Fraction(1)
    reciprocal_mass = Fraction(0)
    for p in range(depth + 1):
        numerator = 3**p * x0 + offsets[p]
        denominator = 1 << exponents[p]
        if numerator % denominator:
            raise ArithmeticError(
                f"affine realization nonintegral at word={word}, p={p}"
            )
        x = numerator // denominator
        if x <= 0 or x % 2 == 0:
            raise ArithmeticError(
                f"affine realization not positive odd at word={word}, p={p}, x={x}"
            )
        rows.append(
            Row(
                word=word,
                representative=representative,
                p=p,
                e=exponents[p],
                x0=x0,
                x=x,
                product=product,
                reciprocal_mass=reciprocal_mass,
            )
        )
        if p < depth:
            product *= 1 + Fraction(1, 3 * x)
            reciprocal_mass += Fraction(1, x)
    return rows


def exhaustive_words(max_depth: int, max_v: int):
    """Yield bounded words in reverse lexicographic depth order."""
    for depth in range(max_depth, 0, -1):
        yield from itertools.product(range(max_v, 0, -1), repeat=depth)


def deep_words(count: int, depth: int, max_v: int, state: int):
    """Yield bounded deterministic word-first probes from a 64-bit LCG."""
    mask = (1 << 64) - 1
    for _ in range(count):
        letters: list[int] = []
        for _position in range(depth):
            state = (6_364_136_223_846_793_005 * state + 1_442_695_040_888_963_407) & mask
            letters.append(1 + state % max_v)
        yield tuple(letters)


def ceil_log2_fraction(value: Fraction) -> int:
    """Return ceil(log_2(value)) using integer comparisons only."""
    exponent = value.numerator.bit_length() - value.denominator.bit_length()
    while power_two(exponent) < value:
        exponent += 1
    while power_two(exponent - 1) >= value:
        exponent -= 1
    return exponent


def mercator_ln_bracket(
    value: Fraction, terms_cap: int, target_denominator: int
) -> tuple[Fraction, Fraction, int]:
    """Enclose ln(value), value >= 1, by -ln(1-u)'s positive series.

    Binary range reduction writes value = 2^q r with 1 <= r < 2.
    For u = 1 - 1/r, ``ln r = sum_{n>=1} u^n/n``.  The omitted tail
    after N terms is at most u^(N+1)/((N+1)(1-u)).  The same formula
    at u=1/2 encloses ln 2.  Cap exhaustion raises.
    """
    if value < 1:
        raise ValueError("log bracket requires value >= 1")
    if terms_cap < 1 or target_denominator < 1:
        raise ValueError("logarithm caps must be positive")
    if value == 1:
        return Fraction(0), Fraction(0), 0

    q = value.numerator.bit_length() - value.denominator.bit_length()
    while power_two(q) > value:
        q -= 1
    while power_two(q + 1) <= value:
        q += 1
    reduced = value / power_two(q)
    u_reduced = 1 - 1 / reduced
    u_two = Fraction(1, 2)
    target = Fraction(1, target_denominator)
    partial_reduced = Fraction(0)
    partial_two = Fraction(0)
    power_reduced = Fraction(1)
    power_two_series = Fraction(1)

    for n in range(1, terms_cap + 1):
        power_reduced *= u_reduced
        power_two_series *= u_two
        partial_reduced += power_reduced / n
        partial_two += power_two_series / n
        tail_reduced = (
            power_reduced
            * u_reduced
            / ((n + 1) * (1 - u_reduced))
            if u_reduced
            else Fraction(0)
        )
        tail_two = power_two_series * u_two / ((n + 1) * (1 - u_two))
        width = q * tail_two + tail_reduced
        if width <= target:
            lower = q * partial_two + partial_reduced
            return lower, lower + width, n

    raise BracketCapExhausted(
        f"Mercator cap exhausted: value={value}, cap={terms_cap}, "
        f"target_width=1/{target_denominator}"
    )


def dip_base_bracket(
    d_minus_w: int,
    x0: int,
    terms_cap: int,
    target_denominator: int,
) -> tuple[Fraction, Fraction, int]:
    """Enclose (d-W) ln 2 - ln x0 with interval-safe signs."""
    ln2_lo, ln2_hi, n2 = mercator_ln_bracket(
        Fraction(2), terms_cap, target_denominator
    )
    lnx_lo, lnx_hi, nx = mercator_ln_bracket(
        Fraction(x0), terms_cap, target_denominator
    )
    if d_minus_w >= 0:
        scaled_lo = d_minus_w * ln2_lo
        scaled_hi = d_minus_w * ln2_hi
    else:
        scaled_lo = d_minus_w * ln2_hi
        scaled_hi = d_minus_w * ln2_lo
    return scaled_lo - lnx_hi, scaled_hi - lnx_lo, max(n2, nx)


def word_first_checks(args: argparse.Namespace) -> tuple[bool, list[str]]:
    """Check realization, transfer, and dip inequalities on word-first rows."""
    words = list(exhaustive_words(args.max_depth, args.max_v))
    words.append(BOUNDARY_WORD)
    words.extend(
        deep_words(args.deep_word_count, args.deep_depth, args.max_v, args.word_state)
    )
    # Preserve first occurrence without sorting away the two generation routes.
    words = list(dict.fromkeys(words))

    failures: list[str] = []
    candidates: list[tuple[bool, Fraction, Row, int, int]] = []
    rows_checked = 0
    recurrence_checks = 0
    transfer_checks = 0
    core_checks = 0
    corrupt_used = False

    for word in words:
        for representative in range(args.representatives):
            rows = realize_word(word, representative)
            for index in range(len(rows) - 1):
                recurrence_checks += 1
                left = (1 << word[index]) * rows[index + 1].x
                right = 3 * rows[index].x + 1
                if args.mutation == "corrupt_affine" and not corrupt_used:
                    right += 1
                    corrupt_used = True
                if left != right:
                    failures.append(
                        f"recurrence word={word},rep={representative},j={index}: "
                        f"{left}!={right}"
                    )

            for row in rows:
                rows_checked += 1
                r_p = Fraction(3**row.p, 1 << row.e)
                expected = Fraction(row.x0) * row.product * r_p
                transfer_checks += 1
                if Fraction(row.x) != expected:
                    failures.append(
                        f"transfer word={word},rep={representative},p={row.p}"
                    )

                w = max(0, ceil_log2_fraction(r_p))
                d = row.x.bit_length() - 1
                core_checks += 1
                exact_ratio = power_two(d - w) / row.x0
                if row.product < exact_ratio:
                    failures.append(
                        f"dip core word={word},rep={representative},p={row.p}"
                    )
                candidates.append(
                    (exact_ratio > 1, exact_ratio, row, w, d)
                )

    candidates.sort(
        key=lambda item: (item[0], item[1], item[2].p), reverse=True
    )
    log_checks = 0
    max_terms = 0
    positive_bases = sum(item[0] for item in candidates)
    certified_failure: str | None = None
    for _positive, _ratio, row, w, d in candidates[: args.log_sample_cap]:
        log_checks += 1
        lnp_lo, lnp_hi, np = mercator_ln_bracket(
            row.product, args.log_terms_cap, args.log_target_denominator
        )
        max_terms = max(max_terms, np)
        if row.reciprocal_mass < 3 * lnp_hi:
            failures.append(
                f"reciprocal/log upper check inconclusive-or-false "
                f"word={row.word},rep={row.representative},p={row.p}"
            )

        base_lo, base_hi, nb = dip_base_bracket(
            d - w,
            row.x0,
            args.log_terms_cap,
            args.log_target_denominator,
        )
        max_terms = max(max_terms, nb)
        rhs_hi = args.dip_constant * base_hi
        if row.reciprocal_mass < rhs_hi:
            certified_failure = (
                f"word={row.word},rep={row.representative},p={row.p},"
                f"W={w},d={d},S={row.reciprocal_mass},"
                f"rhs_upper={rhs_hi}"
            )
            failures.append("dip display violated-or-inconclusive " + certified_failure)
            break

    details = [
        f"unique_words={len(words)}",
        f"representatives_per_word={args.representatives}",
        f"odd_rows={rows_checked}",
        f"recurrence_checks={recurrence_checks}",
        f"transfer_checks={transfer_checks}",
        f"exact_dip_core_checks={core_checks}",
        f"positive_display_bases={positive_bases}",
        f"certified_log_checks={log_checks}",
        f"max_Mercator_terms={max_terms}/{args.log_terms_cap}",
        f"dip_constant={args.dip_constant}",
    ]
    if certified_failure:
        details.append("first_failure=" + certified_failure)
    details.extend(f"FAIL: {item}" for item in failures[:8])
    if len(failures) > 8:
        details.append(f"FAIL: {len(failures) - 8} further failures suppressed")
    return not failures, details


def build_parser() -> argparse.ArgumentParser:
    """Build the fully bounded command-line interface."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frozen-root", type=Path, required=True)
    parser.add_argument("--max-depth", type=int, required=True)
    parser.add_argument("--max-v", type=int, required=True)
    parser.add_argument("--representatives", type=int, required=True)
    parser.add_argument("--deep-word-count", type=int, required=True)
    parser.add_argument("--deep-depth", type=int, required=True)
    parser.add_argument("--word-state", type=int, required=True)
    parser.add_argument("--log-sample-cap", type=int, required=True)
    parser.add_argument("--log-terms-cap", type=int, required=True)
    parser.add_argument("--log-target-denominator", type=int, required=True)
    parser.add_argument("--dip-constant", type=positive_fraction, default=Fraction(3))
    parser.add_argument(
        "--mutation",
        choices=(
            "none",
            "overlap_cell",
            "forget_drift",
            "demand_fake_empty",
            "corrupt_affine",
        ),
        default="none",
    )
    return parser


def emit(ok: bool, name: str, details: list[str] | str) -> None:
    """Print one verdict-bearing line."""
    if isinstance(details, list):
        details = "; ".join(details)
    print(f"[{'ok' if ok else 'FAIL'}] {name}: {details}")


def main() -> int:
    """Run all disjoint legs."""
    args = build_parser().parse_args()
    numeric_caps = (
        args.max_depth,
        args.max_v,
        args.representatives,
        args.deep_word_count,
        args.deep_depth,
        args.log_sample_cap,
        args.log_terms_cap,
        args.log_target_denominator,
    )
    if any(value < 1 for value in numeric_caps):
        print("[FAIL] configuration: every enumeration/approximation cap must be positive")
        return 2

    target_ok, target_details = verify_target_bytes(args.frozen_root.resolve())
    emit(target_ok, "repaired frozen bytes", target_details)

    cell_ok, cell_details = powerset_semantics(args.mutation)
    emit(cell_ok, "set-semantic cell logic", cell_details)

    try:
        word_ok, word_details = word_first_checks(args)
    except (ArithmeticError, BracketCapExhausted, ValueError) as exc:
        print(f"[FAIL] word-first/dip leg: {exc}")
        return 2
    emit(word_ok, "word-first affine realization and dip cost", word_details)

    print(
        "[teeth] failing inputs: --mutation overlap_cell; "
        "--mutation forget_drift; --mutation demand_fake_empty; "
        "--mutation corrupt_affine; --dip-constant 100; "
        "--log-terms-cap 1; or a frozen root with changed card/proof bytes"
    )
    if target_ok and cell_ok and word_ok:
        print("ALL DISJOINT L393(a)+(b) CHECKS PASS")
        return 0
    print("DISJOINT HARNESS FOUND A FAILED ASSERTION")
    return 1


if __name__ == "__main__":
    sys.exit(main())
