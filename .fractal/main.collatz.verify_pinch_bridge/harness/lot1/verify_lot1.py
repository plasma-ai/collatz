#!/usr/bin/env python3
"""Disjoint exact audit leg for the band-escape route.

This verifier does not import or call the author's evidence.  It works in the
opposite representation:

* target-first finite-state paths through the variable-length code, rather than
  source depth words encoded and sliced; and
* de Bruijn adversarial finite prefixes, rather than a single forward greedy
  band word.

Every verdict-bearing operation is on Python integers, Fractions, tuples, and
finite strings.  There are no floating-point, Decimal, or transcendental
evaluations.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import comb


# Code automaton.  State 0 is a code-block boundary, state 1 is after the
# first 1, and state 2 is after the second 1 of the long block.
TRANSITIONS: dict[int, tuple[tuple[int, int], ...]] = {
    0: ((1, 1),),
    1: ((0, 0), (1, 2)),
    2: ((0, 0),),
}

Interval = tuple[Fraction, Fraction]


def add_interval(left: Interval, right: Interval) -> Interval:
    return left[0] + right[0], left[1] + right[1]


def scale_interval(value: Interval, scalar: Fraction) -> Interval:
    if scalar >= 0:
        return scalar * value[0], scalar * value[1]
    return scalar * value[1], scalar * value[0]


def positive_log_series(y: Fraction, terms: int) -> Interval:
    """Enclose log(y), 1 <= y <= 2, via -log(1-z), z=1-1/y."""

    if not Fraction(1) <= y <= Fraction(2):
        raise ValueError(y)
    if y == 1:
        return Fraction(0), Fraction(0)
    z = 1 - 1 / y
    partial = Fraction(0)
    power = z
    for index in range(1, terms + 1):
        partial += power / index
        power *= z
    tail = power / ((terms + 1) * (1 - z))
    return partial, partial + tail


def log_positive_distinct(x: Fraction, terms: int, ln2: Interval) -> Interval:
    """Enclose log(x) by power-of-two reduction and a positive power series."""

    if x <= 0:
        raise ValueError(x)
    exponent = 0
    reduced = x
    while reduced < 1:
        reduced *= 2
        exponent -= 1
    while reduced > 2:
        reduced /= 2
        exponent += 1
    local = positive_log_series(reduced, terms)
    return add_interval(scale_interval(ln2, Fraction(exponent)), local)


def entropy_interval(g: Fraction, terms: int, ln2: Interval) -> Interval:
    """Enclose binary entropy at a rational g in (1/2,1)."""

    if not Fraction(1, 2) < g < 1:
        raise ValueError(g)
    log_g = log_positive_distinct(g, terms, ln2)
    log_q = log_positive_distinct(1 - g, terms, ln2)
    numerator = add_interval(
        scale_interval(log_g, -g),
        scale_interval(log_q, -(1 - g)),
    )
    return numerator[0] / ln2[1], numerator[1] / ln2[0]


def independent_constant_enclosures(
    terms: int = 300, h0_upper_numerator: int = 3_208_520
) -> dict[str, object]:
    """Reproduce h0 and c* using a non-atanh exact series."""

    ln2 = positive_log_series(Fraction(2), terms)
    ln_three_halves = positive_log_series(Fraction(3, 2), terms)
    ln3 = add_interval(ln2, ln_three_halves)
    lam = ln3[0] / ln2[1], ln3[1] / ln2[0]

    def gamma_at(value: Fraction) -> Fraction:
        return (2 - value) / (value - 1)

    gamma = gamma_at(lam[1]), gamma_at(lam[0])
    entropy_at_upper = entropy_interval(gamma[1], terms, ln2)
    entropy_at_lower = entropy_interval(gamma[0], terms, ln2)
    entropy = entropy_at_upper[0], entropy_at_lower[1]
    h0 = (
        entropy[0] / (2 + gamma[1]),
        entropy[1] / (2 + gamma[0]),
    )
    cstar = (
        (2 + gamma[0]) / entropy[1],
        (2 + gamma[1]) / entropy[0],
    )

    registered_h0 = Fraction(3_208_518, 10_000_000), Fraction(
        h0_upper_numerator, 10_000_000
    )
    registered_cstar = Fraction(311_670, 100_000), Fraction(311_671, 100_000)
    if not registered_h0[0] < h0[0] < h0[1] < registered_h0[1]:
        raise AssertionError("independent h0 enclosure missed registered interval")
    if not registered_cstar[0] < cstar[0] < cstar[1] < registered_cstar[1]:
        raise AssertionError("independent cstar enclosure missed registered interval")
    if not h0[1] < Fraction(1, 2):
        raise AssertionError("independent c=2 strict margin failed")

    scale = 10**15
    return {
        "series": "-log(1-z)=sum(z^k/k), power-of-two range reduction",
        "terms": terms,
        "h0_scaled_1e15_inner_floor": [
            (h0[0].numerator * scale) // h0[0].denominator,
            (h0[1].numerator * scale) // h0[1].denominator,
        ],
        "cstar_scaled_1e15_inner_floor": [
            (cstar[0].numerator * scale) // cstar[0].denominator,
            (cstar[1].numerator * scale) // cstar[1].denominator,
        ],
        "registered_h0_outer_numerators_over_1e7": [
            3_208_518,
            h0_upper_numerator,
        ],
        "registered_cstar_outer_numerators_over_1e5": [311_670, 311_671],
        "c2_strict_margin": True,
    }


def de_bruijn_binary(order: int) -> tuple[int, ...]:
    """FKM construction of a cyclic binary de Bruijn word of given order."""

    a = [0] * (2 * order + 1)
    sequence: list[int] = []

    def visit(t: int, period: int) -> None:
        if t > order:
            if order % period == 0:
                sequence.extend(a[1 : period + 1])
            return
        a[t] = a[t - period]
        visit(t + 1, period)
        for digit in range(a[t - period] + 1, 2):
            a[t] = digit
            visit(t + 1, t)

    visit(1, 1)
    assert len(sequence) == 1 << order
    return tuple(sequence)


def de_bruijn_factor_count(cycle: tuple[int, ...], order: int) -> int:
    linear = cycle + cycle[: order - 1]
    return len(
        {
            linear[start : start + order]
            for start in range(len(cycle))
        }
    )


def parser_paths(length: int) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    """Enumerate accepted target-bit paths, including their state paths."""

    rows: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
    for start_state in sorted(TRANSITIONS):
        stack: list[tuple[int, tuple[int, ...], tuple[int, ...]]] = [
            (start_state, (), (start_state,))
        ]
        while stack:
            state, bits, states = stack.pop()
            if len(bits) == length:
                rows.append((bits, states))
                continue
            # Reverse push order keeps the printed witness deterministic.
            for bit, next_state in reversed(TRANSITIONS[state]):
                stack.append((next_state, bits + (bit,), states + (next_state,)))
    return rows


def boundary_residue(states: tuple[int, ...]) -> int | None:
    """Boundary letters after taking every whole code block in the factor."""

    boundaries = [position for position, state in enumerate(states) if state == 0]
    if len(boundaries) < 2:
        return None
    factor_length = len(states) - 1
    return boundaries[0] + factor_length - boundaries[-1]


def parser_audit(max_factor: int) -> dict[str, object]:
    max_boundary = -1
    witness: dict[str, object] | None = None
    paths_checked = 0
    for length in range(5, max_factor + 1):
        for bits, states in parser_paths(length):
            paths_checked += 1
            boundary = boundary_residue(states)
            if boundary is None:
                raise AssertionError(
                    f"length-{length} accepted path has no complete code block"
                )
            if boundary > max_boundary:
                max_boundary = boundary
                witness = {
                    "N": length,
                    "factor": "".join(map(str, bits)),
                    "state_path": "".join(map(str, states)),
                    "boundary_letters": boundary,
                }
    assert witness is not None
    return {
        "target_paths_checked": paths_checked,
        "factor_lengths": [5, max_factor],
        "max_boundary_letters": max_boundary,
        "sharp_witness": witness,
    }


def exact_c2_below_target(j: int, depth_sum: int) -> bool:
    """rho_j < 2 log_2(j+2), cleared to an integer inequality."""

    return 3**depth_sum < (1 << (depth_sum + j)) * (j + 2) ** 2


def exact_c2_band(j: int, depth_sum: int) -> bool:
    """|rho_j - 2 log_2(j+2)| < 1, using integers only."""

    numerator = 3**depth_sum
    denominator_times_target = (1 << (depth_sum + j)) * (j + 2) ** 2
    return (
        2 * numerator > denominator_times_target
        and numerator < 2 * denominator_times_target
    )


def recover_to_c2_band(
    prefix_depths: tuple[int, ...], recovery_steps: int
) -> dict[str, int]:
    """Append the exact c=2 threshold rule and scan its certified finite tail."""

    j = len(prefix_depths)
    depth_sum = sum(prefix_depths)
    numerator = 3**depth_sum
    denominator = 1 << (depth_sum + j)
    last_failure = j - 1
    band_hits = 0

    for _ in range(recovery_steps):
        target = denominator * (j + 2) ** 2
        in_band = 2 * numerator > target and numerator < 2 * target
        if in_band:
            band_hits += 1
        else:
            last_failure = j
        depth = 2 if numerator < target else 1
        numerator *= 3**depth
        denominator <<= depth + 1
        depth_sum += depth
        j += 1

    # Recompute the terminal condition from scratch, sharing no incremental
    # state with the loop's final comparison.
    terminal_band = exact_c2_band(j, depth_sum)
    if not terminal_band:
        last_failure = j
    return {
        "prefix_anchor_length": len(prefix_depths),
        "recovery_steps": recovery_steps,
        "last_band_failure_index": last_failure,
        "certified_tail_start": last_failure + 1,
        "terminal_index": j,
        "terminal_depth_sum": depth_sum,
        "terminal_band": int(terminal_band),
        "band_hits_during_recovery": band_hits,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--debruijn-order", type=int, default=12)
    parser.add_argument("--parser-max-factor", type=int, default=24)
    parser.add_argument("--recovery-steps", type=int, default=12000)
    parser.add_argument("--claimed-boundary-max", type=int, default=4)
    parser.add_argument("--expected-debruijn-count", type=int)
    parser.add_argument("--h0-upper-numerator", type=int, default=3_208_520)
    args = parser.parse_args()

    if not 3 <= args.debruijn_order <= 18:
        raise SystemExit("--debruijn-order must lie in [3,18]")
    if not 5 <= args.parser_max_factor <= 40:
        raise SystemExit("--parser-max-factor must lie in [5,40]")
    if not 1000 <= args.recovery_steps <= 50000:
        raise SystemExit("--recovery-steps must lie in [1000,50000]")

    order = args.debruijn_order
    cycle = de_bruijn_binary(order)
    distinct = de_bruijn_factor_count(cycle, order)
    expected = (
        args.expected_debruijn_count
        if args.expected_debruijn_count is not None
        else 1 << order
    )
    if distinct != expected:
        raise SystemExit(
            f"FAIL debruijn_count: input order={order}, "
            f"expected={expected}, actual={distinct}"
        )

    parser_result = parser_audit(args.parser_max_factor)
    boundary = int(parser_result["max_boundary_letters"])
    if boundary > args.claimed_boundary_max:
        raise SystemExit(
            f"FAIL parser_boundary: input claimed_max="
            f"{args.claimed_boundary_max}, actual={boundary}, "
            f"witness={parser_result['sharp_witness']}"
        )

    # The linearized de Bruijn word is an adversarial finite prefix.  Map
    # 0 -> depth 1 and 1 -> depth 2.  Every binary order-m word then occurs as
    # an anchor factor before the eventual band tail.
    linear = cycle + cycle[: order - 1]
    prefix_depths = tuple(1 + bit for bit in linear)
    recovery = recover_to_c2_band(prefix_depths, args.recovery_steps)
    certified_tail_length = (
        int(recovery["terminal_index"]) - int(recovery["certified_tail_start"]) + 1
    )
    if int(recovery["terminal_band"]) != 1 or certified_tail_length < 1000:
        raise SystemExit(
            "FAIL band_recovery: input adversarial debruijn prefix did not "
            f"leave a 1000-anchor certified tail; recovery={recovery}"
        )

    same_k = order // 2
    same_length_t_factors = comb(order, same_k)
    t_length = 2 * order + same_k
    try:
        constants = independent_constant_enclosures(
            h0_upper_numerator=args.h0_upper_numerator
        )
    except AssertionError as error:
        raise SystemExit(
            "FAIL independent_constants: "
            f"input h0_upper_numerator={args.h0_upper_numerator}; {error}"
        ) from error
    result = {
        "verdict": "REFUTATION_WITNESS_CONFIRMED",
        "arithmetic": "integers, Fractions, tuples, and finite strings only",
        "disjointness": {
            "author_route": "forward source-depth generation then code slicing",
            "verifier_route": (
                "target-first code automaton plus a de Bruijn adversarial "
                "finite prefix and exact integer band recovery"
            ),
        },
        "debruijn_ramp": {
            "order": order,
            "cycle_length": len(cycle),
            "linear_prefix_length": len(linear),
            "distinct_anchor_factors": distinct,
            "depth_two_count_selected": same_k,
            "common_T_factor_length": t_length,
            "distinct_same_length_T_factors_at_least": same_length_t_factors,
            "symbolic_family": (
                "for every m, choose K=floor(m/2): "
                "binomial(m,K) ramp T-factors of length 2m+K"
            ),
        },
        "band_recovery_finite_certificate": recovery,
        "parser": parser_result,
        "independent_constants": constants,
        "mutation_controls": {
            "would_fail_input_debruijn": (
                f"--debruijn-order {order} "
                f"--expected-debruijn-count {(1 << order) - 1}"
            ),
            "would_fail_input_parser": "--claimed-boundary-max 3",
            "would_fail_input_constants": "--h0-upper-numerator 3208518",
            "would_fail_input_recovery": (
                "--recovery-steps 1000 with an adversarial prefix whose "
                "last exact failure leaves fewer than 1000 certified anchors"
            ),
        },
        "scope": (
            "Refutes only a c-uniform O_c(N) ramp inventory over all "
            "eventually band-locked words.  It does not refute the per-word "
            "entropy limsup after replacing O_c by O_{c,J} or O_w."
        ),
    }

    # Internal mutations are real detectors, not prose decorations.
    assert distinct != (1 << order) - 1
    assert boundary > 3
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
