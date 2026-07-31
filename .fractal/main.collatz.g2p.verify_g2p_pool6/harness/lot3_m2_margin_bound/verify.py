#!/usr/bin/env python3
"""Independent exact-arithmetic attack on M2's margin-account inequality."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product


PIN = "2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50"

# Consecutive continued-fraction convergents around log_2(3).  Their order is
# certified below by integer powers, not trusted from decimal approximation.
LOG2_3_LO = Fraction(16_785_921, 10_590_737)
LOG2_3_HI = Fraction(17_087_915, 10_781_274)


class VerificationFailure(AssertionError):
    """A red-capable harness leg rejected the tested statement."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationFailure(message)


def exact_decimal(value: Fraction, places: int) -> str:
    """Render a rational endpoint; never used for a logical comparison."""
    with localcontext() as context:
        context.prec = places + 8
        rendered = Decimal(value.numerator) / Decimal(value.denominator)
        return f"{rendered:.{places}f}"


def certify_log_and_constant() -> tuple[Fraction, Fraction]:
    """Certify log_2(3) and the printed p* prefix by exact integer powers."""
    require(
        3**LOG2_3_LO.denominator > 2**LOG2_3_LO.numerator,
        "purported lower log bound is not lower",
    )
    require(
        3**LOG2_3_HI.denominator < 2**LOG2_3_HI.numerator,
        "purported upper log bound is not upper",
    )
    require(LOG2_3_LO < LOG2_3_HI, "log bracket endpoints reversed")

    # x -> (2-x)/(x-1) is strictly decreasing for x > 1.
    p_lower = (2 - LOG2_3_HI) / (LOG2_3_HI - 1)
    p_upper = (2 - LOG2_3_LO) / (LOG2_3_LO - 1)
    printed_lower = Fraction(7_095_112_913_514, 10**13)
    printed_upper = Fraction(7_095_112_913_515, 10**13)
    require(
        printed_lower < p_lower < p_upper < printed_upper,
        f"p* bracket does not certify 0.7095112913514...: "
        f"{p_lower} < p* < {p_upper}",
    )
    return p_lower, p_upper


def divide_by_two_mod_odd(value: int, modulus: int, times: int) -> int:
    residue = value % modulus
    for _ in range(times):
        if residue & 1:
            residue += modulus
        residue //= 2
    return residue


def canonical_b(C: int, D: int, H: int) -> int:
    modulus = 3**D
    b = divide_by_two_mod_odd(C, modulus, H)
    require(0 < b < modulus, f"noncanonical b={b} modulo {modulus}")
    return b


@dataclass(frozen=True)
class State:
    D: int
    H: int
    C: int
    d: int
    b: int


def initial_state(depth_word: tuple[int, ...]) -> State:
    require(len(depth_word) >= 2, "a filed state needs at least two letters")
    d0, d1, *tail = depth_word
    D = d0
    H = 1 + d1
    C = 1
    state = State(D, H, C, d1, canonical_b(C, D, H))
    for d_next in tail:
        state = advance_true(state, d_next)
    return state


def advance_true(state: State, d_next: int) -> State:
    D = state.D + state.d
    H = state.H + 1 + d_next
    C = 3**state.d * state.C + (1 << state.H)
    return State(D, H, C, d_next, canonical_b(C, D, H))


ANCHOR_PREFIX = (2, 1, 2, 2, 2, 2, 1, 2, 2)
MUTATION_CONTINUATION = (1, 1, 1, 1)


def check_real_all_odd_segments(max_n: int, mutation: str) -> tuple[int, State]:
    """Check H bookkeeping on a true all-odd supercritical continuation tree."""
    anchor = initial_state(ANCHOR_PREFIX)
    require(
        anchor == State(14, 22, 4_483_901, 2, 4_691_627),
        f"mutation anchor changed: {anchor}",
    )
    require(anchor.b & 1, "anchor representative is not odd")
    require(3**anchor.D > 2**anchor.H, "anchor is not supercritical")
    m0 = (3**anchor.D).bit_length() - 1 - anchor.H
    require(m0 == 0, f"anchor margin is {m0}, expected 0")

    frontier: list[tuple[State, int, int]] = [(anchor, 0, 0)]
    checks = 0
    for n in range(1, max_n + 1):
        next_frontier: list[tuple[State, int, int]] = []
        for state, S_so_far, _old_n in frontier:
            for d_next in (1, 2):
                destination = advance_true(state, d_next)
                if not destination.b & 1:
                    continue
                S = S_so_far + state.d
                predicted_D = anchor.D + S
                predicted_H = (
                    anchor.H
                    + n
                    + S
                    - anchor.d
                    + destination.d
                )
                if mutation == "drop-endpoint-shift":
                    predicted_H = anchor.H + n + S
                require(
                    destination.D == predicted_D,
                    f"D bookkeeping failed at n={n}: {destination.D} != {predicted_D}",
                )
                require(
                    destination.H == predicted_H,
                    f"H bookkeeping failed at n={n}: {destination.H} != {predicted_H}",
                )
                checks += 1
                next_frontier.append((destination, S, n))
        frontier = next_frontier

    # Independently pin the mutation witness and all of its hypotheses.
    state = anchor
    observed = [anchor]
    for d_next in MUTATION_CONTINUATION:
        state = advance_true(state, d_next)
        observed.append(state)
    require(all(item.b & 1 for item in observed), "mutation segment is not all-odd")
    require(
        all(3**item.D > 2**item.H for item in observed),
        "mutation segment is not supercritical throughout",
    )
    require(state == State(19, 30, 1_823_591_143, 1, 4_453_381), state)
    return checks, state


def greater_three_power_than_two(S: int, exponent_two: int) -> bool:
    """Return 3^S > 2^exponent_two without negative exponents or floats."""
    if exponent_two >= 0:
        return 3**S > 2**exponent_two
    return 3**S * 2**(-exponent_two) > 1


def ratio_three_power_to_two(S: int, exponent_two: int) -> Fraction:
    if exponent_two >= 0:
        return Fraction(3**S, 2**exponent_two)
    return Fraction(3**S * 2**(-exponent_two), 1)


@dataclass(frozen=True)
class TightWitness:
    ratio: Fraction
    D0: int
    H0: int
    m0: int
    n: int
    word: tuple[int, ...]
    S: int


def exhaustive_word_attack(
    max_n: int,
    max_anchor_D: int,
    max_margin: int,
    mutation: str,
) -> tuple[int, int, TightWitness]:
    """Attack every abstract word and exact anchor in the bounded grid."""
    require(max_n >= 1, "max_n must be positive")
    require(max_anchor_D >= 1, "max_anchor_D must be positive")
    require(max_margin >= 0, "max_margin must be nonnegative")

    word_count = 0
    endpoint_count = 0
    tightest: TightWitness | None = None
    offset = 1 if mutation == "constant-minus-one" else 2

    descriptors: list[tuple[int, tuple[int, ...], int, int, int]] = []
    for n in range(1, max_n + 1):
        for word in product((1, 2), repeat=n + 1):
            S = sum(word[:-1])
            descriptors.append((n, word, S, word[0], word[-1]))
            word_count += 1

    for D0 in range(1, max_anchor_D + 1):
        floor_log = (3**D0).bit_length() - 1
        for m0 in range(max_margin + 1):
            H0 = floor_log - m0
            if H0 < 0:
                continue
            require(
                (3**D0).bit_length() - 1 - H0 == m0,
                "integer anchor margin changed",
            )
            for n, word, S, d_start, d_end in descriptors:
                D_end = D0 + S
                H_end = H0 + n + S - d_start + d_end
                if not 3**D_end > 2**H_end:
                    continue
                endpoint_count += 1

                # This is exactly equivalent to
                # p > p* - (m0+offset)/((log2(3)-1)n), after multiplying
                # through and exponentiating base 2.
                exponent_two = S + n - m0 - offset
                require(
                    greater_three_power_than_two(S, exponent_two),
                    "density bound failed at "
                    f"D0={D0},H0={H0},m0={m0},n={n},word={word},S={S}: "
                    f"3^{S} <= 2^{exponent_two}",
                )
                ratio = ratio_three_power_to_two(S, exponent_two)
                witness = TightWitness(ratio, D0, H0, m0, n, word, S)
                if tightest is None or ratio < tightest.ratio:
                    tightest = witness

    require(endpoint_count > 0 and tightest is not None, "search found no endpoints")
    return word_count, endpoint_count, tightest


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, required=True)
    parser.add_argument("--max-anchor-D", type=int, required=True)
    parser.add_argument("--max-margin", type=int, required=True)
    parser.add_argument(
        "--mutation",
        choices=("none", "constant-minus-one", "drop-endpoint-shift"),
        default="none",
    )
    args = parser.parse_args()

    print(f"M2 independent margin-bound attack at pin {PIN}")
    print(
        "bounds: "
        f"n<={args.max_n}, D0<={args.max_anchor_D}, "
        f"0<=m0<={args.max_margin}; mutation={args.mutation}"
    )

    p_lower, p_upper = certify_log_and_constant()
    print(
        "certified log2(3) bracket: "
        f"{LOG2_3_LO} < log2(3) < {LOG2_3_HI}"
    )
    print(
        "certified p* bracket: "
        f"{exact_decimal(p_lower, 16)} < p* < {exact_decimal(p_upper, 16)}"
    )

    real_checks, endpoint = check_real_all_odd_segments(args.max_n, args.mutation)
    print(
        f"true all-odd recurrence: {real_checks} shifted-bookkeeping checks; "
        f"mutation witness endpoint=(D={endpoint.D},H={endpoint.H},"
        f"C={endpoint.C},d={endpoint.d},b={endpoint.b})"
    )

    words, endpoints, tightest = exhaustive_word_attack(
        args.max_n,
        args.max_anchor_D,
        args.max_margin,
        args.mutation,
    )
    print(
        f"abstract exhaustive search: {words} distinct depth words per anchor grid, "
        f"{endpoints} supercritical endpoint instances"
    )
    print(
        "closest exact tested ratio above the density boundary: "
        f"3^{tightest.S}/2^"
        f"{tightest.S + tightest.n - tightest.m0 - 2}="
        f"{tightest.ratio}; anchor=(D0={tightest.D0},H0={tightest.H0},"
        f"m0={tightest.m0}), n={tightest.n}, word={tightest.word}"
    )
    print(
        "PASS: H shift identity, certified p* prefix, endpoint implication, "
        "and exact density inequality survived the bounded superset search"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
