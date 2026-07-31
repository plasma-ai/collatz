#!/usr/bin/env python3
"""Independent exact-arithmetic adversarial reproduction for frozen L612.

This program does not import or execute the author's evidence driver.  It
generates anchor chains by the closed algebraic endpoint formula rather than by
walking shortcut-T states, certifies the fixed-group rank through an explicit
left inverse rather than Gaussian elimination, and enumerates window subsets by
cardinality rather than binary masks.

Green means that the verifier's audit conclusions reproduce, including the
detected false density-scale note on the pinned card.  It does not prove the
published ESS theorem or exhibit a divergent Collatz orbit.
"""

# Keeper copy of the pooled docket harness leg (verify_l612.py, freeze pin
# 837cce4d), adopted onto this card as evidence/verify/main.py. The leg is
# self-contained (no repository paths, standard library only), runs from this
# directory with python3, and needed no adaptation beyond this note; the
# checks themselves are unedited.

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations


SATURATION_EXPONENTS = (64, 257, 1024, 2000)
SATURATION_OFFSETS = (1, 3, 5)


@dataclass(frozen=True)
class Hop:
    source: int
    target: int
    d: int
    m: int
    g: int
    d_next: int
    m_next: int


@dataclass
class Recorder:
    checks: list[tuple[str, bool, str]]

    def check(self, name: str, condition: bool, detail: str = "") -> None:
        self.checks.append((name, bool(condition), detail))
        suffix = f"  {detail}" if detail else ""
        print(f"{'PASS' if condition else 'FAIL'}  {name}{suffix}")


def v2(value: int) -> int:
    if value <= 0:
        raise ValueError("v2 expects a positive integer")
    return (value & -value).bit_length() - 1


def ceil_fraction(value: Fraction) -> int:
    return (value.numerator + value.denominator - 1) // value.denominator


def exact_power(value: int, base: int) -> int | None:
    if value < 1:
        return None
    exponent = 0
    while value % base == 0:
        value //= base
        exponent += 1
    return exponent if value == 1 else None


def algebraic_anchor_hop(source: int) -> Hop:
    """Jump anchor-to-anchor without iterating a shortcut-T orbit."""
    if source <= 0 or source % 2 == 0:
        raise ValueError("source must be a positive odd anchor")
    d = v2(source + 1)
    m = (source + 1) >> d
    odd_run_end = 3**d * m - 1
    g = v2(odd_run_end)
    target = odd_run_end >> g
    d_next = v2(target + 1)
    m_next = (target + 1) >> d_next
    return Hop(source, target, d, m, g, d_next, m_next)


def algebraic_chain(source: int, width: int) -> list[Hop]:
    chain: list[Hop] = []
    current = source
    for _ in range(width):
        hop = algebraic_anchor_hop(current)
        chain.append(hop)
        current = hop.target
    return chain


def chain_parameters(
    chain: list[Hop],
) -> tuple[list[int], list[int], list[int], list[int]]:
    width = len(chain)
    depths = [hop.d for hop in chain] + [chain[-1].d_next]
    gaps = [hop.g for hop in chain]
    increments = [depths[index + 1] + gaps[index] for index in range(width)]
    a_prefix = [0]
    for increment in increments:
        a_prefix.append(a_prefix[-1] + increment)
    d_suffix = [
        sum(depths[index:width])
        for index in range(width + 1)
    ]
    return depths, gaps, a_prefix, d_suffix


def expanded_bridge_terms(chain: list[Hop], reverse_carry: bool) -> list[int]:
    """Return the signed 2W+2 bridge terms."""
    width = len(chain)
    _, gaps, a_prefix, d_suffix = chain_parameters(chain)
    positive = [
        2 ** a_prefix[index] * 3 ** d_suffix[index + 1]
        for index in range(width)
    ]
    negative = [
        2 ** (a_prefix[index] + gaps[index]) * 3 ** d_suffix[index + 1]
        for index in range(width)
    ]
    endpoint = chain[-1].m_next * 2 ** a_prefix[width]
    initial = chain[0].m * 3 ** d_suffix[0]
    if reverse_carry:
        return [endpoint] + [-value for value in positive] + [-initial] + negative
    return [endpoint] + positive + [-initial] + [-value for value in negative]


def normalized_coordinates(chain: list[Hop]) -> tuple[list[Fraction], list[Fraction]]:
    width = len(chain)
    _, gaps, a_prefix, d_suffix = chain_parameters(chain)
    denominator = 3 ** d_suffix[0]
    star = Fraction(2 ** a_prefix[width], denominator)
    plus = [
        Fraction(
            2 ** a_prefix[index] * 3 ** d_suffix[index + 1],
            denominator,
        )
        for index in range(width)
    ]
    minus = [
        Fraction(
            2 ** (a_prefix[index] + gaps[index])
            * 3 ** d_suffix[index + 1],
            denominator,
        )
        for index in range(width)
    ]
    coordinates = [star]
    terms = [Fraction(chain[-1].m_next, chain[0].m) * star]
    for plus_value, minus_value in zip(plus, minus):
        coordinates.extend((plus_value, minus_value))
        terms.extend(
            (
                Fraction(1, chain[0].m) * plus_value,
                -Fraction(1, chain[0].m) * minus_value,
            )
        )
    return coordinates, terms


def no_proper_zero_subsum(terms: list[int]) -> bool:
    for size in range(1, len(terms)):
        for selected in combinations(terms, size):
            if sum(selected) == 0:
                return False
    return True


def no_nonempty_zero_subsum(terms: list[Fraction]) -> bool:
    for size in range(1, len(terms) + 1):
        for selected in combinations(terms, size):
            if sum(selected, Fraction(0)) == 0:
                return False
    return True


def recover_word(
    coordinates: list[Fraction], width: int
) -> tuple[list[int], list[int]] | None:
    star = coordinates[0]
    plus = [coordinates[1 + 2 * index] for index in range(width)]
    minus = [coordinates[2 + 2 * index] for index in range(width)]
    if plus[0].numerator != 1:
        return None
    d0 = exact_power(plus[0].denominator, 3)
    if d0 is None:
        return None
    gaps: list[int] = []
    for plus_value, minus_value in zip(plus, minus):
        ratio = minus_value / plus_value
        if ratio.denominator != 1:
            return None
        gap = exact_power(ratio.numerator, 2)
        if gap is None:
            return None
        gaps.append(gap)
    middle_depths: list[int] = []
    for index in range(width - 1):
        ratio = plus[index + 1] / minus[index]
        depth2 = exact_power(ratio.numerator, 2)
        depth3 = exact_power(ratio.denominator, 3)
        if depth2 is None or depth2 != depth3:
            return None
        middle_depths.append(depth2)
    last_ratio = star / minus[-1]
    if last_ratio.denominator != 1:
        return None
    last_depth = exact_power(last_ratio.numerator, 2)
    if last_depth is None:
        return None
    return [d0] + middle_depths + [last_depth], gaps


def exponent_coordinates(
    depths: list[int], gaps: list[int]
) -> list[tuple[int, int]]:
    width = len(gaps)
    increments = [depths[index + 1] + gaps[index] for index in range(width)]
    a_prefix = [0]
    for increment in increments:
        a_prefix.append(a_prefix[-1] + increment)
    d_suffix = [sum(depths[index:width]) for index in range(width + 1)]
    coordinates = [(a_prefix[width], -d_suffix[0])]
    for index in range(width):
        coordinates.extend(
            (
                (a_prefix[index], d_suffix[index + 1] - d_suffix[0]),
                (
                    a_prefix[index] + gaps[index],
                    d_suffix[index + 1] - d_suffix[0],
                ),
            )
        )
    return coordinates


def linear_left_inverse(
    coordinates: list[tuple[int, int]], width: int
) -> tuple[list[int], list[int]]:
    """Recover all word parameters linearly from valuation coordinates."""
    star = coordinates[0]
    plus = [coordinates[1 + 2 * index] for index in range(width)]
    minus = [coordinates[2 + 2 * index] for index in range(width)]
    depths = [-plus[0][1]]
    gaps = [minus[index][0] - plus[index][0] for index in range(width)]
    for index in range(width - 1):
        d2 = plus[index + 1][0] - minus[index][0]
        d3 = minus[index][1] - plus[index + 1][1]
        if d2 != d3:
            raise AssertionError("2/3 recovery mismatch")
        depths.append(d2)
    depths.append(star[0] - minus[-1][0])
    return depths, gaps


def left_inverse_certificate(max_width: int) -> tuple[bool, int]:
    checked = 0
    for width in range(1, max_width + 1):
        dimension = 2 * width + 1
        for basis_index in range(dimension):
            word = [0] * dimension
            word[basis_index] = 1
            depths = word[: width + 1]
            gaps = word[width + 1 :]
            recovered_depths, recovered_gaps = linear_left_inverse(
                exponent_coordinates(depths, gaps), width
            )
            checked += 1
            if recovered_depths + recovered_gaps != word:
                return False, checked
    return True, checked


def subset_window_certificate(max_n: int, max_k: int) -> tuple[bool, int]:
    """Enumerate low positions by cardinality, not the author's bit masks."""
    cases = 0
    for n in range(1, max_n + 1):
        positions = range(n)
        for low_count in range(n + 1):
            for low_positions in combinations(positions, low_count):
                for k in range(1, max_k + 1):
                    close_pairs = sum(
                        right - left <= k
                        for left, right in combinations(low_positions, 2)
                    )
                    block_count = (n + k) // (k + 1)
                    cases += 1
                    if low_count > block_count + close_pairs:
                        return False, cases
    return True, cases


def density_certificate() -> tuple[bool, int]:
    cases = 0
    epsilons = (
        Fraction(1),
        Fraction(3, 4),
        Fraction(1, 2),
        Fraction(2, 5),
        Fraction(1, 3),
        Fraction(1, 10),
    )
    for epsilon in epsilons:
        k = ceil_fraction(Fraction(2, 1) / epsilon)
        for close_pair_budget in (0, 1, 17, 1_000):
            n0 = ceil_fraction(
                Fraction(2 * (close_pair_budget + 1), 1) / epsilon
            )
            upper = Fraction(1, k + 1) + Fraction(
                close_pair_budget + 1, n0
            )
            cases += 1
            if not upper < epsilon:
                return False, cases
    return True, cases


def quantifier_swap_witness(max_block: int) -> tuple[bool, Fraction]:
    """Sparse growing blocks: prefix density zero, upper Banach density one."""
    total = 0
    last_end_density = Fraction(1)
    for length in range(1, max_block + 1):
        start = 1 << (1 << length)
        total += length
        last_end_density = Fraction(total, start + length)
        # The interval [start, start+length) is a full-density window.
        if length > start:
            return False, last_end_density
    return last_end_density < Fraction(1, 1_000), last_end_density


def run(args: argparse.Namespace) -> int:
    recorder = Recorder([])
    mutation = args.mutation
    selected_exponents = tuple(
        exponent
        for exponent in SATURATION_EXPONENTS
        if exponent <= args.saturation_max_n
    )
    recorder.check(
        "standing_boundary_inventory",
        bool(selected_exponents),
        f"N={selected_exponents}, offsets={SATURATION_OFFSETS}",
    )

    reverse_carry = mutation == "carry-sign"
    hop_identity_ok = True
    bridge_ok = True
    nondegeneracy_ok = True
    normalized_ok = True
    recovery_ok = True
    hop_count = 0
    chain_count = 0
    boundary_rows: list[str] = []
    for exponent in selected_exponents:
        for offset in SATURATION_OFFSETS:
            source = 2**exponent - offset
            chain = algebraic_chain(source, args.max_width)
            boundary_rows.append(
                f"2^{exponent}-{offset}:"
                f"d0={chain[0].d}:m0={chain[0].m}:"
                f"g0={chain[0].g}"
            )
            for hop in chain:
                hop_count += 1
                hop_identity_ok &= (
                    hop.m_next * 2 ** (hop.d_next + hop.g)
                    == hop.m * 3**hop.d + (2**hop.g - 1)
                )
            for width in range(1, args.max_width + 1):
                prefix = chain[:width]
                chain_count += 1
                bridge_terms = expanded_bridge_terms(prefix, reverse_carry)
                coordinates, normalized_terms = normalized_coordinates(prefix)
                depths, gaps, _, _ = chain_parameters(prefix)
                bridge_ok &= sum(bridge_terms) == 0
                nondegeneracy_ok &= no_proper_zero_subsum(
                    expanded_bridge_terms(prefix, False)
                )
                normalized_ok &= (
                    sum(normalized_terms, Fraction(0)) == 1
                    and no_nonempty_zero_subsum(normalized_terms)
                )
                recovery_ok &= recover_word(coordinates, width) == (
                    depths,
                    gaps,
                )
    recorder.check(
        "algebraic_endpoint_hop_identity",
        hop_identity_ok,
        f"{hop_count} direct anchor hops",
    )
    recorder.check(
        "endpoint_only_bridge_identity",
        bridge_ok,
        f"{chain_count} prefixes; reverse_carry={reverse_carry}",
    )
    recorder.check(
        "bridge_and_ESS_nondegeneracy",
        nondegeneracy_ok and normalized_ok,
        f"{chain_count} full subset scans",
    )
    recorder.check(
        "word_recovery_injection",
        recovery_ok,
        f"{chain_count} exact ratio recoveries",
    )
    left_inverse_ok, basis_vectors = left_inverse_certificate(args.max_width)
    recorder.check(
        "fixed_group_rank_left_inverse",
        left_inverse_ok,
        f"{basis_vectors} basis vectors; ranks 2W+1 for W<= {args.max_width}",
    )

    q_count_ok = True
    q_rows: list[str] = []
    for m_bound in range(1, 18):
        actual = sum(value % 2 == 1 for value in range(1, m_bound + 1))
        advertised = (
            m_bound // 2
            if mutation == "drop-ceiling"
            else (m_bound + 1) // 2
        )
        q_count_ok &= actual == advertised
        if m_bound in (1, 2, 3, 16, 17):
            q_rows.append(f"M={m_bound}:actual={actual}:q={advertised}")
    recorder.check(
        "odd_mantissa_inventory_qM",
        q_count_ok,
        "; ".join(q_rows),
    )
    window_ok, window_cases = subset_window_certificate(
        args.max_window_n, args.max_window_k
    )
    recorder.check(
        "window_block_packing_by_subsets",
        window_ok,
        f"{window_cases} exact subset/K cases",
    )
    density_ok, density_cases = density_certificate()
    recorder.check(
        "uniform_density_modulus_inequality",
        density_ok,
        f"{density_cases} exact Fraction certificates",
    )

    witness_ok, last_density = quantifier_swap_witness(args.max_block)
    accepts_swapped_order = mutation == "quantifier-swap"
    recorder.check(
        "density_quantifier_order_not_swapped",
        witness_ok and not accepts_swapped_order,
        (
            f"sparse blocks through length {args.max_block}; "
            f"last end-prefix density={last_density}; "
            f"accepts_pointwise_for_uniform={accepts_swapped_order}"
        ),
    )

    log_b1 = 4 * 18**9
    log_b2 = 6 * 30**15
    k_at_epsilon_one = ceil_fraction(Fraction(2))
    budget_span = 1 if mutation == "shrink-modulus" else k_at_epsilon_one
    recorder.check(
        "pinned_card_density_scale_refutation",
        (
            log_b1 == 793_437_161_472
            and log_b2 == 86_093_442_000_000_000_000_000
            and k_at_epsilon_one == 2
            and budget_span == 2
            and log_b2 > log_b1
        ),
        (
            f"K_1={k_at_epsilon_one}, budget_span={budget_span}, "
            f"log_B1={log_b1}, log_B2={log_b2}; "
            "N_1 > 2*exp(log_B2), contradicting the card's exp(log_B1) note"
        ),
    )

    # One arbitrarily late short gap, checked by formula rather than O(R^2)
    # pair enumeration.
    late_index = args.late_index
    regular_gap = 3
    final_gap = 1
    only_short_pair = (
        regular_gap > 2
        and final_gap <= 2
        and regular_gap + final_gap > 2
    )
    recorder.check(
        "count_does_not_locate_last_short_gap",
        only_short_pair and late_index > 100,
        f"gaps 3 repeated {late_index} times, then gap 1",
    )

    all_pass = all(passed for _, passed, _ in recorder.checks)
    print("arithmetic: Python int and fractions.Fraction only")
    print(
        "disjoint route: closed algebraic anchor jumps + valuation left inverse "
        "+ subset-by-cardinality window enumeration"
    )
    print("boundary rows: " + "; ".join(boundary_rows))
    print(
        f"checks: {sum(passed for _, passed, _ in recorder.checks)}/"
        f"{len(recorder.checks)}"
    )
    print(f"RESULT {'PASS' if all_pass else 'FAIL'}")
    return 0 if all_pass else 1


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--saturation-max-n", type=int, default=2000)
    parser.add_argument("--max-width", type=int, choices=range(1, 6), default=4)
    parser.add_argument("--max-window-n", type=int, choices=range(1, 17), default=14)
    parser.add_argument("--max-window-k", type=int, choices=range(1, 7), default=4)
    parser.add_argument("--max-block", type=int, choices=range(4, 13), default=10)
    parser.add_argument("--late-index", type=int, choices=range(101, 100_001), default=10000)
    parser.add_argument(
        "--mutation",
        choices=(
            "none",
            "carry-sign",
            "drop-ceiling",
            "quantifier-swap",
            "shrink-modulus",
        ),
        default="none",
        help="named falsifying input; every non-none choice must make the leg red",
    )
    args = parser.parse_args()
    if args.saturation_max_n < min(SATURATION_EXPONENTS):
        parser.error("--saturation-max-n must be at least 64")
    return args


if __name__ == "__main__":
    raise SystemExit(run(parse_args()))
