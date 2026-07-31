#!/usr/bin/env python3
"""Independent repaired-card audit for frozen L613.

The verdict-bearing leg uses the incidence balance of a linear word, not an
Euler-tour generator.  If every ordered pair on D symbols occurs B times,
then every symbol occurs DB times among the first L-1 positions and DB times
among the last L-1 positions.  Consequently the first and last symbols agree,
that symbol occurs DB+1 times in the full word, and every other symbol occurs
DB times.  This directly contradicts L613(e)'s equal-multiplicity sentence
when D > 1.

Separate exact checks cover the repaired even-M threshold, the repaired
finite/infinite scope, and the standing saturation boundary family.  No
author evidence or Eulerian-word implementation is imported.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path


NODE = Path(".fractal/main.collatz.g1.verify_regrade_wave")
BOUNDARY_EXPONENTS = (64, 257, 1024, 2000)
BOUNDARY_OFFSETS = (1, 3, 5)


def v2(value: int) -> int:
    if value <= 0:
        raise ValueError("v2 expects a positive integer")
    return (value & -value).bit_length() - 1


def boundary_identity(source: int, carry_sign: int) -> bool:
    """Check one exact shortcut-hop bridge identity from its source."""
    d = v2(source + 1)
    m = (source + 1) >> d
    run_end = 3**d * m - 1
    g = v2(run_end)
    target = run_end >> g
    d_next = v2(target + 1)
    m_next = (target + 1) >> d_next
    left = m_next * 2 ** (d_next + g)
    right = m * 3**d + carry_sign * (2**g - 1)
    return left == right


def pair_inventory(word: tuple[int, ...], alphabet_size: int) -> Counter:
    return Counter(zip(word, word[1:]))


def exhaustive_smallest_witness() -> tuple[tuple[int, ...], tuple[int, ...], int]:
    """Lexicographically enumerate the D=2, B=1 extremal words.

    This is deliberately an exhaustive word scan, rather than either the
    author's Hierholzer circuit or the keeper's FKM construction.
    """
    d = 2
    b = 1
    target = Counter({(u, v): b for u in range(d) for v in range(d)})
    solutions = []
    for word in product(range(d), repeat=d * d * b + 1):
        if pair_inventory(word, d) == target:
            solutions.append(word)
    if not solutions:
        raise AssertionError("D=2, B=1 extremal inventory unexpectedly empty")
    multiplicities = tuple(sorted(Counter(solutions[0]).values()))
    return solutions[0], multiplicities, len(solutions)


def run(args: argparse.Namespace) -> int:
    card = args.card.read_text()
    proof = args.proof.read_text()
    card_flat = " ".join(card.split())
    proof_flat = " ".join(proof.split())
    checks: list[tuple[str, bool, str]] = []

    def check(name: str, condition: bool, detail: str) -> None:
        checks.append((name, bool(condition), detail))
        print(f"{'PASS' if condition else 'FAIL'}  {name}  {detail}")

    equal_sentence = (
        "its symbol multiplicities may be taken equal" in card_flat
        and "symbol multiplicities may be taken equal" in proof_flat
    )
    if args.mutation == "near-equal":
        # This models the exact repair: replace equality by the true
        # one-unit imbalance, so there is no longer a contradiction.
        equal_sentence = False

    invariant_rows = []
    invariant_ok = True
    for d in (2, 3, 5):
        for b in (1, 2, 7):
            length = d * d * b + 1
            repeated_count = d * b + 1
            other_count = d * b
            impossible_equal = length % d == 1
            invariant_ok &= (
                impossible_equal
                and repeated_count - other_count == 1
                and repeated_count + (d - 1) * other_count == length
            )
            invariant_rows.append(
                f"D={d},B={b}:LmodD={length % d},counts={repeated_count}/{other_count}"
            )
    word, multiplicities, solution_count = exhaustive_smallest_witness()
    invariant_ok &= multiplicities == (2, 3)
    check(
        "equal_symbol_multiplicity_contradiction",
        equal_sentence and invariant_ok,
        f"card_and_proof_claim_equal={equal_sentence}; "
        f"smallest_word={word}; multiplicities={multiplicities}; "
        f"solutions={solution_count}; " + "; ".join(invariant_rows),
    )

    threshold_ok = (
        "N/B_1 > floor((M+1)/2)^2" in card_flat
        and "for even `M = 2h` the" in card_flat
        and "exact condition is `N/B_1 > h^2`" in card_flat
    )
    threshold_rows = []
    for m in (2, 4, 1000, 1_000_000, 1_000_000_000_000):
        h = m // 2
        repaired = h * h
        old = Fraction(2 * h + 1, 2) ** 2
        witness = (Fraction(repaired) + old) / 2
        if args.mutation == "old-even-threshold":
            claimed = old
        else:
            claimed = Fraction(repaired)
        threshold_ok &= (
            Fraction(repaired) < witness < old and claimed == repaired
        )
        threshold_rows.append(
            f"M={m}:h2={repaired},witness={witness},old={old},claimed={claimed}"
        )
    check(
        "repaired_even_M_threshold",
        threshold_ok,
        "; ".join(threshold_rows),
    )

    finite_scope = (
        "No infinite-sequence onset or" in card_flat
        and "infinite-sequence versions are not claimed here" in card_flat
        and "no infinite-sequence onset or rarity no-go is asserted here"
        in proof_flat
    )
    if args.mutation == "infinite-overreach":
        finite_scope = False
    check(
        "finite_Eulerian_scope_disclosed",
        finite_scope,
        f"finite_only={finite_scope}",
    )

    carry_sign = -1 if args.mutation == "carry-sign" else 1
    boundary_ok = True
    first_failure = "none"
    rows = 0
    for exponent in BOUNDARY_EXPONENTS:
        for offset in BOUNDARY_OFFSETS:
            rows += 1
            holds = boundary_identity(2**exponent - offset, carry_sign)
            if boundary_ok and not holds:
                first_failure = f"2^{exponent}-{offset}"
            boundary_ok &= holds
    check(
        "standing_boundary_hop_identity",
        boundary_ok,
        f"rows={rows}, carry_sign={carry_sign}, first_failure={first_failure}",
    )

    all_pass = all(ok for _, ok, _ in checks)
    print("arithmetic: Python int, fractions.Fraction, and exact enumeration only")
    print(
        "disjoint route: word-incidence invariant + lexicographic exhaustive scan "
        "+ rational threshold witnesses + closed-form endpoint generation"
    )
    print(f"checks: {sum(ok for _, ok, _ in checks)}/{len(checks)}")
    print("REFUTATION_REPRODUCED" if all_pass else "RESULT FAIL")
    return 0 if all_pass else 1


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--card",
        type=Path,
        default=NODE
        / "tmp/pin/math/g1_tower/L613_pair_uniform_census_rate/_index.md",
    )
    parser.add_argument(
        "--proof",
        type=Path,
        default=NODE
        / "tmp/pin/math/g1_tower/L613_pair_uniform_census_rate/_proof.md",
    )
    parser.add_argument(
        "--mutation",
        choices=(
            "none",
            "near-equal",
            "old-even-threshold",
            "infinite-overreach",
            "carry-sign",
        ),
        default="none",
    )
    return parser.parse_args()


if __name__ == "__main__":
    raise SystemExit(run(parse_args()))
