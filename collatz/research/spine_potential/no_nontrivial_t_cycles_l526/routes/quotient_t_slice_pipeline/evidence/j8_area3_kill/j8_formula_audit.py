#!/usr/bin/env python3
"""Falsification harness for a retracted fixed-unit wrap identity.

The hypothesis tested here was stronger than Lemma AC: it asserted that one
fixed factor ``3*D_7`` identifies the absolute-coordinate D1 residue with
direct rho even at the wrap seam.  The recorded main run correctly fails on a
wrap case.  This file is retained as a failed-approach witness and is not a
verification dependency of the definition-first classification.
"""

from __future__ import annotations

import argparse
import json
import platform
import random
from pathlib import Path


PQS = [
    (1, 1),
    (2, 1),
    (3, 2),
    (8, 5),
    (19, 12),
    (65, 41),
    (84, 53),
    (485, 306),
    (1054, 665),
]
CF = [1, 1, 1, 2, 2, 3, 1, 5, 2]


def standard_word(j: int) -> tuple[int, ...]:
    a, b = (1,), (2,)
    if j == 0:
        return a
    if j == 1:
        return b
    for k in range(2, j + 1):
        a, b = b, b * CF[k] + a
    return b


def rho(word: list[int] | tuple[int, ...]) -> int:
    height = 0
    total = 0
    for e in word:
        if height < 0:
            raise ValueError("negative prefix height")
        total = 3 * total + (1 << height)
        height += e
    return total


def move(word: tuple[int, ...], seams: tuple[int, int, int], signs: tuple[int, int, int]) -> list[int]:
    out = list(word)
    q = len(out)
    for s, d in zip(seams, signs):
        out[(s - 1) % q] += d
        out[s % q] -= d
    return out


def compute(mutation: str, samples: int) -> dict:
    j = 8
    p, q = PQS[j]
    p1, q1 = PQS[j - 1]
    word = standard_word(j)
    heights = [0]
    for e in word:
        heights.append(heights[-1] + e)
    signed_D = (1 << p) - 3**q
    modulus = abs(signed_D)
    unit = (1 << p1) - 3**q1
    common = 1 if mutation == "omit_common_three" else 3
    base = ((-1) ** j) * common * (1 << (p + p1 - 2))

    rng = random.Random(0xD1A8)
    checked = 0
    attempts = 0
    mismatches = []
    required = [
        ((1, 2, q), (1, 1, -1)),
        ((1, q - 1, q), (-1, 1, 1)),
        ((2, 3, 4), (1, -1, 1)),
    ]
    candidates = list(required)
    while len(candidates) < samples + len(required):
        seams = tuple(sorted(rng.sample(range(1, q + 1), 3)))
        signs = tuple(rng.choice((-1, 1)) for _ in range(3))
        candidates.append((seams, signs))

    for seams, signs in candidates:
        attempts += 1
        moved = move(word, seams, signs)
        if min(moved) < 1:
            continue
        collapsed = base
        for s, d in zip(seams, signs):
            v = heights[s] - (1 if d < 0 else 0)
            collapsed += d * unit * (1 << v) * 3 ** (q - s)
        direct = 3 * unit * rho(moved)
        if collapsed % modulus != direct % modulus:
            mismatches.append(
                {
                    "seams": seams,
                    "signs": signs,
                    "collapsed_mod": collapsed % modulus,
                    "direct_mod": direct % modulus,
                }
            )
            if len(mismatches) >= 5:
                break
        checked += 1
        if checked >= samples:
            break

    failures = []
    if checked < samples:
        failures.append(f"only {checked}/{samples} letter-valid samples checked")
    if mismatches:
        failures.append(f"D1/direct-rho mismatches: {len(mismatches)}")
    return {
        "status": "pass" if not failures else "fail",
        "mutation": mutation,
        "python": platform.python_version(),
        "seed": "0xD1A8",
        "requested_samples": samples,
        "letter_valid_samples_checked": checked,
        "attempts": attempts,
        "wrap_seam_required_samples": 2,
        "mismatch_count": len(mismatches),
        "mismatches": mismatches,
        "failures": failures,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=2000)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("output") / "j8_formula_audit_output.json",
    )
    parser.add_argument(
        "--mutation",
        choices=("none", "omit_common_three"),
        default="none",
    )
    args = parser.parse_args()
    result = compute(args.mutation, args.samples)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
