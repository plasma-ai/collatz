#!/usr/bin/env python3
"""Independent, no-import replay of the decisive near-critical certificates.

This file intentionally does not import keyhole_common.py or any other attack
driver.  It recomputes the normalization, carry recurrence, reads, exact class
counts, and complete boundary-ray trajectories directly from the definitions.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


V = 6
MASK = 127
RUNGS = ((84, 53), (233, 147))
EXPECTED_READS = {(84, 53): [6, 35, 57], (233, 147): [6, 173]}
EXPECTED_LEVELS = {
    (84, 53): {
        6: 947637980764525816356,
        7: 315879326921508605452,
    },
    (233, 147): {
        6: 782933359827393401844917277564447409110759290358188704743027425756,
    },
}


class Checks:
    def __init__(self) -> None:
        self.count = 0
        self.failed: list[str] = []

    def demand(self, name: str, condition: bool, shown: object) -> None:
        self.count += 1
        if not condition:
            self.failed.append(name)
        print(f"[{'ok' if condition else 'FAIL'}] {name}: {shown}")


def D_of(A: int, K: int) -> int:
    return abs(2**A - 3**K)


def nu2(n: int) -> int:
    answer = 0
    while n % 2 == 0:
        n //= 2
        answer += 1
    return answer


def normalized_base(m: int, A: int, D: int) -> int:
    residue = m - 2**A
    X = (D * residue) % 2**A
    return (-X) % D


def recurrence_states(m: int, A: int, D: int) -> list[int]:
    B = normalized_base(m, A, D)
    states = []
    for _ in range(A + 1):
        states.append(B)
        B = (B + (B % 2) * D) // 2
    return states


def raw_reads(m: int, A: int, D: int) -> list[int]:
    answer = []
    for h, B in enumerate(recurrence_states(m, A, D)):
        if h >= V and B % 2 == 1 and 2**V * B < D:
            if ((m >> (h - V)) & MASK) == 2**V:
                answer.append(h)
    return answer


def step(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def walk(seed: int) -> list[int]:
    values = [seed]
    while values[-1] != 1:
        values.append(step(values[-1]))
        if len(values) > 10000:
            raise AssertionError("trajectory cap exceeded")
    return values


def odd_in_interval(lo: int, hi: int) -> int:
    return 0 if lo > hi else (hi + 1) // 2 - lo // 2


def independent_level_count(A: int, D: int, h: int) -> int:
    """Alternate sum over even quotient strips, without head helpers."""
    L = 2 ** (A - h)
    q = (D - 1) // 64
    answer = 0
    j = 2
    while j * D - q < L:
        lower_B = max(1, j * D - (L - 1))
        answer += odd_in_interval(lower_B, q)
        j += 2
    return answer


def ray_row(A: int, K: int) -> dict[str, object]:
    D = D_of(A, K)
    m = 3 * 2 ** (A - 1)
    seed = 2 * m
    states = recurrence_states(m, A, D)
    values = walk(seed)
    visits = [n for n in values if n.bit_length() - 1 == A]
    base = normalized_base(m, A, D)
    return {
        "A": A,
        "K": K,
        "D": str(D),
        "m": str(m),
        "seed": str(seed),
        "base": str(base),
        "twin_certificate": ((-base) * pow(2 ** (A - 1), -1, D)) % D,
        "endpoint_A_minus_1": str(states[A - 1]),
        "reads": raw_reads(m, A, D),
        "steps": len(values) - 1,
        "visits": [str(n) for n in visits],
        "visit_reads": [raw_reads(n, A, D) for n in visits],
    }


def carry1_row(A: int, K: int) -> dict[str, object]:
    D = D_of(A, K)
    L = 2 ** (A - V)
    x = 2 * D - 1
    rho = x * pow(D, -1, L) % L
    R = 2**V * rho
    m = 2**A + R
    states = recurrence_states(m, A, D)
    return {
        "m": str(m),
        "R": str(R),
        "h0": nu2(R),
        "base": str(normalized_base(m, A, D)),
        "endpoint_6": str(states[V]),
        "reads": raw_reads(m, A, D),
    }


def write(out: Path, payload: dict[str, object]) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "independent_boundary_verify.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("output") / "independent",
    )
    args = parser.parse_args()
    checks = Checks()
    rows = []

    # Hostile finite replay of the universal ray mechanism for arbitrary odd D.
    hostile = 0
    for A in range(7, 21):
        for D in range(3, 258, 2):
            m = 3 * 2 ** (A - 1)
            states = recurrence_states(m, A, D)
            eligible = [
                h
                for h in range(V, A + 1)
                if ((m >> (h - V)) & MASK) == 2**V
            ]
            if eligible != [A - 1] or states[A - 1] != D - 1 or raw_reads(m, A, D):
                hostile += 1
    checks.demand(
        "universal boundary ray survives arbitrary-odd-D hostile sweep",
        hostile == 0,
        {"cells": 14 * 128, "failures": hostile},
    )

    for A, K in RUNGS:
        D = D_of(A, K)
        checks.demand(
            f"({A},{K}) near-critical pin",
            D % 2 == 1 and 127 * D < 2**A,
            {"D_bits": D.bit_length(), "margin": f"{127*D}/{2**A}"},
        )
        ray = ray_row(A, K)
        checks.demand(
            f"({A},{K}) independent boundary-ray replay",
            ray["twin_certificate"] == 1
            and int(ray["endpoint_A_minus_1"]) == D - 1
            and ray["reads"] == []
            and ray["steps"] == A + 5
            and ray["visits"] == [ray["m"]]
            and ray["visit_reads"] == [[]],
            ray,
        )
        carry1 = carry1_row(A, K)
        checks.demand(
            f"({A},{K}) independent carry-1 sharpness replay",
            carry1["h0"] == V
            and int(carry1["base"]) == 64
            and int(carry1["endpoint_6"]) == 1
            and carry1["reads"] == EXPECTED_READS[(A, K)],
            carry1,
        )
        levels = {
            h: independent_level_count(A, D, h)
            for h in range(V, A)
            if independent_level_count(A, D, h)
        }
        checks.demand(
            f"({A},{K}) independent quotient-strip count",
            levels == EXPECTED_LEVELS[(A, K)],
            levels,
        )
        rows.append(
            {
                "A": A,
                "K": K,
                "ray": ray,
                "carry1": carry1,
                "level_counts": {str(k): str(v) for k, v in levels.items()},
            }
        )

    payload = {"rungs": rows, "checks": checks.count, "failures": checks.failed}
    write(args.out, payload)
    print(
        f"VERDICT: {'PASS' if not checks.failed else 'FAIL'} "
        f"({checks.count} checks, {len(checks.failed)} failures)"
    )
    return 1 if checks.failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

