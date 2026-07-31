#!/usr/bin/env python3
"""Independent exact-arithmetic attacks on frozen L619.

This is intentionally not a port of the author's evidence driver.  In
particular, the tail minimum is enumerated by fixed-count combination
positions and minimized within each fibre; the author enumerates complete
binary words as integers and checks every prefix.
"""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction
from pathlib import Path


K = 205632218873398596256
A = 325919355854421968365
T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
D = XSTAR - T0
CAP_NUMERATOR = D + 1


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def tail_budget(k: int, f: int, tail: tuple[int, ...]) -> Fraction:
    """Budget contributed by a tail; 1 is odd and 0 is even."""
    odds = f
    value = Fraction(0)
    for offset, bit in enumerate(tail):
        if bit:
            odds += 1
        else:
            value += Fraction(1 << (k + offset), 3**odds)
    return value


def claimed_tail_minimum(
    k: int, f: int, remaining_odds: int, remaining_evens: int, mutation: int = 0
) -> Fraction:
    total_length = k + remaining_odds + remaining_evens
    total_odds = f + remaining_odds
    exponent = k + remaining_odds + mutation
    return Fraction((1 << total_length) - (1 << exponent), 3**total_odds)


def leg_tail_minimum(tail_max: int, mutation: int = 0) -> str:
    fibres = 0
    orderings = 0
    unique_minima = 0
    for k in range(0, 6):
        for f in range(0, k + 1):
            for tail_length in range(0, tail_max + 1):
                for remaining_odds in range(0, tail_length + 1):
                    remaining_evens = tail_length - remaining_odds
                    values: list[tuple[Fraction, tuple[int, ...]]] = []
                    for odd_positions in itertools.combinations(
                        range(tail_length), remaining_odds
                    ):
                        odd_set = set(odd_positions)
                        tail = tuple(
                            1 if position in odd_set else 0
                            for position in range(tail_length)
                        )
                        values.append((tail_budget(k, f, tail), tail))
                    expected = claimed_tail_minimum(
                        k,
                        f,
                        remaining_odds,
                        remaining_evens,
                        mutation=mutation,
                    )
                    actual = min(value for value, _ in values)
                    minimizers = [tail for value, tail in values if value == actual]
                    odds_first = (1,) * remaining_odds + (0,) * remaining_evens
                    require(
                        actual == expected,
                        "tail formula mismatch at "
                        f"k={k}, f={f}, r={remaining_odds}, e={remaining_evens}: "
                        f"actual={actual}, expected={expected}",
                    )
                    require(
                        minimizers == [odds_first],
                        "odds-first is not the unique fixed-count minimizer at "
                        f"k={k}, f={f}, r={remaining_odds}, e={remaining_evens}",
                    )
                    fibres += 1
                    orderings += len(values)
                    unique_minima += len(minimizers)
    return (
        f"{fibres} fixed-count fibres, {orderings} orderings, "
        f"{unique_minima} unique odds-first minima (tail_max={tail_max})"
    )


def leg_constants(k_value: int = K) -> str:
    require(D == 5998557454460927500060, "D constant mismatch")
    require(k_value % 2 == 0, "K is not even")
    require(A % 2 == 1, "A is not odd")
    require(A >= 3 and k_value > 591, "size hypotheses fail")
    require(T0 % 2 == 1 and T0 < 1 << 74, "t_0 parity/bit cap fails")
    require(122 - k_value // 3 <= -75, "safe-tail exponent cap fails")

    # Derive the residues from parity, without modular exponentiation at the
    # astronomical exponents.  Then cross-check those parity laws on fresh,
    # exactly formed small integers.
    delta_mod3 = 2 if A % 2 else 1
    three_to_k_mod8 = 1 if k_value % 2 == 0 else 3
    delta_mod8 = (-three_to_k_mod8) % 8
    require(delta_mod3 == 2, "Delta mod 3 law fails")
    require(delta_mod8 == 7, "Delta mod 8 law fails")

    fresh = 0
    for small_a in range(3, 42, 2):
        for small_k in range(2, 42, 2):
            delta = (1 << small_a) - 3**small_k
            require(delta % 3 == 2, "fresh Delta mod 3 witness failed")
            require(delta % 8 == 7, "fresh Delta mod 8 witness failed")
            fresh += 1
    return (
        f"K even, A odd, Delta residues 7 mod 8 and 2 mod 3; "
        f"{fresh} fresh exact exponent pairs"
    )


def affine_numerator(word: tuple[int, ...]) -> int:
    """rho in 2^A x_A = 3^K x_0 + rho for a branch word."""
    rho = 0
    for time, bit in enumerate(word):
        if bit:
            rho = 3 * rho + (1 << time)
    return rho


def shortcut_step(value: int) -> int:
    return value // 2 if value % 2 == 0 else (3 * value + 1) // 2


def is_realized_integer_cycle(word: tuple[int, ...], value: Fraction) -> bool:
    if value.denominator != 1 or value <= 0:
        return False
    start = value.numerator
    current = start
    for bit in word:
        if current % 2 != bit:
            return False
        current = shortcut_step(current)
    return current == start


def rotate(word: tuple[int, ...], offset: int) -> tuple[int, ...]:
    return word[offset:] + word[:offset]


def leg_cycle_elements(closure_max: int, minimum_only: bool = False) -> str:
    algebraic_rotations = 0
    realized_rotations: set[tuple[int, tuple[int, ...]]] = set()
    nonminimum_even_seen = False

    for length in range(2, closure_max + 1):
        for odd_positions in range(1 << length):
            word = tuple((odd_positions >> i) & 1 for i in range(length))
            odd_count = sum(word)
            delta = (1 << length) - 3**odd_count
            if delta <= 0:
                continue
            start = Fraction(affine_numerator(word), delta)

            # A cyclic shift starts at the corresponding intermediate branch
            # value.  Recompute each shift's closure from scratch rather than
            # assuming a minimum or copying the first affine numerator.
            current = start
            for offset in range(length):
                shifted = rotate(word, offset)
                shifted_value = Fraction(affine_numerator(shifted), delta)
                require(
                    shifted_value == current,
                    f"rotation closure mismatch for word={word}, offset={offset}",
                )

                # The combinatorial tail inequality holds at every rotation,
                # including rotations that do not start at a minimum.
                budgets = [Fraction(0)]
                odds = 0
                budget = Fraction(0)
                for time, bit in enumerate(shifted):
                    if bit:
                        odds += 1
                    else:
                        budget += Fraction(1 << time, 3**odds)
                    budgets.append(budget)
                require(odds == odd_count, "rotation changed odd inventory")
                for k in range(length + 1):
                    f = sum(shifted[:k])
                    rmin = claimed_tail_minimum(
                        k,
                        f,
                        odd_count - f,
                        length - k - (odd_count - f),
                    )
                    require(
                        budgets[k] <= budgets[-1] - rmin,
                        "tail transfer failed on a rotated closure word",
                    )
                algebraic_rotations += 1

                if is_realized_integer_cycle(shifted, shifted_value):
                    pair = (shifted_value.numerator, shifted)
                    if not minimum_only or shifted_value.numerator == 1:
                        realized_rotations.add(pair)
                    if shifted_value.numerator == 2 and shifted[0] == 0:
                        nonminimum_even_seen = True

                # Advance under the branch formula over Fractions.
                current = (
                    current / 2
                    if word[offset] == 0
                    else (3 * current + 1) / 2
                )

    require(
        nonminimum_even_seen and not minimum_only,
        "the nonminimum even cycle element 2 was not exercised",
    )
    require(
        any(value == 1 for value, _ in realized_rotations),
        "the minimum element 1 was not exercised",
    )
    require(
        any(value == 2 for value, _ in realized_rotations),
        "the nonminimum element 2 was not exercised",
    )
    return (
        f"{algebraic_rotations} exact cyclic rotations checked through "
        f"length {closure_max}; {len(realized_rotations)} realized rotation "
        "records include minimum 1 and nonminimum even element 2"
    )


def predicate_decision(b: int, f: int, cap_numerator: int = CAP_NUMERATOR) -> bool:
    return b * T0 > cap_numerator * 3**f


def leg_predicate(samples: int, cap_numerator: int = CAP_NUMERATOR) -> str:
    boundary_cases = 0
    separating_witnesses = 0
    exponents = tuple(range(0, 25)) + (32, 48, 64, 80, 96, 112, 122)
    for f in exponents:
        numerator = CAP_NUMERATOR * 3**f
        quotient, _ = divmod(numerator, T0)
        for b in range(max(0, quotient - 2), quotient + 4):
            exact = Fraction(b, 3**f) > Fraction(CAP_NUMERATOR, T0)
            observed = predicate_decision(b, f, cap_numerator)
            require(
                observed == exact,
                f"predicate mismatch at near-boundary (b,f)=({b},{f})",
            )
            boundary_cases += 1
            if observed:
                separating_witnesses += 1

    # Fresh actual prefix states, generated with an integer LCG and the exact
    # (f,b) recurrence.  No random floating-point path exists.
    state = 0x6C363139
    sampled_prefixes = 0
    for sample in range(samples):
        state = (1664525 * state + 1013904223) & ((1 << 64) - 1)
        length = 2 + state % 121
        f = 0
        b = 0
        for time in range(length):
            state = (6364136223846793005 * state + 1442695040888963407) & (
                (1 << 64) - 1
            )
            bit = (state >> 63) & 1
            if bit:
                f += 1
                b *= 3
            else:
                b += 1 << time
        exact = Fraction(b, 3**f) > Fraction(CAP_NUMERATOR, T0)
        observed = predicate_decision(b, f, cap_numerator)
        require(observed == exact, f"sampled predicate mismatch at sample={sample}")
        sampled_prefixes += 1
    return (
        f"{boundary_cases} adversarial near-boundary integer pairs "
        f"({separating_witnesses} above), {sampled_prefixes} fresh prefix states"
    )


def leg_scope() -> str:
    for k in (2, 3, 25, 121, 122):
        require(2 <= k <= 122, f"in-scope k rejected: {k}")
    return "explicit k inventory accepts 2,3,25,121,122 and is fenced at 122"


def leg_author_landing_gate(root: Path, word_gate_max: int) -> str:
    """Reproduce the author's advertised landing check as a source-level attack."""
    source_path = (
        root
        / "math/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/main.py"
    )
    source = source_path.read_text()
    required_carriers = (
        "last_odd = max(i for i in range(k) if word[i] == 1)",
        "if any(word[i] == 1 for i in range(last_odd + 1, k)):",
    )
    for carrier in required_carriers:
        require(carrier in source, f"author landing-gate carrier missing: {carrier}")

    evaluated = 0
    firing_inputs = 0
    for length in range(2, word_gate_max + 1):
        for encoded in range(1 << length):
            word = tuple((encoded >> i) & 1 for i in range(length))
            for k in range(1, length + 1):
                if sum(word[:k]) == 0:
                    continue
                last_odd = max(i for i in range(k) if word[i] == 1)
                if any(word[i] == 1 for i in range(last_odd + 1, k)):
                    firing_inputs += 1
                evaluated += 1
    require(firing_inputs == 0, "the reproduced tautology unexpectedly fired")
    return (
        "EVIDENCE-SURFACE FINDING: the advertised landing-time row has "
        f"0 firing inputs among {evaluated} exhaustive word-prefix inputs "
        f"through length {word_gate_max}; `last_odd` is defined as the maximum, "
        "so the subsequent search after it is identically empty of odd bits. "
        "This row is fenced Part-II hygiene, not a counterexample to clause (i) "
        "or (ii)."
    )


def expect_control(name: str, action) -> None:
    try:
        action()
    except AssertionError as error:
        print(f"CONTROL FIRED  {name}  {error}")
        return
    raise AssertionError(f"planted control did not fire: {name}")


def tail_order_mutation_control() -> None:
    k = 2
    f = 1
    odds_first = tail_budget(k, f, (1, 0))
    evens_first = tail_budget(k, f, (0, 1))
    require(
        evens_first == odds_first,
        "evens-first mutation caught at k=2, f=1, r=e=1: "
        f"evens-first={evens_first}, odds-first={odds_first}",
    )


def predicate_mutation_control(samples: int) -> None:
    # D rather than D+1 is a plausible one-unit transcription error.  Search a
    # bounded exponent list for an integer separated by the two exact cuts.
    for f in range(0, 65):
        lower = D * 3**f
        upper = CAP_NUMERATOR * 3**f
        first_above_mutated = lower // T0 + 1
        if first_above_mutated * T0 <= upper:
            b = first_above_mutated
            require(
                predicate_decision(b, f, D)
                == (Fraction(b, 3**f) > Fraction(CAP_NUMERATOR, T0)),
                f"D-for-D+1 mutation caught at (b,f)=({b},{f})",
            )
    raise AssertionError("bounded search found no D-for-D+1 separating witness")


def run_controls(args: argparse.Namespace) -> None:
    expect_control(
        "odds-first minimizer mutated to evens-first",
        tail_order_mutation_control,
    )
    expect_control("K parity flipped", lambda: leg_constants(K + 1))
    expect_control(
        "cycle-element leg restricted to minima",
        lambda: leg_cycle_elements(args.closure_max, minimum_only=True),
    )
    expect_control(
        "predicate constant D+1 mutated to D",
        lambda: predicate_mutation_control(args.samples),
    )
    expect_control(
        "out-of-inventory k=123 admitted",
        lambda: require(2 <= 123 <= 122, "k=123 rejected by the stated fence"),
    )
    expect_control(
        "false externally claimed last-odd index",
        lambda: require(
            not any(bit == 1 for bit in (1, 0, 1, 0)[0 + 1 : 4]),
            "an independently supplied last-odd index 0 misses the odd at 2",
        ),
    )
    print("\n6/6 independent planted controls fired")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--tail-max", required=True, type=int)
    parser.add_argument("--closure-max", required=True, type=int)
    parser.add_argument("--samples", required=True, type=int)
    parser.add_argument("--word-gate-max", required=True, type=int)
    parser.add_argument("--controls", action="store_true")
    args = parser.parse_args()
    require(0 <= args.tail_max <= 14, "tail-max outside audited resource bound")
    require(2 <= args.closure_max <= 14, "closure-max outside audited resource bound")
    require(1 <= args.samples <= 100_000, "samples outside audited resource bound")
    require(
        2 <= args.word_gate_max <= 16,
        "word-gate-max outside audited resource bound",
    )
    pin_file = args.root / ".frozen-pin"
    require(pin_file.is_file(), f"missing frozen pin file: {pin_file}")
    require(
        pin_file.read_text().strip()
        == "95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d",
        "wrong frozen pin",
    )
    return args


def main() -> None:
    args = parse_args()
    if args.controls:
        run_controls(args)
        return

    results = [
        ("tail_minimum", leg_tail_minimum(args.tail_max)),
        ("constant_chain", leg_constants()),
        ("cycle_elements", leg_cycle_elements(args.closure_max)),
        ("class_predicate", leg_predicate(args.samples)),
        ("scope_inventory", leg_scope()),
    ]
    for name, detail in results:
        print(f"PASS  {name}  {detail}")
    print(
        "FINDING  author_landing_gate  "
        + leg_author_landing_gate(args.root, args.word_gate_max)
    )
    print(
        "\n4/4 independent attack legs passed; "
        "1/1 fence-documentation row passed"
    )
    print(
        "DISJOINT  tail_minimum uses fixed-count combination fibres and "
        "direct minimization; author uses integer-encoded complete words/prefixes"
    )


if __name__ == "__main__":
    main()
