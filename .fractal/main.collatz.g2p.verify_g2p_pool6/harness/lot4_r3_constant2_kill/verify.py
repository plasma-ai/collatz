#!/usr/bin/env python3
"""Independent exact-arithmetic attack on the frozen R3 §§1--3.

The author gate uses one random macro-word, fixed-width 2-adic truncations,
randomly constructed Cantor-set points, and selected multiplicative cosets.
This verifier instead uses:

* exhaustive true-recurrence depth prefixes and exact ``Fraction`` identities;
* exhaustive finite residue-set equality for the sustaining set; and
* the complete rational-tail digit automaton for every denominator ``3^v``
  inside the command-line bound.

No author module is imported or executed here.  Every logical comparison uses
Python integers or ``fractions.Fraction``; there are no floats.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import gcd


PIN = "2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50"


class VerificationFailure(AssertionError):
    """A red-capable harness leg rejected the tested statement."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationFailure(message)


def divide_by_two_mod_odd(value: int, modulus: int, times: int) -> int:
    """Divide a residue by 2 repeatedly, without modular inversion."""
    residue = value % modulus
    for _ in range(times):
        if residue & 1:
            residue += modulus
        residue //= 2
    return residue


def canonical_b(C: int, D: int, H: int) -> int:
    modulus = 3**D
    b = divide_by_two_mod_odd(C, modulus, H)
    require(0 < b < modulus, f"noncanonical representative b={b} mod {modulus}")
    return b


@dataclass(frozen=True)
class State:
    D: int
    H: int
    C: int
    d: int
    b: int


def initial_state(word: tuple[int, ...]) -> State:
    require(len(word) >= 2, "a filed state needs at least two depth letters")
    d0, d1 = word[:2]
    D = d0
    H = 1 + d1
    C = 1
    state = State(D, H, C, d1, canonical_b(C, D, H))
    for d_next in word[2:]:
        state = advance_true(state, d_next)
    return state


def advance_true(state: State, d_next: int) -> State:
    require(d_next in (1, 2), f"depth outside the filed inventory: {d_next}")
    D_next = state.D + state.d
    H_next = state.H + 1 + d_next
    C_next = 3**state.d * state.C + (1 << state.H)
    return State(
        D_next,
        H_next,
        C_next,
        d_next,
        canonical_b(C_next, D_next, H_next),
    )


def residue_of_fraction(value: Fraction, modulus: int) -> int:
    require(modulus > 0 and modulus & (modulus - 1) == 0, "modulus not a 2-power")
    require(value.denominator & 1 == 1, "fraction is not a 2-adic integer")
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def v2_nonzero(value: int) -> int:
    require(value != 0, "v2(0) is not used by this harness")
    value = abs(value)
    return (value & -value).bit_length() - 1


@dataclass(frozen=True)
class UCounts:
    source_states: int
    child_hops: int
    odd_sources: int
    forced_sources: int
    forced_max_run: int
    forced_cap_survivors: int


@dataclass(frozen=True)
class TwinCounterexample:
    checked_states: int
    word: tuple[int, ...]
    u_plus: Fraction
    u_minus: Fraction
    page_rhs: Fraction
    correct_rhs: Fraction


def check_twin_scope_formula(max_word_length: int) -> TwinCounterexample:
    """Exhibit the false twin identity asserted in the frozen §3 scope bullet."""
    checked = 0
    first: TwinCounterexample | None = None
    for length in range(2, max_word_length + 1):
        for word in product((1, 2), repeat=length):
            state = initial_state(word)
            P_N = 3**state.D
            P_next = 3 ** (state.D + state.d)
            b_minus = P_N - state.b
            require(
                0 < b_minus < P_N,
                f"twin representative left its range at word={word}",
            )
            A_plus = 3**state.d * state.b + 1
            A_minus = 3**state.d * b_minus - 1
            u_plus = Fraction(-A_plus, P_next)
            u_minus = Fraction(-A_minus, P_next)

            correct_rhs = -1 - u_plus
            page_rhs = -u_plus - Fraction(2, P_next)
            require(
                u_minus == correct_rhs,
                f"correct twin algebra failed internally at word={word}",
            )
            require(
                u_minus != page_rhs,
                f"frozen page's twin formula unexpectedly held at word={word}",
            )
            require(
                residue_of_fraction(u_minus, 2)
                != residue_of_fraction(page_rhs, 2),
                f"twin formula happened to agree modulo 2 at word={word}",
            )
            checked += 1
            if first is None:
                first = TwinCounterexample(
                    checked,
                    word,
                    u_plus,
                    u_minus,
                    page_rhs,
                    correct_rhs,
                )

    require(first is not None, "no state was available for the twin attack")
    return TwinCounterexample(
        checked,
        first.word,
        first.u_plus,
        first.u_minus,
        first.page_rhs,
        first.correct_rhs,
    )


def check_shift_coordinate(
    max_word_length: int,
    forced_run_cap: int,
    mutation: str,
) -> UCounts:
    """Re-derive U0--U3 over every true prefix in the finite word inventory."""
    require(max_word_length >= 2, "max-word-length must be at least 2")
    require(forced_run_cap >= 1, "forced-run-cap must be positive")

    source_states = 0
    child_hops = 0
    odd_sources = 0
    forced_sources = 0
    forced_max_run = 0
    forced_cap_survivors = 0

    for length in range(2, max_word_length + 1):
        for word in product((1, 2), repeat=length):
            state = initial_state(word)
            source_states += 1

            M = state.D + state.d
            A = 3**state.d * state.b + 1
            P_next = 3**M
            u = Fraction(-A, P_next)

            # U0, including the stated parity equivalence.
            require(
                v2_nonzero(u.numerator) == v2_nonzero(A),
                f"U0 valuation failed at word={word}",
            )
            require(
                (residue_of_fraction(u, 2) == 0) == (state.b & 1 == 1),
                f"U0 parity failed at word={word}, state={state}",
            )

            if state.b & 1:
                odd_sources += 1

            for d_next in (1, 2):
                e = 1 + d_next
                destination = advance_true(state, d_next)
                j = residue_of_fraction(u, 1 << e)
                shifted = (u - j) / (1 << e)

                # U1: both the correction and the *integer*, canonical quotient.
                require(
                    0 <= j < (1 << e)
                    and (A + j * P_next) % (1 << e) == 0,
                    f"U1 correction failed at word={word}, d_next={d_next}",
                )
                require(
                    Fraction(destination.b, 1) == -P_next * shifted,
                    "U1 quotient failed at "
                    f"word={word}, d_next={d_next}, j={j}, "
                    f"destination={destination}",
                )
                require(
                    0 < destination.b < P_next,
                    f"U1 range failed at word={word}, d_next={d_next}",
                )

                # U2: bit e of the exact 2-adic rational.
                lifted = residue_of_fraction(u, 1 << (e + 1))
                require(
                    ((lifted >> e) & 1) == (destination.b & 1),
                    f"U2 parity read failed at word={word}, d_next={d_next}",
                )

                # U3, as an equality in Q embedded in Z_2, not a truncated
                # congruence.  The mutation flips the load-bearing sign.
                u_destination = Fraction(
                    -(3**destination.d * destination.b + 1),
                    3 ** (destination.D + destination.d),
                )
                renewal_term = Fraction(1, 3 ** (destination.D + destination.d))
                if mutation == "renewal-plus":
                    renewal_expected = shifted + renewal_term
                else:
                    renewal_expected = shifted - renewal_term
                require(
                    u_destination == renewal_expected,
                    "U3 renewal failed at explicit input "
                    f"word={word}, d_next={d_next}: "
                    f"{u_destination} != {renewal_expected}",
                )
                child_hops += 1

            # Structurally disjoint attack: from each actual odd canonical
            # representative, force true depth-2 integer recurrence rather than
            # constructing a 2-adic predecessor.
            if state.b & 1:
                forced_sources += 1
                forced_state = state
                forced_u = u
                run = 0
                for _ in range(forced_run_cap):
                    coordinate_allows = (residue_of_fraction(forced_u, 16) >> 3) & 1
                    next_state = advance_true(forced_state, 2)
                    integer_allows = next_state.b & 1
                    require(
                        coordinate_allows == integer_allows,
                        "forward integer/coordinate disagreement at "
                        f"word={word}, run={run}, state={forced_state}",
                    )
                    if not integer_allows:
                        break
                    run += 1
                    forced_state = next_state
                    j3 = residue_of_fraction(forced_u, 8)
                    forced_u = (forced_u - j3) / 8 - Fraction(
                        1, 3 ** (forced_state.D + forced_state.d)
                    )
                else:
                    forced_cap_survivors += 1
                forced_max_run = max(forced_max_run, run)

    return UCounts(
        source_states,
        child_hops,
        odd_sources,
        forced_sources,
        forced_max_run,
        forced_cap_survivors,
    )


def inv3_power(exponent: int, bits: int) -> int:
    require(bits >= 1, "at least one residue bit is required")
    modulus = 1 << bits
    return pow(3**exponent, -1, modulus)


def pure2_residue_step(u: int, M: int, bits: int) -> tuple[int, int, int]:
    require(bits >= 4, "a depth-2 availability read needs four bits")
    next_bits = bits - 3
    next_M = M + 2
    next_u = ((u >> 3) - inv3_power(next_M, next_bits)) % (1 << next_bits)
    return next_u, next_M, next_bits


def sustaining_residue(u: int, M: int, bits: int, s: int) -> bool:
    for _ in range(s):
        if ((u >> 3) & 1) == 0:
            return False
        u, M, bits = pure2_residue_step(u, M, bits)
    return True


def base8_low_digit_count(u: int, M: int, bits: int, cap: int) -> int:
    modulus = 1 << bits
    offset = 8 * inv3_power(M, bits) % modulus
    y = (u - offset) % modulus
    require(y & 1 == 0, f"C3 y is not even at u={u}, M={M}")
    half = y >> 1
    for k in range(cap):
        if ((half >> (3 * k)) & 7) > 3:
            return k
    return cap


def predicted_sustaining_set(M: int, s: int, mutation: str) -> set[int]:
    bits = 3 * s + 1
    modulus = 1 << bits
    offset_exponent = M + 2 if mutation == "offset-m-plus-two" else M
    offset = 8 * inv3_power(offset_exponent, bits) % modulus
    values: set[int] = set()
    for digits in product((0, 1, 2, 3), repeat=s):
        sigma = sum(digit << (3 * k) for k, digit in enumerate(digits))
        values.add((offset + 2 * sigma) % modulus)
    return values


@dataclass(frozen=True)
class CCounts:
    reverse_pairs: int
    finite_residues: int
    sustaining_residues: int
    capital_states: int
    fixed_points: int


def check_sustaining_set(max_M: int, max_s: int, mutation: str) -> CCounts:
    """Exhaust finite residue classes in the opposite direction to the author."""
    require(max_M >= 0, "max-M must be nonnegative")
    require(max_s >= 2, "max-sustain-depth must be at least 2")

    reverse_pairs = 0
    finite_residues = 0
    sustaining_total = 0
    capital_states = 0
    fixed_points = 0

    # C1 one-hop reverse range and injectivity, exhaustive at a fixed precision.
    reverse_bits = 13
    predecessor_modulus = 1 << reverse_bits
    child_bits = reverse_bits - 3
    child_modulus = 1 << child_bits
    target = {
        u
        for u in range(0, predecessor_modulus, 2)
        if ((u >> 3) & 1) == 1
    }
    for M in range(0, max_M + 1):
        correction = inv3_power(M + 2, child_bits)
        image: dict[int, tuple[int, int]] = {}
        for u_child in range(0, child_modulus, 2):
            for r in (0, 2, 4, 6):
                u = (8 * (u_child + correction) + r) % predecessor_modulus
                require(u not in image, f"C1 reverse map collision at M={M}, u={u}")
                image[u] = (u_child, r)
                stepped, _next_M, _next_bits = pure2_residue_step(
                    u, M, reverse_bits
                )
                require(
                    stepped == u_child,
                    f"C1 reverse map misses its child at M={M}, u={u}",
                )
                reverse_pairs += 1
        require(
            set(image) == target,
            f"C1 reverse range failed at M={M}",
        )

    # C1 finite-depth iff and C3 capital, both by exhaustive truth-table
    # enumeration rather than sampled construction.
    for M in range(0, max_M + 1):
        for s in range(1, max_s + 1):
            bits = 3 * s + 1
            modulus = 1 << bits
            actual = {
                u
                for u in range(0, modulus, 2)
                if sustaining_residue(u, M, bits, s)
            }
            predicted = predicted_sustaining_set(M, s, mutation)
            finite_residues += modulus // 2
            sustaining_total += len(actual)
            if actual != predicted:
                witness = min(actual ^ predicted)
                require(
                    False,
                    "C1 sustaining-set equality failed at explicit input "
                    f"M={M}, s={s}, u={witness}: "
                    f"actual={witness in actual}, predicted={witness in predicted}",
                )
            require(
                len(actual) == 4**s,
                f"C1 cardinality failed at M={M}, s={s}: {len(actual)}",
            )

        bits = 3 * max_s + 1
        modulus = 1 << bits
        for u in range(0, modulus, 2):
            iterative = 0
            work_u, work_M, work_bits = u, M, bits
            while iterative < max_s and sustaining_residue(
                work_u, work_M, work_bits, 1
            ):
                work_u, work_M, work_bits = pure2_residue_step(
                    work_u, work_M, work_bits
                )
                iterative += 1
            digit_count = base8_low_digit_count(u, M, bits, max_s)
            require(
                iterative == digit_count,
                "C3 capital mismatch at explicit input "
                f"M={M}, u={u}: iteration={iterative}, digits={digit_count}",
            )
            capital_states += 1

        # C2 as an exact rational identity plus the exact valuation.
        fixed = Fraction(8, 3**M)
        require(
            residue_of_fraction(fixed, 16) == 8,
            f"C2 fixed point lacks exact valuation 3 at M={M}",
        )
        shifted = fixed / 8
        destination = shifted - Fraction(1, 3 ** (M + 2))
        require(
            destination == Fraction(8, 3 ** (M + 2)),
            f"C2 traveling fixed point failed at M={M}",
        )
        fixed_points += 1

    return CCounts(
        reverse_pairs,
        finite_residues,
        sustaining_total,
        capital_states,
        fixed_points,
    )


def negative_rational_digit(c: int, q: int) -> tuple[int, int]:
    """One base-8 digit and successor numerator for -c/q in Z_2."""
    require(0 < c < q and q & 1, f"unnormalized rational -{c}/{q}")
    digit = (-c * pow(q, -1, 8)) % 8
    numerator = c + digit * q
    require(numerator % 8 == 0, f"digit failed divisibility for -{c}/{q}")
    c_next = numerator // 8
    require(0 < c_next < q, f"tail numerator left (0,q): {c_next}/{q}")
    return digit, c_next


@dataclass(frozen=True)
class TCounts:
    denominator_exponents: int
    unit_states: int
    cycles: int
    digit_edges: int
    integer_tails: int


def check_rational_tail_theorem(max_v: int, mutation: str) -> TCounts:
    """Exhaust every rational-tail state through the stated denominator bound."""
    require(max_v >= 2, "max-denominator-exponent must be at least 2")

    unit_states = 0
    cycles_total = 0
    digit_edges = 0

    for v in range(1, max_v + 1):
        q = 3**v

        # Universal group lemma's finite instances.  The report supplies the
        # induction in v; this leg attacks every instance through max_v.
        exponent = 1 if v == 1 else 3 ** (v - 2)
        if mutation == "group-exponent-minus-one" and v >= 2:
            exponent -= 1
        require(
            pow(8, exponent, q) == q - 1,
            "group symmetry failed at explicit input "
            f"v={v}, exponent={exponent}: "
            f"8^exponent mod 3^v={pow(8, exponent, q)}",
        )

        units = [c for c in range(1, q) if c % 3]
        unit_states += len(units)
        successor: dict[int, int] = {}
        digit_at: dict[int, int] = {}
        for c in units:
            digit, c_next = negative_rational_digit(c, q)
            require(c_next % 3, f"reduction changed at v={v}, c={c}")
            successor[c] = c_next
            digit_at[c] = digit
            digit_edges += 1
        require(
            len(set(successor.values())) == len(units),
            f"tail transition is not a permutation at v={v}",
        )

        unseen = set(units)
        while unseen:
            start = min(unseen)
            cycle: list[int] = []
            c = start
            while c not in cycle:
                require(c in unseen, f"tail orbit merged before closing at v={v}")
                cycle.append(c)
                c = successor[c]
            require(c == start, f"tail orbit failed to close at start for v={v}")
            unseen.difference_update(cycle)
            cycles_total += 1

            digits = [digit_at[c0] for c0 in cycle]
            require(
                q - start in cycle,
                f"coset lacks the complement at v={v}, c={start}",
            )
            require(
                not all(2 * c0 < q for c0 in cycle),
                f"entire coset lies in the lower half at v={v}, c={start}",
            )
            require(
                any(digit > 3 for digit in digits),
                f"rational digit cycle lies in {{0,1,2,3}} at v={v}, c={start}",
            )

            # Reassemble the 2-adic repeating block independently.
            D = sum(digit << (3 * k) for k, digit in enumerate(digits))
            require(
                D * q == start * (8 ** len(cycle) - 1),
                f"repeating-block identity failed at v={v}, c={start}",
            )

    # The v=0 split: negative integers are eventually all digit 7, while
    # nonnegative integers terminate.  These bounded witnesses attack both
    # branches of the prose claim.
    integer_tails = 0
    modulus = 8**12
    for value in range(-64, 65):
        residue = value % modulus
        deep_digits = [(residue >> (3 * k)) & 7 for k in range(4, 12)]
        if value < 0:
            require(
                all(digit == 7 for digit in deep_digits),
                f"negative-integer tail not all 7 at value={value}",
            )
        else:
            require(
                all(digit == 0 for digit in deep_digits),
                f"nonnegative-integer tail not terminating at value={value}",
            )
        integer_tails += 1

    return TCounts(max_v, unit_states, cycles_total, digit_edges, integer_tails)


def check_reachable_numerator_bounds(max_word_length: int) -> int:
    """Attack theorem step (i), including its hidden normalization bounds."""
    checks = 0
    for length in range(2, max_word_length + 1):
        for word in product((1, 2), repeat=length):
            state = initial_state(word)
            if state.b % 2 == 0:
                continue
            M = state.D + state.d
            q = 3**M
            A = 3**state.d * state.b + 1
            require(A % 2 == 0, f"A is odd at word={word}")
            c = A // 2 + 4
            require(
                0 < c < q,
                f"theorem numerator is not normalized at word={word}: c={c}, q={q}",
            )
            common = gcd(c, q)
            reduced_c, reduced_q = c // common, q // common
            require(
                0 < reduced_c < reduced_q and gcd(reduced_c, reduced_q) == 1,
                f"reduction failed at word={word}",
            )

            # The first forced-depth digits agree with the rational-tail digit
            # recurrence, joining the actual integer route to theorem step (ii).
            c_work, q_work = reduced_c, reduced_q
            state_work = state
            for _ in range(8):
                digit, c_work = negative_rational_digit(c_work, q_work)
                destination = advance_true(state_work, 2)
                require(
                    (digit <= 3) == (destination.b & 1 == 1),
                    "reachable rational digit/forced orbit disagreement at "
                    f"word={word}, state={state_work}, digit={digit}",
                )
                if destination.b % 2 == 0:
                    break
                state_work = destination
            checks += 1
    return checks


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-word-length", type=int, required=True)
    parser.add_argument("--forced-run-cap", type=int, required=True)
    parser.add_argument("--max-sustain-depth", type=int, required=True)
    parser.add_argument("--max-M", type=int, required=True)
    parser.add_argument("--max-denominator-exponent", type=int, required=True)
    parser.add_argument(
        "--mutation",
        choices=(
            "none",
            "renewal-plus",
            "offset-m-plus-two",
            "group-exponent-minus-one",
        ),
        default="none",
    )
    args = parser.parse_args()

    print(f"R3 independent attack at pin {PIN}")
    print(
        "bounds: "
        f"word_length<={args.max_word_length}, "
        f"forced_run_cap={args.forced_run_cap}, "
        f"sustain_depth<={args.max_sustain_depth}, "
        f"0<=M<={args.max_M}, "
        f"1<=v<={args.max_denominator_exponent}; "
        f"mutation={args.mutation}"
    )

    u_counts = check_shift_coordinate(
        args.max_word_length, args.forced_run_cap, args.mutation
    )
    print(
        "U: "
        f"{u_counts.source_states} exhaustive true-prefix states, "
        f"{u_counts.child_hops} exact Fraction child hops, "
        f"{u_counts.odd_sources} odd sources; "
        f"forced-depth-2 attack {u_counts.forced_sources} sources, "
        f"max observed run {u_counts.forced_max_run}, "
        f"cap survivors {u_counts.forced_cap_survivors}"
    )

    twin = check_twin_scope_formula(args.max_word_length)
    print(
        "FENCE-REFUTATION: "
        f"the frozen §3 twin identity fails on all {twin.checked_states} "
        f"enumerated states; first word={twin.word}, "
        f"u+={twin.u_plus}, u-={twin.u_minus}, "
        f"page_rhs={twin.page_rhs}, correct_rhs={twin.correct_rhs}; "
        "the two sides already disagree modulo 2"
    )

    c_counts = check_sustaining_set(
        args.max_M, args.max_sustain_depth, args.mutation
    )
    print(
        "C: "
        f"{c_counts.reverse_pairs} reverse pairs; "
        f"{c_counts.finite_residues} exhaustive even finite residues, "
        f"{c_counts.sustaining_residues} sustaining; "
        f"{c_counts.capital_states} capital states; "
        f"{c_counts.fixed_points} exact traveling fixed points"
    )

    t_counts = check_rational_tail_theorem(
        args.max_denominator_exponent, args.mutation
    )
    print(
        "T: "
        f"v=1..{t_counts.denominator_exponents}, "
        f"{t_counts.unit_states} complete rational-tail states, "
        f"{t_counts.cycles} cycles, {t_counts.digit_edges} digit edges; "
        f"{t_counts.integer_tails} integer-tail witnesses"
    )

    reachable_checks = check_reachable_numerator_bounds(args.max_word_length)
    print(
        "T-reachable: "
        f"{reachable_checks} odd canonical states satisfy the normalized "
        "negative-rational bound and digit/orbit join"
    )
    print(
        "R3 HARNESS PASS: U/C/main theorem survived; "
        "frozen §3 twin consequence refuted"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except VerificationFailure as exc:
        print(f"VERIFICATION FAILURE: {exc}")
        raise SystemExit(1)
