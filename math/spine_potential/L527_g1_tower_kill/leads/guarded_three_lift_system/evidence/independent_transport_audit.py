#!/usr/bin/env python3
"""Independent direct audit of the COMPOSE C1 residue certificate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def shortcut(x: int) -> int:
    if x % 2:
        return (3 * x + 1) // 2
    return x // 2


def q_exit_representative(q: int, modulus: int) -> int:
    a = pow(9, q, 8 * modulus)
    assert (a - 1) % 8 == 0
    return ((a - 1) // 8) % modulus


def replay(x: int, bits: str) -> tuple[int, list[int]]:
    values = [x]
    for char in bits:
        assert x % 2 == int(char)
        x = shortcut(x)
        values.append(x)
    return x, values


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--transport-report", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("independent_transport_audit.json"),
    )
    args = parser.parse_args()

    source = json.loads(args.transport_report.read_text())
    assert source["status"] == "PASS"
    assert source["modulus"] == 27 and source["c"] == 3

    inv8 = pow(8, -1, 27)
    start = -inv8 % 27
    assert inv8 == 17 and start == 10

    D = int(source["theorem_W_depth"])
    assert D >= 3
    steering = "1" * D + "0"
    assert source["theorem_W_steering_word"] == steering

    # Direct algebraic steering.  For f(r)=(3r+1)/2,
    # f^D(10)+1=(3/2)^D*11, hence f^D(10)=-1 mod 27 when D>=3.
    r = start
    steering_trace = [r]
    for char in steering:
        r = ((3 * r + 1) if char == "1" else r) * pow(2, -1, 27) % 27
        steering_trace.append(r)
    assert steering_trace[-2:] == [26, 13]
    assert source["theorem_W_steering_residue_trace"] == steering_trace

    # Independent shortest continuation check from 13: its complete depth
    # 0..3 residue sets omit 1, while 0010 reaches it at depth 4.
    levels = [{13}]
    for _ in range(3):
        levels.append(
            {
                ((3 * value + 1) if bit else value)
                * pow(2, -1, 27)
                % 27
                for value in levels[-1]
                for bit in (0, 1)
            }
        )
    assert all(1 not in level for level in levels)
    continuation = "0010"
    r = 13
    continuation_trace = [r]
    for char in continuation:
        r = ((3 * r + 1) if char == "1" else r) * pow(2, -1, 27) % 27
        continuation_trace.append(r)
    assert continuation_trace == [13, 20, 10, 2, 1]
    transport = steering + continuation
    assert source["shortest_post_steering_continuation"] == [0, 0, 1, 0]
    assert source["post_steering_shortest_length"] == 4
    assert source["transport_word"] == [int(char) for char in transport]
    assert source["transport_residue_trace"] == steering_trace + continuation_trace[1:]

    d = int(source["brick_depth"])
    brick = "1" * d + "0" * 5 + "1" * d + "0"
    full = transport + brick
    assert source["brick_word"] == brick
    assert source["full_word"] == full
    H = len(full)
    assert H == int(source["full_word_length"])

    q = int(source["explicit_q"])
    modulus = 27 * (1 << H)
    y = q_exit_representative(q, modulus)
    assert y % 27 == 10
    entry, values = replay(y, transport)
    assert entry % 27 == 1 and entry % 2 == 1
    terminal, _ = replay(entry, brick)
    assert terminal >= 0
    assert "".join(str(values[i] % 2) for i in range(len(transport))) == transport

    # The realized exponent is in THEOREM W's exact steering class.
    assert int(source["verified_v2_q_minus_u_star"]) == D
    ustar = int(source["u_star_residue_mod_2H"])
    diff = (q - ustar) % (1 << H)
    assert diff and (diff & -diff).bit_length() - 1 == D

    # Independently check the inverse-cylinder congruence for the full word.
    carry = 0
    odd = 0
    for j, char in enumerate(full):
        if char == "1":
            carry = 3 * carry + 2**j
            odd += 1
    twoH = 1 << H
    residue = (-carry * pow(3**odd, -1, twoH)) % twoH
    assert residue == int(source["inverse_cylinder_residue_mod_2H"])
    assert y % twoH == residue

    mutation = source["mutation_controls"]
    q_even = int(mutation["terminal_even_mutation_q_residue"])
    y_even = q_exit_representative(q_even, modulus)
    entry_even, _ = replay(y_even, transport)
    assert entry_even % 27 == 1 and entry_even % 2 == 0

    report = {
        "status": "PASS",
        "theorem_W_depth": D,
        "direct_steering_trace": steering_trace,
        "direct_continuation_trace": continuation_trace,
        "shortestness": "residue 1 is absent through depth 3 from 13",
        "full_word_length": H,
        "q": q,
        "entry_residue": entry % 27,
        "entry_parity": entry % 2,
        "inverse_cylinder_residue": residue,
        "terminal_even_mutation": {
            "q": q_even,
            "entry_residue": entry_even % 27,
            "entry_parity": entry_even % 2,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        "PASS",
        f"D={D}",
        "continuation=13,20,10,2,1",
        f"q={q}",
        f"entry={entry % 27}",
        f"odd={entry % 2}",
        f"report={args.output}",
    )


if __name__ == "__main__":
    main()
