#!/usr/bin/env python3
"""Independent exact-arithmetic attack harness for L581's principal implication.

Only the implication from non-eventual-periodicity plus infinite T_W to escape
of nu, S, and Psi at width W+1 is in scope.  The mechanical-word corollary is
deliberately absent.

The frozen evidence enumerates length-12 words via positive orbit realizers.
This runner works on the exponent lattice (O,N), enumerates all length-16
walks without realizing them, attacks the local crossing and cutoff identities,
and separately checks the odd-point ratio indexing on direct integer orbits.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction


ORBIT_SEEDS = (1, 3, 7, 27, 97, 871, 6171)


def shortcut_t(x: int) -> int:
    if x < 1:
        raise ValueError("T is defined only on positive integers")
    return (3 * x + 1) // 2 if x & 1 else x // 2


def exponent_walk(word: tuple[int, ...]) -> list[tuple[int, int]]:
    """Return (O(N),N), N=0..len(word), representing 3^O/2^N."""
    states = [(0, 0)]
    ones = 0
    for time, bit in enumerate(word, start=1):
        ones += bit
        states.append((ones, time))
    return states


def height_lt(left: tuple[int, int], right: tuple[int, int]) -> bool:
    o1, n1 = left
    o2, n2 = right
    return 3**o1 * 2**n2 < 3**o2 * 2**n1


def height_le_power2(state: tuple[int, int], width: int) -> bool:
    ones, time = state
    return 3**ones <= 2 ** (time + width)


def height_gt_scaled_power2(
    state: tuple[int, int], width: int, numerator: int, denominator: int
) -> bool:
    ones, time = state
    return denominator * 3**ones > numerator * 2 ** (time + width)


def lcg_words(seed: int, count: int, length: int) -> list[tuple[int, ...]]:
    state = seed & ((1 << 32) - 1)
    result: list[tuple[int, ...]] = []
    for _ in range(count):
        bits: list[int] = []
        for _ in range(length):
            state = (22695477 * state + 1) & ((1 << 32) - 1)
            bits.append((state >> 31) & 1)
        result.append(tuple(bits))
    return result


def check_walk(
    word: tuple[int, ...],
    *,
    widths: tuple[int, ...],
    cross_num: int,
    cross_den: int,
    term_denominator: int,
    width_increment: int,
) -> tuple[int, int, int, int]:
    states = exponent_walk(word)
    crossings = 0
    even_runs = 0
    terms = 0
    odd_exits = 0

    for width in widths:
        # A downward crossing of the proposed upper boundary must land above
        # the lower boundary.  This local formulation implies Lemma 1.
        for time in range(len(word)):
            above = height_gt_scaled_power2(
                states[time], width, cross_num, cross_den
            )
            after_above = height_gt_scaled_power2(
                states[time + 1], width, cross_num, cross_den
            )
            if above and not after_above:
                if height_le_power2(states[time + 1], width):
                    raise AssertionError(
                        "crossing skipped band at "
                        f"word={word},W={width},time={time},"
                        f"factor={cross_num}/{cross_den}"
                    )
                crossings += 1

        # From a tame time, an all-even run cannot increase A before its next
        # odd letter.
        for start in range(len(word)):
            if not height_le_power2(states[start], width):
                continue
            next_odd = next(
                (j for j in range(start, len(word)) if word[j] == 1),
                None,
            )
            if next_odd is not None:
                if height_lt(states[start], states[next_odd]):
                    raise AssertionError(
                        f"even-run increase at word={word},start={start}"
                    )
                even_runs += 1

        # Case 1b's exact width spend at every odd tame time.
        for time, bit in enumerate(word):
            if bit and height_le_power2(states[time], width):
                if not height_le_power2(
                    states[time + 1], width + width_increment
                ):
                    raise AssertionError(
                        "odd tame exit missed target width at "
                        f"word={word},W={width},time={time},"
                        f"increment={width_increment}"
                    )
                odd_exits += 1

    # Every counted supercritical term A(N)/(d*A(j)) must exceed 1/3.
    for endpoint in range(1, len(states)):
        o_n, n_n = states[endpoint]
        for position in range(endpoint):
            if word[position] != 1:
                continue
            if height_lt(states[position], states[endpoint]):
                o_j, n_j = states[position]
                left = 3 * 3**o_n * 2**n_j
                right = term_denominator * 3**o_j * 2**n_n
                if left <= right:
                    raise AssertionError(
                        "supercritical term lost >1/3 at "
                        f"word={word},j={position},N={endpoint},"
                        f"denominator={term_denominator}"
                    )
                terms += 1
    return crossings, even_runs, terms, odd_exits


def check_abstract_cases(length: int) -> tuple[int, int, int]:
    # Case 1a: alternating exact low/high values; high endpoints harvest all
    # earlier lows.
    seq_1a = [
        Fraction(1, 2) if index % 2 == 0 else Fraction(1)
        for index in range(length)
    ]
    harvest_1a = [
        sum(1 for prior in seq_1a[:index] if prior < seq_1a[index])
        for index in range(length)
        if seq_1a[index] == 1
    ]
    if harvest_1a[-1] <= harvest_1a[0]:
        raise AssertionError("case 1a harvest did not grow")

    # Case 1b: a_i -> 1 from below. Odd exits (3/2)a_i dominate an
    # eventually growing inventory of earlier a_k.
    seq_1b = [Fraction(index + 1, index + 2) for index in range(length)]
    harvest_1b = [
        sum(
            1
            for prior in seq_1b[: index + 1]
            if prior < Fraction(3, 2) * seq_1b[index]
        )
        for index in range(length)
    ]
    if harvest_1b[-1] != length:
        raise AssertionError("case 1b eventual inventory was not harvested")

    # Case 2a: a_i -> 0 and endpoints in the width difference sit above all
    # a_i; their counts grow exactly with the available inventory.
    seq_2a = [Fraction(1, index + 2) for index in range(length)]
    endpoints = [Fraction(3, 2)] * length
    harvest_2a = [
        sum(1 for prior in seq_2a[: index + 1] if prior < endpoints[index])
        for index in range(length)
    ]
    if harvest_2a[-1] != length:
        raise AssertionError("case 2a inventory was not harvested")
    return harvest_1a[-1], harvest_1b[-1], harvest_2a[-1]


def check_ratio_bridge(steps: int, bridge_shift: int) -> int:
    checks = 0
    for seed in ORBIT_SEEDS:
        values: list[int] = []
        seen: set[int] = set()
        x = seed
        for _ in range(steps):
            if x in seen:
                break
            seen.add(x)
            values.append(x)
            x = shortcut_t(x)
        odd_times = [i for i, value in enumerate(values) if value & 1]
        if not odd_times:
            continue
        first = odd_times[0]
        for odd_index, time in enumerate(odd_times):
            if time < first:
                continue
            elapsed = time - first + bridge_shift
            ones = sum(1 for value in values[first : time + bridge_shift] if value & 1)
            # At the p-th odd value, the multiplier before taking that odd
            # step is exactly 3^p/2^(elapsed).
            if (ones, elapsed) != (odd_index, time - first):
                raise AssertionError(
                    "odd-point multiplier/R index seam at "
                    f"seed={seed},p={odd_index},time={time},"
                    f"got=({ones},{elapsed}),"
                    f"want=({odd_index},{time-first})"
                )
            checks += 1
    return checks


def nu_at(word: tuple[int, ...], states: list[tuple[int, int]], endpoint: int) -> int:
    return sum(
        1
        for position in range(endpoint)
        if word[position] == 1 and height_lt(states[position], states[endpoint])
    )


def periodic_fence(periods: int, allow_periodic: bool) -> tuple[int, int]:
    word = tuple((1, 0) * periods)  # actual positive orbit 1 <-> 2
    states = exponent_walk(word)
    width = 1
    tame = [
        endpoint
        for endpoint in range(1, len(states))
        if height_le_power2(states[endpoint], width)
    ]
    maximum = max(nu_at(word, states, endpoint) for endpoint in tame)
    if allow_periodic:
        raise AssertionError(
            "dropping non-eventual-periodicity admits the positive cycle "
            f"(10)^inf: tame-endpoints={len(tame)},max-nu={maximum}"
        )
    return len(tame), maximum


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--exhaustive-length", type=int, default=16)
    parser.add_argument("--sample-count", type=int, default=37)
    parser.add_argument("--sample-length", type=int, default=193)
    parser.add_argument("--seed", type=int, default=58120260730)
    parser.add_argument("--cross-num", type=int, default=2)
    parser.add_argument("--cross-den", type=int, default=1)
    parser.add_argument("--term-denominator", type=int, default=3)
    parser.add_argument("--width-increment", type=int, default=1)
    parser.add_argument("--allow-periodic", action="store_true")
    parser.add_argument("--bridge-shift", type=int, default=0)
    return parser.parse_args()


def require_bounds(args: argparse.Namespace) -> None:
    if not 1 <= args.exhaustive_length <= 20:
        raise ValueError("--exhaustive-length must lie in [1,20]")
    if not 0 <= args.sample_count <= 100:
        raise ValueError("--sample-count must lie in [0,100]")
    if not 1 <= args.sample_length <= 500:
        raise ValueError("--sample-length must lie in [1,500]")
    if args.cross_num <= args.cross_den or args.cross_den <= 0:
        raise ValueError("crossing factor must exceed 1")
    if not 1 <= args.term_denominator <= 10:
        raise ValueError("--term-denominator must lie in [1,10]")
    if args.width_increment not in (0, 1):
        raise ValueError("--width-increment must be 0 or 1")
    if args.bridge_shift not in (0, 1):
        raise ValueError("--bridge-shift must be 0 or 1")


def run(args: argparse.Namespace) -> None:
    require_bounds(args)
    widths = (0, 1)
    path_count = 1 << args.exhaustive_length
    totals = [0, 0, 0, 0]
    for mask in range(path_count):
        word = tuple(
            (mask >> position) & 1
            for position in range(args.exhaustive_length)
        )
        row = check_walk(
            word,
            widths=widths,
            cross_num=args.cross_num,
            cross_den=args.cross_den,
            term_denominator=args.term_denominator,
            width_increment=args.width_increment,
        )
        totals = [left + right for left, right in zip(totals, row)]

    seeded_words = lcg_words(
        args.seed, args.sample_count, args.sample_length
    )
    for word in seeded_words:
        row = check_walk(
            word,
            widths=widths,
            cross_num=args.cross_num,
            cross_den=args.cross_den,
            term_denominator=args.term_denominator,
            width_increment=args.width_increment,
        )
        totals = [left + right for left, right in zip(totals, row)]

    print(
        "L581 WALK PASS -- "
        f"exhaustive-paths={path_count} at length={args.exhaustive_length}, "
        f"seeded-paths={len(seeded_words)} at length={args.sample_length}, "
        f"seed={args.seed}; crossings={totals[0]}, even-runs={totals[1]}"
    )
    print(
        "L581 TERM/WIDTH PASS -- "
        f"supercritical-terms={totals[2]}, odd-tame-exits={totals[3]}, "
        f"term-denominator={args.term_denominator}, "
        f"width-increment={args.width_increment}"
    )

    case_counts = check_abstract_cases(80)
    print(
        "L581 CASE PASS -- exact terminal harvest counts "
        f"case1a/case1b/case2a={case_counts[0]}/{case_counts[1]}/{case_counts[2]}"
    )

    bridge_checks = check_ratio_bridge(600, args.bridge_shift)
    print(
        "L581 BRIDGE PASS -- "
        f"odd-point A=R index identities={bridge_checks}, "
        f"seeds={len(ORBIT_SEEDS)}, bridge-shift={args.bridge_shift}"
    )

    tame_count, max_nu = periodic_fence(400, args.allow_periodic)
    print(
        "L581 PERIODIC-FENCE PASS -- positive cycle (10)^inf has "
        f"tame-endpoints={tame_count}, max-nu={max_nu}, and is excluded "
        "by the non-eventual-periodicity hypothesis"
    )
    print(
        "L581 FAILING INPUTS -- --cross-num=3 --cross-den=2; "
        "--term-denominator=4; --width-increment=0; --allow-periodic; "
        "--bridge-shift=1"
    )
    print(
        "L581 OVERALL PASS -- no local multiplier, crossing, term, "
        "width, case-count, or odd-point-index counterexample in the "
        "bounded domain"
    )


def main() -> int:
    args = parse_args()
    try:
        run(args)
    except (AssertionError, ValueError) as exc:
        print(f"L581 FAIL -- {exc}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
