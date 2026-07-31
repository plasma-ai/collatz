#!/usr/bin/env python3
"""Independent direct-letter audit of L584 Lemma P.

The author's plateau leg builds W incrementally and compares bit masks with
XOR/popcount.  This leg instead computes every floor e(n) independently by
binary search with the defining integer comparison 3^j <= 2^n, then performs
ordinary per-letter Hamming scans over every phase.  It imports no target code.
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

PIN = "bfee10d38d829b5326df0e757213070aea9bde8d"
TARGET = "math/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index.md"
TARGET_BLOB = "2bfa9911735c9590103019a367bfb8341481c186"

RUNGS = [
    (1, 1, 2, 1),
    (3, 2, 8, 5),
    (19, 12, 65, 41),
    (84, 53, 485, 306),
    (1054, 665, 24727, 15601),
    (50508, 31867, 125743, 79335),
    (176251, 111202, 301994, 190537),
]


def bind(root: Path) -> None:
    got = subprocess.run(
        ["git", "rev-parse", f"{PIN}:{TARGET}"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if got != TARGET_BLOB:
        raise AssertionError(f"frozen L584 card mismatch: got {got}, want {TARGET_BLOB}")
    print(f"PASS frozen input: {PIN}:{TARGET} -> {got}")


def e_exact(n: int) -> int:
    """max{j: 3^j <= 2^n}, recomputed from scratch."""
    lo, hi = 0, n + 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if 3**mid <= 1 << n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def canonical_word(length: int) -> list[int]:
    floors = [e_exact(n) for n in range(length + 1)]
    return [floors[n + 1] - floors[n] for n in range(length)]


def profile(h: int, q: int) -> list[int]:
    # Directly evaluate the two floors in the statement.
    return [
        (2 * q * (n + 1) - 1) // (2 * h)
        - (2 * q * n - 1) // (2 * h)
        for n in range(h)
    ]


def phase_defects(
    word: list[int], comparator: list[int], start: int, length: int, phase: int
) -> int:
    h = len(comparator)
    return sum(
        word[start + j] != comparator[(phase + j) % h] for j in range(length)
    )


def audit_rung(word: list[int], h: int, q: int, hp: int) -> None:
    c = profile(h, q)
    n_len = h + hp - 2
    fixed_bad = [
        n for n in range(n_len + 2) if word[n] != c[n % h]
    ]
    if fixed_bad != [0, n_len + 1]:
        raise AssertionError(
            f"({h},{q}) fixed-phase defects {fixed_bad}, want [0,{n_len + 1}]"
        )

    endpoint_values: list[tuple[int, int, int, int]] = []
    for phase in range(h):
        endpoint_values.append(
            (
                phase_defects(word, c, 0, n_len + 1, phase),
                phase_defects(word, c, 0, n_len + 2, phase),
                phase_defects(word, c, 1, n_len, phase),
                phase_defects(word, c, 1, n_len + 1, phase),
            )
        )
    minima = tuple(min(row[i] for row in endpoint_values) for i in range(4))
    if minima != (1, 2, 0, 1):
        raise AssertionError(f"({h},{q}) endpoint minima {minima}")
    print(
        f"PASS ({h},{q}) direct letters, all {h} phases: "
        f"fixed bad={fixed_bad}; endpoint minima={minima}"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--max-h", required=True, type=int)
    args = parser.parse_args()
    root = args.root.resolve()
    bind(root)

    selected = [row for row in RUNGS if row[0] <= args.max_h]
    if not selected:
        raise AssertionError("the declared bound selects no rung")
    horizon = max(h + hp for h, _q, hp, _qp in selected) + 2
    word = canonical_word(horizon)
    for h, q, hp, _qp in selected:
        audit_rung(word, h, q, hp)

    # A concrete mutation: changing the mid-cell offset -1 to +1 already
    # changes C(0) at the (3,2) rung, so this leg is not a tautological census.
    h, q = 3, 2
    wrong_c0 = (2 * q + 1) // (2 * h) - 1 // (2 * h)
    if wrong_c0 == profile(h, q)[0]:
        raise AssertionError("offset-sign mutation was not detected")
    print(
        "PASS failing input named: replacing the numerator offset -1 by +1 "
        f"changes C(0) from {profile(h, q)[0]} to {wrong_c0}"
    )
    print(
        f"ALL PASS: independent direct-floor/full-phase plateau audit "
        f"through h={selected[-1][0]}"
    )


if __name__ == "__main__":
    main()
