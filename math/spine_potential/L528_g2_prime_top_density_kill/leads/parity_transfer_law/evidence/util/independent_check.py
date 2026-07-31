#!/usr/bin/env python3
"""Independent small-modulus/brute-lift check of the 4.11 artifacts.

Unlike the primary drivers, this checker finds correction lifts by enumerating
the at most 16 candidates.  It reconstructs every recorded fixed word, the
enemy onset from the literal block prefix in JSON, the full depth-450
frontier, and the selected certificate through the original carry recurrence.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


P_DEPTHS = [1, 2, 2, 2, 1, 2, 2, 2, 2]
Q_DEPTHS = [1, 2, 2, 2, 2, 1, 2, 2, 2]


def depths_from_blocks(blocks: str) -> list[int]:
    assert set(blocks) <= {"P", "Q"}
    return [
        depth
        for letter in blocks
        for depth in (P_DEPTHS if letter == "P" else Q_DEPTHS)
    ]


def least_positive(a: int, modulus: int) -> int:
    r = a % modulus
    return r if r else modulus


def brute_lift(A: int, P: int, e: int) -> tuple[int, int, int]:
    """Return (j mod 2^e, eta, quotient) by exhaustive correction search."""
    small = 1 << e
    large = small << 1
    solutions = [j for j in range(large) if (A + j * P) % large == 0]
    assert len(solutions) == 1
    j_hat = solutions[0]
    j = j_hat % small
    eta = j_hat // small
    q, remainder = divmod(A + j * P, small)
    assert remainder == 0
    return j, eta, q


def direct_states(depths: list[int]) -> list[tuple[int, int, int, int, int]]:
    """States (D,H,C,d,b) at N=1,... from the original recurrence."""
    D = H = C = 0
    result = []
    for N in range(len(depths) - 1):
        C = 3**depths[N] * C + (1 << H)
        D += depths[N]
        H += 1 + depths[N + 1]
        P = 3**D
        Q = 1 << H
        b = least_positive(C * pow(Q, -1, P), P)
        result.append((D, H, C, depths[N + 1], b))
    return result


def check_parity_artifact(data: dict[str, object]) -> dict[str, int]:
    transitions = 0
    words = 0
    for name, record in data["words"].items():
        depths = depths_from_blocks(record["blocks"])
        assert (
            hashlib.sha256("".join(map(str, depths)).encode()).hexdigest()
            == record["depth_sha256"]
        )
        states = direct_states(depths)
        checked = 0
        for old, new in zip(states, states[1:]):
            D, _, _, d, b = old
            Dp, _, _, d_next, bp = new
            assert Dp == D + d
            Pp = 3**Dp
            A = 3**d * b + 1
            _, eta, predicted = brute_lift(A, Pp, 1 + d_next)
            assert predicted == bp and eta == bp % 2
            checked += 1
        assert checked == record["law_hops_checked"] >= 200
        transitions += checked
        words += 1
    assert words == 5 and transitions == 1610
    return {"words": words, "transitions": transitions}


def reconstruct_onset(
    block_prefix: str, onset_N: int
) -> tuple[int, int, int, int, int]:
    depths = depths_from_blocks(block_prefix)
    assert onset_N < len(depths)
    states = direct_states(depths[: onset_N + 1])
    assert len(states) == onset_N
    return states[-1]


def search_step(
    state: tuple[int, int, int, int], d_next: int
) -> tuple[int, int, int, int]:
    D, H, b, d = state
    Dp = D + d
    Hp = H + 1 + d_next
    Pp = 3**Dp
    _, eta, bp = brute_lift(3**d * b + 1, Pp, 1 + d_next)
    assert eta == bp % 2
    return Dp, Hp, bp, d_next


def check_enemy_artifact(data: dict[str, object]) -> dict[str, int]:
    prefix = data["prefix"]
    D, H, C, d, b = reconstruct_onset(
        prefix["block_prefix"], prefix["onset_N"]
    )
    assert (D, H, d) == (
        prefix["onset_D"],
        prefix["onset_H"],
        prefix["onset_depth"],
    )
    assert (
        hashlib.sha256(str(b).encode()).hexdigest()
        == prefix["onset_b_sha256"]
    )

    target = data["frontier"]["target"]
    frontier = [(D, H, b, d)]
    independent_counts = [1]
    for _ in range(target):
        children = []
        for state in frontier:
            for d_next in (1, 2):
                child = search_step(state, d_next)
                if child[2] % 2 == 1 and 3**child[0] > (1 << child[1]):
                    children.append(child)
        frontier = children
        independent_counts.append(len(frontier))
        assert frontier
    assert independent_counts == data["frontier"]["counts_by_length"]
    assert len(frontier) == data["frontier"]["survivors_at_target"] == 6

    certificate = data["certificate"]
    assert len(certificate) == target
    assert (
        hashlib.sha256(certificate.encode()).hexdigest()
        == data["replay"]["certificate_sha256"]
    )

    r_bar = (-C * pow(3**D, -1, 1 << H)) % (1 << H)
    for symbol in certificate:
        d_next = int(symbol)
        old_D, old_H, old_C, old_d, old_b = D, H, C, d, b
        predicted = search_step((D, H, b, d), d_next)
        C = 3**d * C + (1 << H)
        D += d
        H += 1 + d_next
        d = d_next
        P = 3**D
        Q = 1 << H
        b = least_positive(C * pow(Q, -1, P), P)
        assert (D, H, b, d) == predicted
        assert b % 2 == 1 and 3**D > Q

        new_r_bar = (-C * pow(P, -1, Q)) % Q
        a, remainder = divmod(P * new_r_bar + C, Q)
        assert remainder == 0 and a == b < P
        j, eta, _ = brute_lift(
            3**old_d * old_b + 1, P, 1 + d_next
        )
        assert eta == 1 and j % 2 == 0
        assert new_r_bar == r_bar + (1 << old_H) * j
        assert ((Q - C) * pow(P, -1, 2 * Q)) % (2 * Q) == new_r_bar
        r_bar = new_r_bar

    assert (D, H) == (
        data["replay"]["final_D"],
        data["replay"]["final_H"],
    )
    return {"frontier_depth": target, "survivors": len(frontier)}


def main() -> int:
    parser = argparse.ArgumentParser()
    base = Path(__file__).with_name("out")
    parser.add_argument(
        "--parity-json", type=Path, default=base / "parity_transfer.json"
    )
    parser.add_argument(
        "--enemy-json", type=Path, default=base / "all_odd_enemy.json"
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=base / "independent_check.json",
    )
    args = parser.parse_args()
    parity = json.loads(args.parity_json.read_text())
    enemy = json.loads(args.enemy_json.read_text())
    report = {
        "arithmetic": (
            "Python integers; corrections found by exhaustive enumeration"
        ),
        "parity": check_parity_artifact(parity),
        "enemy": check_enemy_artifact(enemy),
        "verdict": "PASS",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        "INDEPENDENT CHECK PASS: "
        f"{report['parity']['transitions']} parity transitions; "
        f"{report['enemy']['survivors']} enemy survivors"
    )
    print(f"artifact: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

