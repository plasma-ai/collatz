#!/usr/bin/env python3
"""Exact falsifier sweep for the low-low hop census.

Checked:
* the normalized exponent matrix has full column rank for W=1..4;
* L580's bridge identity and the normalized ESS equation on real chains;
* full proper-subsum nondegeneracy scans, including thousands of W=2 chains;
* ratio recovery of every word parameter;
* the displayed ESS constant substitutions;
* the finite-window packing inequality by exhaustive binary words.

Negative controls:
* a wrong rank changes the ESS exponent;
* reversing the Mersenne carry breaks every sampled plus-lane bridge;
* mutating the endpoint coordinate breaks both the equation and recovery;
* a strengthened floor-window bound is false;
* one short return gap can be placed arbitrarily late, so a count cannot
  imply an effective pointwise onset.

The imported ESS theorem and the divergent-orbit quantifier are not finite
checks.  Standard library only; exact integers and fractions.Fraction.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_to_one(seed: int, cap: int = 200_000, pad: int = 16) -> list[int]:
    values = [seed]
    while values[-1] != 1 and len(values) <= cap:
        values.append(shortcut_t(values[-1]))
    if values[-1] != 1:
        raise AssertionError(f"orbit cap exceeded for seed {seed}")
    for _ in range(pad):
        values.append(shortcut_t(values[-1]))
    return values


def anchor_indices(values: list[int]) -> list[int]:
    return [
        i for i, x in enumerate(values)
        if x & 1 and (i == 0 or values[i - 1] % 2 == 0)
    ]


def hop_data(values: list[int], left: int, right: int) -> tuple[int, int, int, int, int]:
    d = v2(values[left] + 1)
    m = (values[left] + 1) >> d
    d_next = v2(values[right] + 1)
    m_next = (values[right] + 1) >> d_next
    g = right - (left + d)
    if min(d, d_next, g) < 1 or m % 2 == 0 or m_next % 2 == 0:
        raise AssertionError("invalid anchor hop")
    return d, m, g, d_next, m_next


def matrix_rank(rows: list[list[int]]) -> int:
    matrix = [[Fraction(value) for value in row] for row in rows]
    if not matrix:
        return 0
    height, width = len(matrix), len(matrix[0])
    pivot_row = 0
    for column in range(width):
        pivot = next(
            (row for row in range(pivot_row, height)
             if matrix[row][column] != 0),
            None,
        )
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        scale = matrix[pivot_row][column]
        matrix[pivot_row] = [entry / scale for entry in matrix[pivot_row]]
        for row in range(height):
            if row == pivot_row or matrix[row][column] == 0:
                continue
            factor = matrix[row][column]
            matrix[row] = [
                a - factor * b
                for a, b in zip(matrix[row], matrix[pivot_row])
            ]
        pivot_row += 1
        if pivot_row == height:
            break
    return pivot_row


def exponent_matrix(w: int) -> list[list[int]]:
    """Rows are the 2- and 3-exponent forms of all normalized coordinates."""
    q = 2 * w + 1

    def blank() -> list[int]:
        return [0] * q

    coordinates: list[tuple[list[int], list[int]]] = []

    # x_star
    e2, e3 = blank(), blank()
    for j in range(1, w + 1):
        e2[j] += 1
    for j in range(w):
        e2[w + 1 + j] += 1
        e3[j] -= 1
    coordinates.append((e2, e3))

    for i in range(w):
        plus2, plus3 = blank(), blank()
        for j in range(1, i + 1):
            plus2[j] += 1
        for j in range(i):
            plus2[w + 1 + j] += 1
        for j in range(i + 1):
            plus3[j] -= 1
        minus2 = plus2.copy()
        minus2[w + 1 + i] += 1
        coordinates.append((plus2, plus3))
        coordinates.append((minus2, plus3.copy()))

    rows: list[list[int]] = []
    for e2, e3 in coordinates:
        rows.extend((e2, e3))
    return rows


def chain_quantities(chain: list[tuple[int, int, int, int, int]]) -> dict[str, object]:
    w = len(chain)
    ds = [entry[0] for entry in chain] + [chain[-1][3]]
    gs = [entry[2] for entry in chain]
    m0, m_w = chain[0][1], chain[-1][4]
    aa = [ds[i + 1] + gs[i] for i in range(w)]
    A = [0]
    for value in aa:
        A.append(A[-1] + value)
    D = [sum(ds[i:w]) for i in range(w + 1)]
    plus = [2 ** A[i] * 3 ** D[i + 1] for i in range(w)]
    minus = [2 ** (A[i] + gs[i]) * 3 ** D[i + 1] for i in range(w)]
    original = (
        [m_w * 2 ** A[w]]
        + plus
        + [-(m0 * 3 ** D[0])]
        + [-value for value in minus]
    )
    star = Fraction(2 ** A[w], 3 ** D[0])
    x_plus = [
        Fraction(2 ** A[i] * 3 ** D[i + 1], 3 ** D[0])
        for i in range(w)
    ]
    x_minus = [
        Fraction(2 ** (A[i] + gs[i]) * 3 ** D[i + 1], 3 ** D[0])
        for i in range(w)
    ]
    coords = [star]
    for xp, xm in zip(x_plus, x_minus):
        coords.extend((xp, xm))
    normalized_terms = [Fraction(m_w, m0) * star]
    for xp, xm in zip(x_plus, x_minus):
        normalized_terms.extend((Fraction(1, m0) * xp,
                                 -Fraction(1, m0) * xm))
    return {
        "w": w,
        "ds": ds,
        "gs": gs,
        "m0": m0,
        "mW": m_w,
        "A": A,
        "D": D,
        "plus": plus,
        "minus": minus,
        "original": original,
        "coords": coords,
        "normalized_terms": normalized_terms,
    }


def proper_subsum_vanishes(terms: list[int]) -> bool:
    for mask in range(1, (1 << len(terms)) - 1):
        if sum(terms[i] for i in range(len(terms)) if mask >> i & 1) == 0:
            return True
    return False


def left_subsum_vanishes(terms: list[Fraction]) -> bool:
    for mask in range(1, 1 << len(terms)):
        if sum((terms[i] for i in range(len(terms)) if mask >> i & 1),
               Fraction(0)) == 0:
            return True
    return False


def exact_power(value: int, base: int) -> int | None:
    if value < 1:
        return None
    exponent = 0
    while value % base == 0:
        value //= base
        exponent += 1
    return exponent if value == 1 else None


def recover_word(coords: list[Fraction], w: int) -> tuple[list[int], list[int]] | None:
    star = coords[0]
    plus = [coords[1 + 2 * i] for i in range(w)]
    minus = [coords[2 + 2 * i] for i in range(w)]

    if plus[0].numerator != 1:
        return None
    d0 = exact_power(plus[0].denominator, 3)
    if d0 is None:
        return None

    gs: list[int] = []
    for xp, xm in zip(plus, minus):
        ratio = xm / xp
        if ratio.denominator != 1:
            return None
        exponent = exact_power(ratio.numerator, 2)
        if exponent is None:
            return None
        gs.append(exponent)

    middle_ds: list[int] = []
    for i in range(w - 1):
        ratio = plus[i + 1] / minus[i]
        p2 = exact_power(ratio.numerator, 2)
        p3 = exact_power(ratio.denominator, 3)
        if p2 is None or p3 is None or p2 != p3:
            return None
        middle_ds.append(p2)

    last_ratio = star / minus[-1]
    if last_ratio.denominator != 1:
        return None
    d_w = exact_power(last_ratio.numerator, 2)
    if d_w is None:
        return None
    return [d0] + middle_ds + [d_w], gs


def valuation_ladder_holds(data: dict[str, object]) -> bool:
    w = int(data["w"])
    A = list(data["A"])
    gs = list(data["gs"])
    ladder: list[int] = []
    for i in range(w):
        if i > 0:
            ladder.append(A[i])
        ladder.append(A[i] + gs[i])
    ladder.append(A[w])
    return ladder == sorted(ladder) and len(ladder) == len(set(ladder))


def exhaustive_window_check(max_n: int = 12, max_k: int = 4) -> tuple[bool, dict[str, int]]:
    cases = 0
    false_floor_witnesses = 0
    for n in range(1, max_n + 1):
        for bits in range(1 << n):
            low = [(bits >> i) & 1 for i in range(n)]
            low_count = sum(low)
            for k in range(1, max_k + 1):
                close_pairs = sum(
                    low[i] * low[j]
                    for i in range(n) for j in range(i + 1, n)
                    if j - i <= k
                )
                blocks = (n + k) // (k + 1)
                if low_count > blocks + close_pairs:
                    return False, {"cases": cases}
                # Deliberately false strengthening: replacing ceil by floor.
                if low_count > n // (k + 1) + close_pairs:
                    false_floor_witnesses += 1
                cases += 1
    return true_if(false_floor_witnesses > 0), {
        "cases": cases,
        "false_floor_witnesses": false_floor_witnesses,
    }


def true_if(value: bool) -> bool:
    """Make negative-control intent explicit at the call site."""
    return bool(value)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path)
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    output = args.output or Path(__file__).with_name("output") / "results.json"

    checks: dict[str, bool] = {}
    details: dict[str, object] = {}

    ranks = {}
    for w in range(1, 5):
        rows = exponent_matrix(w)
        rank = matrix_rank(rows)
        ranks[str(w)] = {
            "rows": len(rows),
            "columns": 2 * w + 1,
            "rank": rank,
        }
    checks["exponent_matrix_full_column_rank_W1_W4"] = all(
        row["rank"] == row["columns"] for row in ranks.values()
    )
    details["exponent_matrices"] = ranks

    constants = {}
    for w in range(1, 5):
        n = 2 * w + 1
        exponent = (6 * n) ** (3 * n) * (n + 1)
        wrong = (6 * n) ** (3 * n) * n
        constants[str(w)] = {
            "n": n,
            "rank": n,
            "log_B_W": exponent,
            "wrong_rank_n_minus_1_log_bound": wrong,
        }
    checks["B1_equals_exp_4_times_18_pow_9"] = (
        constants["1"]["log_B_W"] == 4 * 18**9
        == 793_437_161_472
    )
    checks["negative_control_wrong_rank_fires"] = all(
        row["wrong_rank_n_minus_1_log_bound"] < row["log_B_W"]
        for row in constants.values()
    )
    details["constant_instantiations"] = constants

    seed_stop = 181 if args.quick else 1201
    seeds = list(range(1, seed_stop, 2))
    if not args.quick:
        seeds += [2**n - c for n in range(2, 41) for c in (1, 3, 5)
                  if 2**n - c > 0]
        seeds += [27, 703, 26_623, 670_617_279]
    seeds = sorted(set(seeds))

    window_cap = 800 if args.quick else 8_000
    subsum_cap = {1: 800 if args.quick else 5_000,
                  2: 800 if args.quick else 5_000,
                  3: 200 if args.quick else 1_000,
                  4: 100 if args.quick else 500}
    windows = {w: 0 for w in range(1, 5)}
    subsum_windows = {w: 0 for w in range(1, 5)}
    failures = {
        "bridge_identity": 0,
        "normalized_equation": 0,
        "two_odd_terms": 0,
        "valuation_ladder": 0,
        "original_nondegeneracy": 0,
        "normalized_nondegeneracy": 0,
        "word_recovery": 0,
    }
    twin_mutation_misses = 0
    word_mutation_misses = 0
    total_hops = 0

    for seed in seeds:
        values = orbit_to_one(seed)
        aa = anchor_indices(values)
        hops = [
            hop_data(values, left, right)
            for left, right in zip(aa, aa[1:])
        ]
        total_hops += len(hops)
        for w in range(1, 5):
            if windows[w] >= window_cap:
                continue
            for start in range(max(0, len(hops) - w + 1)):
                if windows[w] >= window_cap:
                    break
                data = chain_quantities(hops[start:start + w])
                windows[w] += 1
                original = list(data["original"])
                normalized_terms = list(data["normalized_terms"])
                coords = list(data["coords"])
                failures["bridge_identity"] += sum(original) != 0
                failures["normalized_equation"] += (
                    sum(normalized_terms, Fraction(0)) != 1
                )
                failures["two_odd_terms"] += sum(value & 1 for value in original) != 2
                failures["valuation_ladder"] += not valuation_ladder_holds(data)

                recovered = recover_word(coords, w)
                expected = (list(data["ds"]), list(data["gs"]))
                failures["word_recovery"] += recovered != expected

                if subsum_windows[w] < subsum_cap[w]:
                    subsum_windows[w] += 1
                    failures["original_nondegeneracy"] += proper_subsum_vanishes(original)
                    failures["normalized_nondegeneracy"] += left_subsum_vanishes(
                        normalized_terms
                    )

                # Reverse every Mersenne carry in the bridge identity.
                A, D = list(data["A"]), list(data["D"])
                ds, gs = list(data["ds"]), list(data["gs"])
                m0, m_w = int(data["m0"]), int(data["mW"])
                twin_rhs = m0 * 3 ** D[0] - sum(
                    (2 ** gs[i] - 1) * 2 ** A[i] * 3 ** D[i + 1]
                    for i in range(w)
                )
                twin_mutation_misses += m_w * 2 ** A[w] == twin_rhs

                # Multiply x_star by 2: the equation and recovered last
                # depth cannot both remain correct.
                mutated = coords.copy()
                mutated[0] *= 2
                mutated_recovery = recover_word(mutated, w)
                mutated_terms = normalized_terms.copy()
                mutated_terms[0] *= 2
                word_mutation_misses += (
                    mutated_recovery == expected
                    or sum(mutated_terms, Fraction(0)) == 1
                )

    checks["real_bridge_and_normalized_identities"] = (
        total_hops >= (300 if args.quick else 3_000)
        and failures["bridge_identity"] == 0
        and failures["normalized_equation"] == 0
    )
    checks["real_two_odd_and_valuation_ladder"] = (
        failures["two_odd_terms"] == 0
        and failures["valuation_ladder"] == 0
    )
    checks["real_full_subsum_scans_including_W2"] = (
        subsum_windows[2] >= (500 if args.quick else 4_000)
        and failures["original_nondegeneracy"] == 0
        and failures["normalized_nondegeneracy"] == 0
    )
    checks["real_word_recovery"] = failures["word_recovery"] == 0
    checks["negative_control_twin_carry_fires"] = twin_mutation_misses == 0
    checks["negative_control_word_mutation_fires"] = word_mutation_misses == 0
    details["real_chain_battery"] = {
        "seeds": len(seeds),
        "seed_description": (
            f"odd 1<=seed<{seed_stop}"
            + ("" if args.quick else
               "; 2^n-{1,3,5}, 2<=n<=40; 27,703,26623,670617279")
        ),
        "total_hops_harvested": total_hops,
        "windows_checked": windows,
        "full_subsum_windows": subsum_windows,
        "failures": failures,
        "twin_mutation_misses": twin_mutation_misses,
        "word_mutation_misses": word_mutation_misses,
    }

    window_ok, window_details = exhaustive_window_check(
        max_n=9 if args.quick else 12,
        max_k=3 if args.quick else 4,
    )
    checks["exhaustive_window_packing"] = window_ok
    checks["negative_control_floor_instead_of_ceil_fires"] = (
        window_details["false_floor_witnesses"] > 0
    )
    details["window_exhaustion"] = window_details

    # Arbitrarily late single exception: K=2, long gaps 3, final gap 1.
    late_index = 1_000
    positions = [3 * j for j in range(late_index + 1)]
    positions.append(3 * late_index + 1)
    close_pairs = sum(
        positions[j] - positions[i] <= 2
        for i in range(len(positions))
        for j in range(i + 1, len(positions))
    )
    consecutive_short = [
        j for j in range(len(positions) - 1)
        if positions[j + 1] - positions[j] <= 2
    ]
    checks["negative_control_count_does_not_locate_last_exception"] = (
        close_pairs == 1
        and consecutive_short == [late_index]
        and late_index > 100
    )
    details["late_exception_control"] = {
        "K": 2,
        "close_pairs": close_pairs,
        "short_consecutive_gap_indices": consecutive_short,
        "construction": "gaps 3 repeated 1000 times, then one gap 1",
    }

    all_pass = all(checks.values())
    payload = {
        "all_pass": all_pass,
        "arithmetic": "integers and fractions.Fraction only",
        "scope": (
            "finite falsifier sweep for algebraic/combinatorial seams; "
            "does not prove ESS or the divergent-orbit quantifier"
        ),
        "checks": checks,
        "details": details,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")

    for name, passed in sorted(checks.items()):
        print(f"{'PASS' if passed else 'FAIL'}  {name}")
    print(f"exponent ranks: {json.dumps(ranks, sort_keys=True)}")
    print(f"real windows: {json.dumps(windows, sort_keys=True)}")
    print(f"subsum windows: {json.dumps(subsum_windows, sort_keys=True)}")
    print(f"late exception index: {late_index}")
    print(f"wrote {output}")
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
