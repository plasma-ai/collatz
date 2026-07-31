#!/usr/bin/env python3
"""Exact saturated high-exit return ledger on a coded class.

The arithmetic is exact (``fractions.Fraction``).  The finite transition
operator is imported from the scratch copy of the filed B1 instrument.  This
driver adds no floating-point spectral claims: it checks an all-d formula for
the two-word renewal grammar and measures the complete first-return mass to the
saturated high-exit stratum through a bounded horizon.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from guarded_three_lift import (
    State,
    edges,
    equal_design_start,
    fraction_text,
    reachable_graph,
)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_word_residue(word: list[int]) -> int:
    """Unique residue modulo 2^len(word) realizing a parity word."""
    c = 0
    odd = 0
    for j, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << j)
            odd += 1
    modulus = 1 << len(word)
    return (-c * pow(pow(3, odd, modulus), -1, modulus)) % modulus


def coded_class_root(d: int) -> dict[str, object]:
    """Exhibit the nonempty binary/ternary class supporting h_d.

    The forward word 1^d 0^5 1^d 0 makes clock zero an anchor of depth d
    and gives its exit a future depth-d contribution 3d-10.  CRT with
    x == 1 (mod 27) fixes the three-lift residue without disturbing the
    binary word.
    """
    word = [1] * d + [0] * 5 + [1] * d + [0]
    binary_modulus = 1 << len(word)
    a = parity_word_residue(word)
    t = ((1 - a) * pow(binary_modulus, -1, 27)) % 27
    x = a + binary_modulus * t
    assert x > 0 and x % 27 == 1
    actual: list[int] = []
    y = x
    for _ in word:
        actual.append(y & 1)
        y = T(y)
    assert actual == word
    return {
        "forward_word": f"1^{d} 0^5 1^{d} 0",
        "word_length": len(word),
        "least_positive_crt_representative": x,
        "representative_bitlength": x.bit_length(),
        "binary_residue": a,
        "binary_modulus": binary_modulus,
        "ternary_residue_mod_27": 1,
        "certified_current_q_floor": 3 * d,
        "certified_exit_q_floor": 3 * d - 10,
    }


def follow_pattern(
    start: State, pattern: str, *, V: int, d: int
) -> dict[State, Fraction]:
    """Aggregate all ternary digits compatible with an E/O pattern."""
    R = 3 * d
    mass: dict[State, Fraction] = {start: Fraction(1)}
    for letter in pattern:
        nxt: dict[State, Fraction] = defaultdict(Fraction)
        for state, value in mass.items():
            for child, weight, kind in edges(
                state, k=3, V=V, R=R, dmax=d
            ):
                if (letter == "E") == (kind == "E"):
                    nxt[child] += value * weight
        mass = dict(nxt)
    return mass


def is_high(state: State, *, R: int, d: int, V: int, exit_q: int) -> bool:
    return (
        state.parity == 1
        and state.depth == d
        and state.q == R
        and state.exit_q == exit_q
        and state.exit_q > V
    )


def two_word_formula(V: int, d: int) -> dict[str, object]:
    """Check the exact A_d/B_d saturated-return formulas."""
    R = 3 * d
    assert R - 10 > V
    start = State(1, 1, d, R, R - 10)
    realization = coded_class_root(d)
    # The construction is on the named class used by B1, not a free-floating
    # register fantasy: at V=5 it is reachable from the (1^3 0)^3 class root
    # r0=13 mod 27.  (The general source criterion below is independent of
    # this calibration, but the constructed brick is deliberately class-coded.)
    assert V == 5
    design_start = equal_design_start(
        root_residue=13, D=3, k=3, V=V, R=R
    )
    reachable, _graph = reachable_graph(
        design_start, k=3, V=V, R=R, dmax=d
    )
    assert start in set(reachable)
    pattern_a = "EOEEE" + "O" * d
    pattern_b = "EOEOE" + "O" * d
    mass_a = follow_pattern(start, pattern_a, V=V, d=d)
    mass_b = follow_pattern(start, pattern_b, V=V, d=d)

    def target_row(mass: dict[State, Fraction]) -> dict[int, Fraction]:
        row: dict[int, Fraction] = defaultdict(Fraction)
        for state, value in mass.items():
            assert is_high(state, R=R, d=d, V=V, exit_q=R - 10), state
            row[state.residue] += value
        return dict(row)

    row_a = target_row(mass_a)
    row_b = target_row(mass_b)
    assert set(row_a) == set(range(27))
    assert set(row_b) == set(range(27))
    expected_a_each = Fraction(1, 3 ** (d + 1))
    expected_b_each = Fraction(1, 3 ** (d + 2))
    assert set(row_a.values()) == {expected_a_each}
    assert set(row_b.values()) == {expected_b_each}
    total_a = sum(row_a.values(), Fraction())
    total_b = sum(row_b.values(), Fraction())
    assert total_a == Fraction(1, 3 ** (d - 2))
    assert total_b == Fraction(1, 3 ** (d - 1))
    total = total_a + total_b
    assert total == Fraction(4, 3 ** (d - 1))
    each = expected_a_each + expected_b_each
    assert each == Fraction(4, 3 ** (d + 2))

    # The residue-1 slice is a genuine renewable one-state coded class.
    coded_loop = row_a[1] + row_b[1]
    assert coded_loop == each
    assert coded_loop < 1

    # Mutation controls.  One missing terminal O cannot reach q=R.  At the
    # strict boundary V=R-10 the very first E is rejected, so no block exists.
    short_a = follow_pattern(start, "EOEEE" + "O" * (d - 1), V=V, d=d)
    assert not any(
        is_high(s, R=R, d=d, V=V, exit_q=R - 10) for s in short_a
    )
    boundary = follow_pattern(start, pattern_a, V=R - 10, d=d)
    assert not boundary

    return {
        "d": d,
        "R": R,
        "V": V,
        "coded_class": (
            "C_d: x=1 mod 27 with forward word 1^d 0^5 1^d 0; "
            "the inverse residue-1 renewal sublanguage concatenates A_d/B_d"
        ),
        "coded_class_realization": realization,
        "reachable_from_B1_design_class": True,
        "A_d": pattern_a,
        "B_d": pattern_b,
        "block_length": d + 5,
        "A_total": fraction_text(total_a),
        "B_total": fraction_text(total_b),
        "combined_high_return": fraction_text(total),
        "per_target_residue": fraction_text(each),
        "residue_1_renewal_coefficient": fraction_text(coded_loop),
        "target_exit_q": R - 10,
        "targets": 27,
        "strict_guard_margin": R - 10 - V,
        "source_shape_supercritical": coded_loop > 1,
        "mutation_controls": {
            "one_missing_O_fails_saturation": True,
            "strict_boundary_rejects_first_E": True,
        },
    }


def first_return_ledger(V: int, d: int, extra: int) -> dict[str, object]:
    """Measure all first returns to q=R, exit>V from one high entry."""
    R = 3 * d
    start_exit_q = R - 10
    assert start_exit_q > V
    start = State(1, 1, d, R, start_exit_q)

    def high(state: State) -> bool:
        return (
            state.parity == 1
            and state.depth == d
            and state.q == R
            and state.exit_q > V
        )

    mass: dict[State, Fraction] = {start: Fraction(1)}
    cumulative = Fraction(0)
    cumulative_by_exit: dict[int, Fraction] = defaultdict(Fraction)
    rows: list[dict[str, object]] = []
    first_nonzero: int | None = None
    first_targets: dict[State, Fraction] = {}
    horizon = 2 * d + extra
    for h in range(1, horizon + 1):
        nxt: dict[State, Fraction] = defaultdict(Fraction)
        hits: dict[State, Fraction] = defaultdict(Fraction)
        for state, value in mass.items():
            for child, weight, _kind in edges(
                state, k=3, V=V, R=R, dmax=max(50, d)
            ):
                amount = value * weight
                if high(child):
                    hits[child] += amount
                else:
                    nxt[child] += amount
        hit_mass = sum(hits.values(), Fraction())
        hit_by_exit: dict[int, Fraction] = defaultdict(Fraction)
        for state, value in hits.items():
            hit_by_exit[state.exit_q] += value
            cumulative_by_exit[state.exit_q] += value
        if hit_mass and first_nonzero is None:
            first_nonzero = h
            first_targets = dict(hits)
        cumulative += hit_mass
        rows.append(
            {
                "h": h,
                "live_states": len(mass),
                "live_mass": fraction_text(sum(mass.values(), Fraction())),
                "first_return_mass_at_h": fraction_text(hit_mass),
                "first_return_mass_by_exit_q": {
                    str(q): fraction_text(value)
                    for q, value in sorted(hit_by_exit.items())
                },
                "cumulative_first_return_mass": fraction_text(cumulative),
            }
        )
        mass = dict(nxt)

    assert first_nonzero == d + 5
    first_mass = sum(first_targets.values(), Fraction())
    assert first_mass == Fraction(4, 3 ** (d - 1))
    assert len(first_targets) == 27
    assert {s.exit_q for s in first_targets} == {R - 10}
    assert {s.residue for s in first_targets} == set(range(27))
    assert set(first_targets.values()) == {Fraction(4, 3 ** (d + 2))}
    assert sum(cumulative_by_exit.values(), Fraction()) == cumulative
    return {
        "d": d,
        "R": R,
        "V": V,
        "start_exit_q": start_exit_q,
        "horizon": horizon,
        "first_return_depth": first_nonzero,
        "first_return_mass": fraction_text(first_mass),
        "first_return_exit_q": R - 10,
        "first_return_target_residues": 27,
        "cumulative_first_return_mass": fraction_text(cumulative),
        "cumulative_first_return_mass_by_exit_q": {
            str(q): fraction_text(value)
            for q, value in sorted(cumulative_by_exit.items())
        },
        "rows": rows,
    }


def shortest_return_matrix_bound(V: int, d: int) -> dict[str, object]:
    """Exact row-sum bound for every shortest high-stratum return."""
    R = 3 * d
    L = d + 5

    def high(state: State) -> bool:
        return is_high(state, R=R, d=d, V=V, exit_q=R - 10)

    row_sums: list[Fraction] = []
    for residue in range(27):
        mass: dict[State, Fraction] = {
            State(residue, 1, d, R, R - 10): Fraction(1)
        }
        hit = Fraction(0)
        for h in range(1, L + 1):
            nxt: dict[State, Fraction] = defaultdict(Fraction)
            for state, value in mass.items():
                for child, weight, _kind in edges(
                    state, k=3, V=V, R=R, dmax=d
                ):
                    amount = value * weight
                    if high(child):
                        if h == L:
                            hit += amount
                        # First-return convention: absorb on every high hit.
                    else:
                        nxt[child] += amount
            mass = dict(nxt)
        row_sums.append(hit)
    maximum = max(row_sums)
    expected_nonzero = {
        1: Fraction(4, 3 ** (d - 1)),
        11: Fraction(4, 3 ** (d - 1)),
        13: Fraction(4, 3**d),
        16: Fraction(4, 3 ** (d - 2)),
    }
    assert {
        residue: value
        for residue, value in enumerate(row_sums)
        if value
    } == expected_nonzero
    assert maximum == Fraction(4, 3 ** (d - 2))
    assert maximum < 1
    return {
        "d": d,
        "R": R,
        "macro_length": L,
        "nonzero_rows": sum(value > 0 for value in row_sums),
        "nonzero_row_sums": {
            str(residue): fraction_text(value)
            for residue, value in expected_nonzero.items()
        },
        "row_sums": [fraction_text(value) for value in row_sums],
        "exact_max_row_sum": fraction_text(maximum),
        "spectral_radius_upper_lt_one": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--V", type=int, default=5)
    parser.add_argument("--min-d", type=int, default=4)
    parser.add_argument("--max-d", type=int, default=20)
    parser.add_argument("--cumulative-extra", type=int, default=25)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("saturated_mass_source.json"),
    )
    args = parser.parse_args()
    assert args.min_d >= 3
    assert args.max_d >= args.min_d
    scan_ds = list(range(args.min_d, args.max_d + 1))
    guard_scan = [
        {
            "d": d,
            "R": 3 * d,
            "target_exit_q": 3 * d - 10,
            "strict_guard": 3 * d - 10 > args.V,
            "verdict": (
                "constructed" if 3 * d - 10 > args.V
                else "rejected: target exit does not strictly exceed V"
            ),
        }
        for d in scan_ds
    ]
    ds = [
        d
        for d in scan_ds
        if 3 * d - 10 > args.V
    ]
    assert ds

    formulas = [two_word_formula(args.V, d) for d in ds]
    constructed_ledgers = [
        first_return_ledger(
            args.V, d, args.cumulative_extra
        )
        for d in ds
    ]
    shortest = [shortest_return_matrix_bound(args.V, d) for d in ds]
    coefficients = [
        Fraction(str(row["combined_high_return"])) for row in formulas
    ]
    for left, right in zip(coefficients, coefficients[1:]):
        assert right * 3 == left

    payload = {
        "status": "PASS",
        "claim_scope": (
            "exact coded-class high-exit source in the finite B1 operator; "
            "not a uniform witness theorem and not a divergence statement"
        ),
        "parameters": {
            "V": args.V,
            "k": 3,
            "scan_d_min": scan_ds[0],
            "scan_d_max": scan_ds[-1],
            "scan_R_values": [3 * d for d in scan_ds],
            "d_min": ds[0],
            "d_max": ds[-1],
            "R_values": [3 * d for d in ds],
            "arithmetic": "exact Python integers and Fraction rationals",
        },
        "strict_guard_scan": guard_scan,
        "source_interface": {
            "high_stratum": "H_d={(r,1,d,3d,3d-10): r mod 27}",
            "macro_return_matrix": (
                "K_d(s,t)=sum 3^{-#odd-lifts} over equal-length, "
                "guard-legal coded returns s->t"
            ),
            "B1_interface": "every counted edge is a B1 undercount transition",
            "B2_interface": (
                "a positive rational z with K_d z >= lambda z, lambda>1, "
                "is an exact Collatz-Wielandt supercritical certificate"
            ),
        },
        "two_word_formula": formulas,
        "constructed_state_first_return_ledgers": constructed_ledgers,
        "shortest_return_matrix_bounds": shortest,
        "kill_test": {
            "verdict": (
                "the two-word/shortest-return source shape is subcritical; "
                "a successful source must add return entropy or longer blocks"
            ),
            "combined_source_ratio_next_d": "1/3",
            "all_shortest_return_row_sums_lt_one": True,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(
        "PASS",
        f"d={ds[0]}..{ds[-1]}",
        f"R={3*ds[0]}..{3*ds[-1]}",
        f"last_source={formulas[-1]['combined_high_return']}",
        f"last_constructed_cumulative={constructed_ledgers[-1]['cumulative_first_return_mass']}",
        f"report={args.output}",
    )


if __name__ == "__main__":
    main()
