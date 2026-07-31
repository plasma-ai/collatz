#!/usr/bin/env python3
"""Exact 3-adic transport certificate for COMPOSE C1.

Starting at the stable Mersenne exit residue

    y = (9^q - 1)/8 == -8^{-1} (mod 3^c),

first impose THEOREM W's depth-D steering word ``1^D 0``.  Its endpoint is
13 modulo 27 for every D >= 3.  Search the full finite residue automaton from
that endpoint for the shortest continuation reaching residue 1.  A terminal
odd bit is then appended and checked, because the brick entry is an odd orbit
point rather than merely a residue class.

The checker also computes the inverse-cylinder residue modulo 2^H and the
unique Mersenne exponent q modulo 2^H realizing the complete steering-plus-
transport-plus-brick word.  It independently lifts u*=log_9(-7) and checks
v_2(q-u*)=D.  Thus every BFS branch is backed simultaneously by THEOREM W's
2-adic class and exact finite-word realizability.
"""

from __future__ import annotations

import argparse
import json
from collections import deque
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def step_residue(r: int, parity: int, modulus: int) -> int:
    """Residue of one shortcut-T step, conditional on current parity."""
    assert parity in (0, 1)
    numerator = 3 * r + 1 if parity else r
    return numerator * pow(2, -1, modulus) % modulus


def parity_prefix(x: int, length: int) -> list[int]:
    out: list[int] = []
    for _ in range(length):
        out.append(x & 1)
        x = T(x)
    return out


def cylinder_residue(word: list[int]) -> int:
    """Unique initial residue modulo 2^len(word) realizing ``word``."""
    carry = 0
    odd = 0
    for j, bit in enumerate(word):
        if bit:
            carry = 3 * carry + (1 << j)
            odd += 1
    modulus = 1 << len(word)
    return -carry * pow(pow(3, odd, modulus), -1, modulus) % modulus


def mersenne_y_mod(q: int, modulus: int) -> int:
    """Return (9^q-1)/8 modulo ``modulus`` without constructing 9^q."""
    lifted = 8 * modulus
    residue = pow(9, q, lifted)
    assert residue % 8 == 1
    return ((residue - 1) // 8) % modulus


def mersenne_q_residue(word: list[int]) -> tuple[int, list[dict[str, int]]]:
    """Bitwise lift the unique odd q mod 2^H realizing ``word`` at y_q."""
    assert word and word[0] == 1
    q = 1
    trace = [{"length": 1, "q_residue": q}]
    assert parity_prefix(mersenne_y_mod(q, 2), 1) == word[:1]
    for length in range(2, len(word) + 1):
        candidates = (q, q + (1 << (length - 1)))
        good = []
        for candidate in candidates:
            y = mersenne_y_mod(candidate, 1 << length)
            if parity_prefix(y, length) == word[:length]:
                good.append(candidate)
        assert len(good) == 1, (length, candidates, good)
        q = good[0]
        trace.append({"length": length, "q_residue": q})
    assert 1 <= q < (1 << len(word)) and q & 1
    return q, trace


def ustar_residue(bits: int) -> int:
    """Return u*=log_9(-7) modulo 2^bits by unique bitwise lifting."""
    assert bits >= 1
    u = 1
    assert (pow(9, u, 16) + 7) % 16 == 0
    for known_bits in range(1, bits):
        precision = known_bits + 4
        candidates = (u, u + (1 << known_bits))
        good = [
            candidate
            for candidate in candidates
            if (pow(9, candidate, 1 << precision) + 7)
            % (1 << precision)
            == 0
        ]
        assert len(good) == 1
        u = good[0]
    return u


def v2_nonzero_mod(x: int, bits: int) -> int:
    """2-adic valuation of a nonzero residue modulo 2^bits."""
    x %= 1 << bits
    assert x
    return (x & -x).bit_length() - 1


def residue_bfs(start: int, modulus: int) -> dict[str, object]:
    """Exhaust the finite residue graph from the steered-prefix endpoint."""
    queue: deque[int] = deque([start])
    distance = {start: 0}
    predecessor: dict[int, tuple[int, int]] = {}
    while queue:
        r = queue.popleft()
        for bit in (0, 1):
            nxt = step_residue(r, bit, modulus)
            if nxt not in distance:
                distance[nxt] = distance[r] + 1
                predecessor[nxt] = (r, bit)
                queue.append(nxt)

    target = 1 % modulus
    assert target in distance
    tail: list[int] = []
    r = target
    while r != start:
        parent, bit = predecessor[r]
        tail.append(bit)
        r = parent
    tail.reverse()
    transport = tail

    residue_trace = [start]
    r = start
    for bit in transport:
        r = step_residue(r, bit, modulus)
        residue_trace.append(r)
    assert r == target

    shortest_length = distance[target]
    assert len(transport) == shortest_length
    return {
        "steered_prefix_endpoint_residue": start,
        "reachable_residue_count": len(distance),
        "distances_after_forced_start": {
            str(k): v for k, v in sorted(distance.items())
        },
        "transport_word": transport,
        "transport_residue_trace": residue_trace,
        "shortest_transport_length": shortest_length,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--c", type=int, default=3)
    parser.add_argument("--d", type=int, default=6)
    parser.add_argument(
        "--D",
        type=int,
        default=4,
        help="THEOREM W exit depth (D=4 is its V=5 source instance)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("residue_transport.json"),
    )
    args = parser.parse_args()
    assert args.c == 3 and args.d >= 6 and args.D >= 3

    modulus = 3**args.c
    start = -pow(8, -1, modulus) % modulus
    steering = [1] * args.D + [0]
    r = start
    steering_trace = [r]
    for bit in steering:
        r = step_residue(r, bit, modulus)
        steering_trace.append(r)

    # Uniform algebra: after D >= 3 odd steps, x+1 has acquired a factor
    # 3^D, hence the residue is -1 mod 27; the following even step gives 13.
    assert r == 13
    bfs = residue_bfs(r, modulus)
    continuation = list(bfs["transport_word"])
    assert continuation == [0, 0, 1, 0]
    transport = steering + continuation
    transport_trace = list(steering_trace)
    r = steering_trace[-1]
    for bit in continuation:
        r = step_residue(r, bit, modulus)
        transport_trace.append(r)
    assert r == 1

    # The d-brick starts at the target and has word 1^d 0^5 1^d 0.
    brick = [1] * args.d + [0] * 5 + [1] * args.d + [0]
    full_word = transport + brick
    assert full_word[0] == 1
    assert brick[0] == 1  # terminal oddness at the transport target

    H = len(full_word)
    r2 = cylinder_residue(full_word)
    assert parity_prefix(r2, H) == full_word
    q0, q_trace = mersenne_q_residue(full_word)
    ustar = ustar_residue(H)
    steering_depth = v2_nonzero_mod(q0 - ustar, H)
    assert steering_depth == args.D

    # L600 Lemma C's stable residue hypothesis at modulus 3^c is 2q >= c.
    # If the least residue representative is too small, move once in the
    # q0 + t*2^H progression furnished by Theorem 2.
    q = q0
    if 2 * q < args.c:
        q += 1 << H
    assert q % (1 << H) == q0 and 2 * q >= args.c

    # Track enough simultaneous 2-adic and 3-adic precision that division by
    # two preserves the exact residue through the whole word.
    joint_modulus = modulus * (1 << H)
    y = mersenne_y_mod(q, joint_modulus)
    assert y % modulus == start
    actual_word = parity_prefix(y, H)
    assert actual_word == full_word

    values = [y]
    x = y
    for bit in transport:
        assert (x & 1) == bit
        x = T(x)
        values.append(x)
    entry = x
    assert entry % modulus == 1
    assert entry & 1
    assert parity_prefix(entry, len(brick)) == brick

    # Mutation control: residue reachability without the appended odd entry
    # condition is insufficient.  Flipping the brick's first bit makes the
    # same target residue even and must fail the entry predicate.
    even_mutation = transport + [0] + brick[1:]
    assert even_mutation[: len(transport)] == transport
    q_even0, _ = mersenne_q_residue(even_mutation)
    q_even = q_even0
    if 2 * q_even < args.c:
        q_even += 1 << len(even_mutation)
    y_even = mersenne_y_mod(
        q_even, modulus * (1 << len(even_mutation))
    )
    x_even = y_even
    for bit in transport:
        assert (x_even & 1) == bit
        x_even = T(x_even)
    assert x_even % modulus == 1
    assert x_even % 2 == 0

    # Mutation control for the defect this checker is designed to catch: the
    # tempting two-letter transport 10 reaches residue 1, but its finite-word
    # q class has v2(q-u*)=1 and therefore is incompatible with D >= 3.
    short_incompatible = [1, 0] + brick
    short_q0, _ = mersenne_q_residue(short_incompatible)
    short_ustar = ustar_residue(len(short_incompatible))
    short_depth = v2_nonzero_mod(short_q0 - short_ustar, len(short_incompatible))
    assert short_depth == 1 and short_depth != args.D

    report = {
        "status": "PASS",
        "arithmetic": "exact integers; exhaustive finite residue BFS",
        "c": args.c,
        "modulus": modulus,
        "fixed_mersenne_exit_residue": start,
        "theorem_W_depth": args.D,
        "theorem_W_steering_word": "".join(map(str, steering)),
        "theorem_W_steering_residue_trace": steering_trace,
        "uniform_steering_endpoint_proof": (
            "for D>=3, after 1^D the residue plus one is divisible by "
            "27, so the residue is 26; the following 0 gives 13"
        ),
        **bfs,
        "transport_word": transport,
        "transport_residue_trace": transport_trace,
        "shortest_post_steering_continuation": continuation,
        "post_steering_shortest_length": len(continuation),
        "terminal_entry_parity": 1,
        "brick_depth": args.d,
        "brick_word": "".join(map(str, brick)),
        "full_word": "".join(map(str, full_word)),
        "full_word_length": H,
        "inverse_cylinder_residue_mod_2H": r2,
        "mersenne_q_residue_mod_2H": q0,
        "u_star_residue_mod_2H": ustar,
        "verified_v2_q_minus_u_star": steering_depth,
        "explicit_q": q,
        "q_lift_trace": q_trace,
        "modular_mersenne_exit": y,
        "transport_values_mod_joint_precision": values,
        "entry_residue": entry % modulus,
        "entry_is_odd": bool(entry & 1),
        "mutation_controls": {
            "forced_first_mersenne_exit_bit_is_odd": transport[0] == 1,
            "terminal_even_bit_rejected": True,
            "terminal_even_mutation_q_residue": q_even0,
            "terminal_even_mutation_entry_residue": x_even % modulus,
            "terminal_even_mutation_entry_parity": x_even & 1,
            "stable_residue_threshold_2q_ge_c": 2 * q >= args.c,
            "full_word_replayed_from_q_residue": actual_word == full_word,
            "short_residue_transport_incompatible_with_theorem_W": {
                "word": "10" + "".join(map(str, brick)),
                "q_residue": short_q0,
                "v2_q_minus_u_star": short_depth,
            },
        },
        "scope": (
            "uniform finite residue transport after any THEOREM W steering "
            "prefix D>=3; does not prove V-uniform source growth or "
            "preservation of pd-clearance compliance across a weld"
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        "PASS",
        f"start={start}",
        f"D={args.D}",
        "continuation=" + "".join(map(str, continuation)),
        f"entry={entry % modulus}",
        f"odd={entry & 1}",
        f"v2(q-u*)={steering_depth}",
        f"q0={q0}",
        f"H={H}",
        f"report={args.output}",
    )


if __name__ == "__main__":
    main()
