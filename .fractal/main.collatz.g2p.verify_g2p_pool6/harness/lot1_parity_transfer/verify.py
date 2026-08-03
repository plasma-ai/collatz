#!/usr/bin/env python3
"""Independent exact-arithmetic attack harness for PT at the frozen pin.

This implementation deliberately does not import or execute the author's code.
It computes canonical representatives by repeated division by two in an odd
modulus, and computes correction bits one at a time from divisibility.  The
author's primary implementation instead uses modular inverses, while its second
implementation enumerates all correction candidates.
"""

from __future__ import annotations

import argparse
import hashlib
import random
import sys
from dataclasses import dataclass


PIN = "2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50"
AUTHOR_CARRIER_SHA256 = (
    "b62e948f4d7d416981cc49fb936732117c28fc88de409cbce1918aefcee6989f"
)


class VerificationFailure(AssertionError):
    """A discriminating harness leg rejected the tested claim."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationFailure(message)


def divide_by_power_of_two_mod_odd(value: int, modulus: int, exponent: int) -> int:
    """Return value / 2^exponent modulo odd ``modulus``, without inversion."""
    require(modulus > 1 and modulus % 2 == 1, "modulus must be odd and > 1")
    require(exponent >= 0, "negative division exponent")
    residue = value % modulus
    for _ in range(exponent):
        if residue & 1:
            residue += modulus
        residue //= 2
        require(0 <= residue < modulus, "modular halving left its range")
    return residue


def correction_by_successive_bits(A: int, P: int, bit_count: int) -> int:
    """Solve A + jP = 0 mod 2^bit_count, choosing one bit of j at a time."""
    require(P > 0 and P % 2 == 1, "correction coefficient must be positive odd")
    require(bit_count >= 0, "negative correction precision")
    j = 0
    for bit in range(bit_count):
        numerator = A + j * P
        require(
            numerator % (1 << bit) == 0,
            f"bit-lift invariant failed at bit {bit}",
        )
        if (numerator >> bit) & 1:
            j |= 1 << bit
    require(
        (A + j * P) % (1 << bit_count) == 0,
        "successive-bit correction is not a solution",
    )
    return j


@dataclass(frozen=True)
class State:
    D: int
    H: int
    C: int
    d: int
    b: int
    word: tuple[int, ...]


def canonical_b(C: int, D: int, H: int) -> int:
    """Compute [C 2^-H]_(3^D) by modular halving, not modular inversion."""
    P = 3**D
    b = divide_by_power_of_two_mod_odd(C, P, H)
    require(0 < b < P, f"noncanonical representative b={b}, P={P}")
    return b


def initial_state(d0: int, d1: int) -> State:
    require(d0 in (1, 2) and d1 in (1, 2), "depth outside {1,2}")
    D = d0
    H = 1 + d1
    C = 1
    return State(D, H, C, d1, canonical_b(C, D, H), (d0, d1))


def advance_direct(state: State, d_next: int) -> State:
    """Advance the filed D,H,C recurrence and recompute b from its definition."""
    require(d_next in (1, 2), "next depth outside {1,2}")
    D = state.D + state.d
    H = state.H + 1 + d_next
    C = 3**state.d * state.C + (1 << state.H)
    return State(D, H, C, d_next, canonical_b(C, D, H), state.word + (d_next,))


def predict_from_successive_bits(state: State, d_next: int) -> tuple[int, int]:
    """Return the exact next b and its correction top bit by a bitwise solve."""
    e = 1 + d_next
    P_next = 3 ** (state.D + state.d)
    A = 3**state.d * state.b + 1
    j_hat = correction_by_successive_bits(A, P_next, e + 1)
    j = j_hat & ((1 << e) - 1)
    numerator = A + j * P_next
    require(numerator % (1 << e) == 0, "lower correction does not divide")
    return numerator >> e, j_hat >> e


def normalized_key(state: State, d_next: int) -> tuple[int, int, int, int]:
    e = 1 + d_next
    modulus = 1 << (e + 1)
    order = 2 if modulus == 8 else 4
    return (
        state.d,
        d_next,
        state.b % modulus,
        (state.D + state.d) % order,
    )


def fixed_key(state: State, d_next: int) -> tuple[int, int, int, int]:
    return (
        state.d,
        d_next,
        state.b % 16,
        (state.D + state.d) % 4,
    )


def carrier_eta(d: int, d_next: int, b_class: int, D_class: int) -> int:
    e = 1 + d_next
    j_hat = correction_by_successive_bits(
        3**d * b_class + 1,
        3**D_class,
        e + 1,
    )
    return j_hat >> e


def algebraic_carrier_rows(
    mutation: str,
) -> list[tuple[int, int, int, int, int, int]]:
    rows: list[tuple[int, int, int, int, int, int]] = []
    for d in (1, 2):
        for d_next in (1, 2):
            e = 1 + d_next
            modulus = 1 << (e + 1)
            order = 2 if modulus == 8 else 4
            for b_class in range(modulus):
                for D_class in range(order):
                    rows.append(
                        (
                            d,
                            d_next,
                            b_class,
                            D_class,
                            modulus,
                            carrier_eta(d, d_next, b_class, D_class),
                        )
                    )
    rows.sort()
    if mutation == "drop-carrier-row":
        rows.pop()
    require(len(rows) == 160, f"carrier row count is {len(rows)}, expected 160")
    payload = "".join(",".join(map(str, row)) + "\n" for row in rows).encode()
    digest = hashlib.sha256(payload).hexdigest()
    require(
        digest == AUTHOR_CARRIER_SHA256,
        f"carrier differs from frozen author artifact: {digest}",
    )
    return rows


def exhaustive_depth_prefixes(
    max_word_length: int,
    algebraic_keys: set[tuple[int, int, int, int]],
    mutation: str,
) -> tuple[
    int,
    int,
    set[tuple[int, int, int, int]],
    set[tuple[int, int, int, int]],
]:
    """Enumerate every {1,2}-word prefix, rather than the author's P/Q words."""
    frontier = [initial_state(d0, d1) for d0 in (1, 2) for d1 in (1, 2)]
    normalized_seen: set[tuple[int, int, int, int]] = set()
    fixed_seen: set[tuple[int, int, int, int]] = set()
    checks = 0
    twin_checks = 0
    for _destination_length in range(3, max_word_length + 1):
        new_frontier: list[State] = []
        for state in frontier:
            for d_next in (1, 2):
                direct = advance_direct(state, d_next)
                predicted, eta = predict_from_successive_bits(state, d_next)
                if mutation == "flip-first-parity" and checks == 0:
                    eta ^= 1
                require(
                    predicted == direct.b,
                    f"exact transfer failed on depth word {direct.word}",
                )
                require(
                    eta == (direct.b & 1),
                    "parity mutation/counterexample at depth word "
                    f"{direct.word}: predicted {eta}, actual {direct.b & 1}",
                )

                # Re-derive the minus-lane formula without using author code.
                P_old = 3**state.D
                P_next = 3**direct.D
                b_twin = P_old - state.b
                direct_twin_next = P_next - direct.b
                e = 1 + d_next
                A_twin = 3**state.d * b_twin - 1
                j_twin = correction_by_successive_bits(A_twin, P_next, e)
                q_twin = (A_twin + j_twin * P_next) >> e
                require(
                    q_twin == direct_twin_next,
                    f"twin transfer failed on depth word {direct.word}",
                )
                require(
                    (direct_twin_next & 1) != (direct.b & 1),
                    "plus/twin parities did not complement",
                )
                twin_checks += 1

                normalized_seen.add(normalized_key(state, d_next))
                fixed_seen.add(fixed_key(state, d_next))
                checks += 1
                new_frontier.append(direct)
        frontier = new_frontier
    require(
        normalized_seen == algebraic_keys,
        "realizable normalized carrier census differs from the 160-row table: "
        f"seen={len(normalized_seen)}, algebraic={len(algebraic_keys)}",
    )
    require(
        len(fixed_seen) == 256,
        f"fixed mod-16/mod-4 carrier has {len(fixed_seen)} realizable keys, "
        "expected 256 before compression",
    )
    require(twin_checks == checks, "not every direct transition checked its twin")
    return checks, twin_checks, normalized_seen, fixed_seen


def verify_dead_cylinder_table() -> dict[tuple[int, int], tuple[int, ...]]:
    expected = {
        (1, 0): (5, 15),
        (1, 1): (3, 5),
        (2, 0): (5, 7),
        (2, 1): (1, 7),
    }
    actual: dict[tuple[int, int], tuple[int, ...]] = {}
    for d in (1, 2):
        for D_parity in (0, 1):
            dead: list[int] = []
            for b_class in range(1, 16, 2):
                phase_outputs = []
                for D_class in (D_parity, D_parity + 2):
                    phase_outputs.append(
                        tuple(
                            carrier_eta(d, d_next, b_class, D_class)
                            for d_next in (1, 2)
                        )
                    )
                require(
                    phase_outputs[0] == phase_outputs[1],
                    "odd-cylinder phase did not collapse from mod 4 to mod 2",
                )
                if phase_outputs[0] == (0, 0):
                    dead.append(b_class)
            actual[(d, D_parity)] = tuple(dead)
    require(actual == expected, f"dead-cylinder table mismatch: {actual}")
    return actual


def minimal_D_above(b: int) -> tuple[int, int]:
    D = 1
    P = 3
    while P <= b:
        D += 1
        P *= 3
    return D, P


def make_algebraic_state(b: int, D: int, H: int, d: int) -> State:
    """Construct an odd C satisfying C = 2^H b mod 3^D for one-hop attacks."""
    P = 3**D
    require(0 < b < P, "representative outside its canonical interval")
    C = ((1 << H) * b) % P
    require(C != 0, "constructed zero residue")
    if C % 2 == 0:
        C += P
    state = State(D, H, C, d, canonical_b(C, D, H), ())
    require(state.b == b and C % 2 == 1, "algebraic state construction failed")
    return state


def representative_samples(
    max_bits: int, random_cases: int, seed: int
) -> list[tuple[str, int]]:
    samples: dict[int, str] = {}
    for b in range(1, 128, 2):
        samples.setdefault(b, "tiny")
    for bits in range(2, max_bits + 1):
        power = 1 << bits
        for label, b in (
            ("power_minus_3", power - 3),
            ("power_minus_1", power - 1),
            ("power_plus_1", power + 1),
            ("power_plus_3", power + 3),
        ):
            if b > 0:
                samples.setdefault(b, label)
    rng = random.Random(seed)
    for _ in range(random_cases):
        bits = rng.randrange(2, max_bits + 1)
        b = rng.getrandbits(bits) | 1 | (1 << (bits - 1))
        samples.setdefault(b, "fixed_seed_prng")
    return [(label, b) for b, label in sorted(samples.items())]


def attack_algebraic_odd_representatives(
    max_bits: int, random_cases: int, seed: int
) -> tuple[int, dict[str, int]]:
    checks = 0
    categories: dict[str, int] = {}
    for index, (label, b) in enumerate(
        representative_samples(max_bits, random_cases, seed)
    ):
        D, P = minimal_D_above(b)
        extra_D = index % 4
        D += extra_D
        P *= 3**extra_D
        H = 1 + ((17 * index + b.bit_length()) % (2 * D + 7))
        categories[label] = categories.get(label, 0) + 1
        for d in (1, 2):
            state = make_algebraic_state(b, D, H, d)
            for d_next in (1, 2):
                direct = advance_direct(state, d_next)
                predicted, eta = predict_from_successive_bits(state, d_next)
                require(
                    predicted == direct.b and eta == (direct.b & 1),
                    "algebraic odd-representative attack found a mismatch: "
                    f"label={label}, b={b}, D={D}, H={H}, d={d}, "
                    f"d_next={d_next}, P={P}",
                )
                checks += 1
    return checks, categories


def exhaustive_lift_uniqueness(
    rows: list[tuple[int, int, int, int, int, int]]
) -> tuple[int, int]:
    """Exhaust all relevant rows plus every small degenerate residue class."""
    relevant = 0
    for d, d_next, b_class, D_class, modulus, _eta in rows:
        A = (3**d * b_class + 1) % modulus
        P = (3**D_class) % modulus
        solutions = [j for j in range(modulus) if (A + j * P) % modulus == 0]
        require(
            len(solutions) == 1,
            f"lift non-unique at {(d, d_next, b_class, D_class)}: {solutions}",
        )
        require(
            correction_by_successive_bits(A, P, modulus.bit_length() - 1)
            == solutions[0],
            "bitwise construction disagrees with exhaustive unique lift",
        )
        relevant += 1

    degenerate = 0
    for e in range(0, 4):
        modulus = 1 << (e + 1)
        for A in range(modulus):
            for P in range(1, modulus, 2):
                solutions = [
                    j for j in range(modulus) if (A + j * P) % modulus == 0
                ]
                require(
                    len(solutions) == 1,
                    f"generic lift non-unique for e={e}, A={A}, P={P}",
                )
                degenerate += 1

    # Hand-derived boundary instance: word (1,1), next depth 1.
    state = initial_state(1, 1)
    predicted, eta = predict_from_successive_bits(state, 1)
    A = 3 * state.b + 1
    P_next = 3 ** (state.D + state.d)
    j = correction_by_successive_bits(A, P_next, 2)
    j_hat = correction_by_successive_bits(A, P_next, 3)
    require(
        (A, P_next, j, j_hat, predicted, eta) == (4, 9, 0, 4, 1, 1),
        "hand-derived (A,P,j,j_hat,b_next,eta) certificate failed",
    )
    return relevant, degenerate


def transition_at_last_letter(word: tuple[int, ...]) -> tuple[State, State]:
    require(len(word) >= 3 and set(word) <= {1, 2}, "invalid witness word")
    state = initial_state(word[0], word[1])
    for d_next in word[2:-1]:
        state = advance_direct(state, d_next)
    return state, advance_direct(state, word[-1])


def verify_nonclosure_witnesses() -> dict[str, object]:
    # Same fixed carrier and same high conductor phase, but distinct extra b
    # bits change b_next mod 16.
    b_left = transition_at_last_letter((2, 1, 2, 1, 1))
    b_right = transition_at_last_letter((1, 1, 2, 1, 1, 1))
    s1, t1 = b_left
    s2, t2 = b_right
    require(
        (s1.D, s1.H, s1.C, s1.d, s1.b, t1.D, t1.H, t1.C, t1.b)
        == (5, 7, 95, 1, 52, 6, 9, 413, 586),
        "first nonclosure witness changed",
    )
    require(
        (s2.D, s2.H, s2.C, s2.d, s2.b, t2.D, t2.H, t2.C, t2.b)
        == (5, 9, 413, 1, 100, 6, 11, 1751, 622),
        "second nonclosure witness changed",
    )
    require(fixed_key(s1, 1) == fixed_key(s2, 1) == (1, 1, 4, 2), "")
    require(t1.D % 16 == t2.D % 16 == 6, "high conductor phases differ")
    require(s1.b % 64 != s2.b % 64, "extra representative bits do not differ")
    require(
        t1.b % 16 == 10 and t2.b % 16 == 14,
        "extra representative bits do not change the next residue",
    )

    # Same fixed carrier and same b mod 2^(e+4), but distinct higher conductor
    # phases change b_next mod 16.
    p_left = transition_at_last_letter((1, 1, 2))
    p_right = transition_at_last_letter((1, 1, 1, 1, 1, 1, 2))
    u1, v1 = p_left
    u2, v2 = p_right
    require(
        (u1.D, u1.H, u1.C, u1.d, u1.b, v1.D, v1.H, v1.C, v1.b)
        == (1, 2, 1, 1, 1, 2, 5, 7, 5),
        "first phase witness changed",
    )
    require(
        (u2.D, u2.H, u2.C, u2.d, u2.b, v2.D, v2.H, v2.C, v2.b)
        == (5, 10, 781, 1, 1, 6, 13, 3367, 365),
        "second phase witness changed",
    )
    require(fixed_key(u1, 2) == fixed_key(u2, 2) == (1, 2, 1, 2), "")
    require(u1.b % 128 == u2.b % 128 == 1, "high b residues differ")
    require(v1.D % 32 != v2.D % 32, "higher conductor phases do not differ")
    require(
        v1.b % 16 == 5 and v2.b % 16 == 13,
        "higher conductor phase does not change the next residue",
    )

    # In both pairs the carrier still gets the one parity bit right.
    for state, target, d_next in (
        (s1, t1, 1),
        (s2, t2, 1),
        (u1, v1, 2),
        (u2, v2, 2),
    ):
        predicted, eta = predict_from_successive_bits(state, d_next)
        require(predicted == target.b and eta == (target.b & 1), "")

    return {
        "b_precision": {
            "key": fixed_key(s1, 1),
            "words": [b_left[1].word, b_right[1].word],
            "next_b_mod_16": [t1.b % 16, t2.b % 16],
        },
        "phase_precision": {
            "key": fixed_key(u1, 2),
            "words": [p_left[1].word, p_right[1].word],
            "next_b_mod_16": [v1.b % 16, v2.b % 16],
        },
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-word-length", type=int, required=True)
    parser.add_argument("--random-cases", type=int, required=True)
    parser.add_argument("--max-bits", type=int, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument(
        "--mutation",
        choices=("none", "flip-first-parity", "drop-carrier-row"),
        required=True,
    )
    args = parser.parse_args()
    require(10 <= args.max_word_length <= 14, "word bound must be in [10,14]")
    require(1 <= args.random_cases <= 10_000, "random bound must be in [1,10000]")
    require(8 <= args.max_bits <= 512, "bit bound must be in [8,512]")
    return args


def main() -> int:
    require(sys.version_info >= (3, 11), "Python 3.11 or newer required")
    args = parse_args()
    rows = algebraic_carrier_rows(args.mutation)
    algebraic_keys = {(d, dn, b, D) for d, dn, b, D, _m, _eta in rows}
    depth_checks, twin_checks, realized, fixed = exhaustive_depth_prefixes(
        args.max_word_length, algebraic_keys, args.mutation
    )
    dead_cylinders = verify_dead_cylinder_table()
    sample_checks, categories = attack_algebraic_odd_representatives(
        args.max_bits, args.random_cases, args.seed
    )
    relevant_lifts, generic_lifts = exhaustive_lift_uniqueness(rows)
    witnesses = verify_nonclosure_witnesses()

    print(f"PIN {PIN}")
    print(
        "DIRECT PREFIX PASS: "
        f"{depth_checks} exact transitions; "
        f"{twin_checks} twin checks; "
        f"{len(realized)} normalized and {len(fixed)} fixed carrier keys"
    )
    print(
        "ODD REPRESENTATIVE PASS: "
        f"{sample_checks} one-hop attacks; categories={categories}"
    )
    print(
        "CARRIER PASS: 160 independently generated rows; "
        f"sha256={AUTHOR_CARRIER_SHA256}"
    )
    print(f"DEAD CYLINDER PASS: {dead_cylinders}")
    print(
        "LIFT UNIQUENESS PASS: "
        f"{relevant_lifts} relevant rows and {generic_lifts} degenerate classes"
    )
    print(f"NONCLOSURE WITNESSES PASS: {witnesses}")
    print("LOT 1 INDEPENDENT HARNESS PASS")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except VerificationFailure as exc:
        print(f"LOT 1 INDEPENDENT HARNESS FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
