#!/usr/bin/env python3
"""Fresh exact checks for ALET.

The primary leg propagates the endpoint state graph once per prefix.  It does
not search the two seed lifts by replaying an orbit (the frozen driver's
method), and it does not use the closed cylinder residue to choose a lift.
"""

from __future__ import annotations

import argparse
from itertools import product


State = tuple[int, int, int, int, int]  # N, A_N, C_N, R_N, a_N


def require(name: str, condition: bool, detail: str) -> None:
    if not condition:
        print(f"FAIL {name}: {detail}")
        raise AssertionError(name)
    print(f"PASS {name}: {detail}")


def extend(state: State, letter: int) -> tuple[State, int]:
    """Extend a prefix from its endpoint, selecting the lift by parity."""
    N, A, C, R, endpoint = state
    lift_bit = (endpoint + letter) & 1
    lifted_endpoint = endpoint + lift_bit * A
    if lifted_endpoint & 1 != letter:
        raise AssertionError("parity-selected lift has the wrong letter")
    R2 = R + lift_bit * (1 << N)
    if letter:
        endpoint2 = (3 * lifted_endpoint + 1) // 2
        A2 = 3 * A
        C2 = 3 * C + (1 << N)
    else:
        endpoint2 = lifted_endpoint // 2
        A2 = A
        C2 = C
    state2 = (N + 1, A2, C2, R2, endpoint2)
    if A2 * R2 + C2 != (1 << (N + 1)) * endpoint2:
        raise AssertionError("cylinder identity failed during endpoint propagation")
    return state2, lift_bit


def endpoint_graph(max_length: int, drop_letter: bool) -> None:
    layer: list[State] = [(0, 1, 0, 0, 0)]
    total_extensions = 0
    digit_failures = 0
    for length in range(max_length):
        next_layer: list[State] = []
        for state in layer:
            N, A, C, R, endpoint = state
            for letter in (0, 1):
                state2, digit = extend(state, letter)
                total_extensions += 1
                N2, A2, C2, R2, endpoint2 = state2
                if not (0 <= endpoint2 < A2 and 0 <= R2 < (1 << N2)):
                    raise AssertionError("all-low interval failed")
                closed_R = (-C2 * pow(A2, -1, 1 << N2)) % (1 << N2)
                if R2 != closed_R:
                    raise AssertionError("closed residue disagrees with state graph")
                canonical = 0 if A2 == 1 else (C2 * pow(1 << N2, -1, A2)) % A2
                if endpoint2 != canonical:
                    raise AssertionError("canonical endpoint disagrees with state graph")
                predicted_digit = endpoint & 1 if drop_letter else (endpoint + letter) & 1
                if digit != predicted_digit:
                    digit_failures += 1
                next_layer.append(state2)
        layer = next_layer
    require(
        "endpoint_graph_all_low",
        total_extensions == (1 << (max_length + 1)) - 2,
        f"{total_extensions} prefix extensions through length {max_length}",
    )
    require(
        "endpoint_graph_digit_formula",
        digit_failures == 0,
        f"moving-modulus digit failures={digit_failures}",
    )

    state: State = (0, 1, 0, 0, 0)
    tight = True
    for n in range(1, max_length + 1):
        state, _ = extend(state, 1)
        tight &= state[4] == 3**n - 1
    require(
        "endpoint_graph_tightness",
        tight,
        f"the all-ones endpoint is 3^N-1 through N={max_length}",
    )


def append_letters(state: State, letter: int, count: int) -> State:
    for _ in range(count):
        state, _ = extend(state, letter)
    return state


def anchor_state(
    ds: tuple[int, ...], gs: tuple[int, ...], upto: int
) -> tuple[int, int, int]:
    D = H = carry = 0
    for index in range(upto):
        carry = 3 ** ds[index] * carry + (1 << H) * ((1 << gs[index]) - 1)
        D += ds[index]
        H += gs[index] + ds[index + 1]
    return D, H, carry


def check_anchor_tuple(
    ds: tuple[int, ...], gs: tuple[int, ...]
) -> tuple[int, int, int, tuple | None]:
    state: State = (0, 1, 0, 0, 0)
    state = append_letters(state, 1, ds[0])
    run_end_states: list[State] = [state]
    for index, gap in enumerate(gs):
        state = append_letters(state, 0, gap)
        state = append_letters(state, 1, ds[index + 1])
        run_end_states.append(state)

    boundaries = divisible = converse = 0
    smallest: tuple | None = None
    for N in range(1, len(ds)):
        D, H, carry = anchor_state(ds, gs, N)
        P, Q = 3**D, 1 << H
        rbar = (-carry * pow(P, -1, Q)) % Q
        aa_num = P * rbar + carry
        if aa_num % Q:
            raise AssertionError("anchor endpoint is not integral")
        aa = aa_num // Q
        tape = run_end_states[N]
        expected_residue = (1 << ds[0]) * rbar - 1
        if tape[3] != expected_residue:
            raise AssertionError("anchor/tape residue dictionary failed")
        if tape[4] + 1 != 3 ** ds[N] * aa:
            raise AssertionError("anchor/tape mantissa dictionary failed")
        if aa > P:
            raise AssertionError("anchor endpoint exceeded its conductor")

        d_previous, g_previous = ds[N - 1], gs[N - 1]
        order = 2 * 3 ** (d_previous - 1)
        is_boundary = aa == P
        is_divisible = g_previous % order == 0
        if is_boundary:
            boundaries += 1
            if not is_divisible or g_previous & 1:
                raise AssertionError("boundary divisibility law failed")
        if is_divisible:
            divisible += 1
            if not is_boundary:
                converse += 1
                key = (sum(ds) + sum(gs), ds, gs, N)
                smallest = key if smallest is None or key < smallest else smallest
        if (carry % 3 != 0) != bool(g_previous & 1):
            raise AssertionError("scope fence is not equivalent to odd gap")
    return boundaries, divisible, converse, smallest


def anchor_sweep() -> None:
    total = boundaries = divisible = converse = 0
    smallest: tuple | None = None
    suites = [
        (1, range(1, 6), tuple(range(1, 13)) + (18, 54)),
        (2, range(1, 6), tuple(range(1, 13)) + (18, 54)),
        (3, range(1, 4), tuple(range(1, 9))),
    ]
    for stages, d_values, g_values in suites:
        for ds in product(d_values, repeat=stages + 1):
            for gs in product(g_values, repeat=stages):
                b, d, c, witness = check_anchor_tuple(ds, gs)
                total += stages
                boundaries += b
                divisible += d
                converse += c
                if witness is not None and (smallest is None or witness < smallest):
                    smallest = witness
    require(
        "anchor_dictionary_and_ceiling",
        total == 173_766,
        f"{total} stage-cases checked by endpoint-state propagation",
    )
    require(
        "anchor_boundary_law",
        boundaries > 0,
        f"boundary={boundaries}, divisible={divisible}; every boundary passed",
    )
    require(
        "anchor_converse_attack",
        converse > 0,
        f"non-boundary divisible cases={converse}, smallest={smallest!r}",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--max-word-length",
        type=int,
        default=17,
        help="bounded endpoint-state graph depth",
    )
    parser.add_argument(
        "--mutate-drop-letter",
        action="store_true",
        help="delete omega_N from the digit formula; the harness must reject it",
    )
    args = parser.parse_args()
    if not 1 <= args.max_word_length <= 20:
        parser.error("--max-word-length must lie in 1..20")
    try:
        endpoint_graph(args.max_word_length, args.mutate_drop_letter)
        anchor_sweep()
    except AssertionError:
        return 1
    print("LOT_D_DISJOINT_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
