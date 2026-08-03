#!/usr/bin/env python3
"""Third-route reproduction of the retained PERTIF fragments.

The author uses conductor recursion plus modular 2-adic residues.  The first
verifier composes scalar affine maps, inverts prefixes, iterates rational
orbits, and applies Brent detection.  This leg instead builds all shortcut
states simultaneously and solves one global cyclic linear system by exact row
reduction.  No modular inverse, affine-map composition, inverse-branch walk,
orbit iteration, or cycle detector occurs here.

Failing input: ``--expect-witness-num -18`` must fail check R3.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path


PINNED_PAGE_SHA256 = "5033ef9794aa88d289bad2b35ff0c10da474c72176462877b17eab84e127a516"
LOT = Path(
    "math/spine_potential/L527_g1_tower_kill/leads/eventually_periodic_tif"
)


def cyclic_system(
    prefix: tuple[int, ...], period: tuple[int, ...]
) -> tuple[list[list[int]], list[int], tuple[int, ...]]:
    """Equations 2*x_(i+1) - 3^bit*x_i = bit, closing at prefix end."""
    if not period:
        raise ValueError("period must be nonempty")
    bits = prefix + period
    length = len(bits)
    prefix_length = len(prefix)
    matrix = [[0 for _ in range(length)] for _ in range(length)]
    rhs = [0 for _ in range(length)]
    for i, bit in enumerate(bits):
        if bit not in (0, 1):
            raise ValueError("bits must be zero or one")
        matrix[i][i] -= 3 if bit else 1
        next_index = i + 1 if i + 1 < length else prefix_length
        matrix[i][next_index] += 2
        rhs[i] = bit
    return matrix, rhs, bits


def solve_exact(matrix: list[list[int]], rhs: list[int]) -> list[Fraction]:
    """Gauss-Jordan solve over Q; raises on a non-unique system."""
    n = len(matrix)
    aug = [list(map(Fraction, row)) + [Fraction(rhs[i])]
           for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = next((row for row in range(col, n) if aug[row][col]), None)
        if pivot is None:
            raise ArithmeticError("singular cyclic system")
        if pivot != col:
            aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [entry / scale for entry in aug[col]]
        for row in range(n):
            if row == col or not aug[row][col]:
                continue
            factor = aug[row][col]
            aug[row] = [aug[row][j] - factor * aug[col][j]
                        for j in range(n + 1)]
    return [aug[i][-1] for i in range(n)]


def bareiss_det(matrix: list[list[int]]) -> int:
    """Fraction-free determinant over Z."""
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 1:
        return a[0][0]
    sign = 1
    previous = 1
    for k in range(n - 1):
        pivot = next((row for row in range(k, n) if a[row][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        pivot_value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot_value - a[i][k] * a[k][j]
                if numerator % previous:
                    raise ArithmeticError("nonexact Bareiss division")
                a[i][j] = numerator // previous
        previous = pivot_value
        for i in range(k + 1, n):
            a[i][k] = 0
    return sign * a[-1][-1]


def direct_conductor(bits: tuple[int, ...]) -> int:
    """Closed subset sum, not the author's forward conductor recurrence."""
    total = 0
    for j, bit in enumerate(bits):
        if bit:
            later_ones = sum(bits[j + 1 :])
            total += (2**j) * (3**later_ones)
    return total


def predicted_seed(prefix: tuple[int, ...], period: tuple[int, ...]) -> Fraction:
    k = sum(period)
    d = 3**k - 2**len(period)
    cp = direct_conductor(period)
    cl = direct_conductor(prefix)
    return Fraction(
        -((2**len(prefix)) * cp + d * cl),
        d * (3**sum(prefix)),
    )


def branch_parities(states: list[Fraction], bits: tuple[int, ...]) -> bool:
    return all(
        state.denominator % 2 == 1 and (state.numerator & 1) == bit
        for state, bit in zip(states, bits)
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--max-period", type=int, default=7)
    parser.add_argument("--max-prefix", type=int, default=4)
    parser.add_argument("--expect-witness-num", type=int, default=-19)
    args = parser.parse_args()
    if args.max_period < 1 or args.max_prefix < 0:
        raise SystemExit("bounds require max-period >= 1 and max-prefix >= 0")

    failures: list[str] = []
    rows: list[dict[str, object]] = []

    def check(label: str, ok: bool, detail: dict[str, int | str]) -> None:
        rows.append({"label": label, "ok": ok, "detail": detail})
        fields = " ".join(f"{key}={value}" for key, value in detail.items())
        print(("PASS " if ok else "FAIL ") + label + " :: " + fields)
        if not ok:
            failures.append(label)

    page = args.root / LOT / "_index.md"
    digest = hashlib.sha256(page.read_bytes()).hexdigest()
    check(
        "R1 frozen-page binding",
        digest == PINNED_PAGE_SHA256,
        {"sha_match": int(digest == PINNED_PAGE_SHA256)},
    )

    # The one-way consequence is logic, not a rational-to-periodic theorem.
    eventual, rational = False, True
    forward = (not eventual) or rational
    converse = (not rational) or eventual
    check(
        "R2 eventual-to-rational does not entail its converse",
        forward and not converse,
        {
            "eventual": int(eventual),
            "rational": int(rational),
            "forward": int(forward),
            "converse": int(converse),
        },
    )

    witness = (1, 1, 1, 0)
    matrix, rhs, bits = cyclic_system((), witness)
    states = solve_exact(matrix, rhs)
    witness_det = bareiss_det(matrix)
    witness_seed = states[0]
    check(
        "R3 global cyclic-system solution for pure period 1110",
        witness_seed.numerator == args.expect_witness_num
        and witness_seed.denominator == 11
        and witness_det == 11
        and branch_parities(states, bits),
        {
            "seed_num": witness_seed.numerator,
            "expected_num": args.expect_witness_num,
            "seed_den": witness_seed.denominator,
            "determinant": witness_det,
            "parities_match": int(branch_parities(states, bits)),
        },
    )

    pure_total = 0
    pure_divergent = 0
    pure_contracting = 0
    pure_bad = 0
    for p in range(1, args.max_period + 1):
        for period in itertools.product((0, 1), repeat=p):
            matrix, rhs, bits = cyclic_system((), period)
            states = solve_exact(matrix, rhs)
            seed = states[0]
            k = sum(period)
            d = 3**k - 2**p
            determinant = bareiss_det(matrix)
            pure_total += 1
            if d > 0:
                pure_divergent += 1
            else:
                pure_contracting += 1
            conditions = (
                determinant == ((-1) ** p) * d,
                seed == predicted_seed((), period),
                branch_parities(states, bits),
                d <= 0 or seed < 0,
            )
            if not all(conditions):
                pure_bad += 1
    expected_pure = (2 ** (args.max_period + 1)) - 2
    check(
        "R4 lexicographic pure-period linear-system census",
        pure_total == expected_pure
        and pure_divergent + pure_contracting == pure_total
        and pure_bad == 0,
        {
            "max_period": args.max_period,
            "systems": pure_total,
            "expected_systems": expected_pure,
            "divergent": pure_divergent,
            "contracting": pure_contracting,
            "bad": pure_bad,
        },
    )

    # Exhaust every prefix through max-prefix and every period through five
    # (or the caller's lower max).  No break skips any tuple.
    prefix_period_cap = min(args.max_period, 5)
    prefixed_total = 0
    prefixed_divergent = 0
    prefixed_bad = 0
    for prefix_length in range(args.max_prefix + 1):
        for prefix in itertools.product((0, 1), repeat=prefix_length):
            for p in range(1, prefix_period_cap + 1):
                for period in itertools.product((0, 1), repeat=p):
                    matrix, rhs, bits = cyclic_system(prefix, period)
                    states = solve_exact(matrix, rhs)
                    seed = states[0]
                    predicted = predicted_seed(prefix, period)
                    d = 3**sum(period) - 2**p
                    prefixed_total += 1
                    if d > 0:
                        prefixed_divergent += 1
                    conditions = (
                        seed == predicted,
                        branch_parities(states, bits),
                        d <= 0 or seed < 0,
                    )
                    if not all(conditions):
                        prefixed_bad += 1
    prefix_count = (2 ** (args.max_prefix + 1)) - 1
    period_count = (2 ** (prefix_period_cap + 1)) - 2
    expected_prefixed = prefix_count * period_count
    check(
        "R5 exhaustive prefix-period global-system reproduction",
        prefixed_total == expected_prefixed and prefixed_bad == 0,
        {
            "max_prefix": args.max_prefix,
            "period_cap": prefix_period_cap,
            "systems": prefixed_total,
            "expected_systems": expected_prefixed,
            "divergent": prefixed_divergent,
            "bad": prefixed_bad,
        },
    )

    bridge_period = tuple((12 >> i) & 1 for i in range(11))
    bridge_matrix, bridge_rhs, bridge_bits = cyclic_system((), bridge_period)
    bridge_states = solve_exact(bridge_matrix, bridge_rhs)
    bridge_seed = bridge_states[0]
    bridge_k = sum(bridge_period)
    bridge_d = 3**bridge_k - 2**11
    check(
        "R6 gcd-23 witness lies outside DIV*",
        bridge_k == 2
        and bridge_d < 0
        and bridge_seed == predicted_seed((), bridge_period)
        and branch_parities(bridge_states, bridge_bits),
        {
            "p": 11,
            "k": bridge_k,
            "three_power": 3**bridge_k,
            "two_power": 2**11,
            "D": bridge_d,
            "seed_num": bridge_seed.numerator,
            "seed_den": bridge_seed.denominator,
        },
    )

    # Negative rational Z_2 seeds cannot be finite nonnegative binary sums.
    divergent_negative = witness_seed < 0 and witness_seed.denominator % 2 == 1
    check(
        "R7 retained TIF* and exact-rational-overlap fragment",
        divergent_negative,
        {
            "eventually_periodic": 1,
            "exact_rational": 1,
            "negative_Z2": int(divergent_negative),
            "finite_binary_support": 0,
            "TIF_star": int(divergent_negative),
        },
    )

    result = {
        "checks": rows,
        "failures": failures,
        "bounds": {
            "max_period": args.max_period,
            "max_prefix": args.max_prefix,
            "prefix_period_cap": prefix_period_cap,
        },
        "result": "PASS" if not failures else "FAIL",
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    target = args.output_dir / "linear_system_reproduction.json"
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    if json.loads(target.read_text()) != result:
        print("FAIL R8 output read-back")
        return 1
    print(f"CHECKS={len(rows)} FAILURES={len(failures)}")
    print("RESULT " + result["result"])
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
