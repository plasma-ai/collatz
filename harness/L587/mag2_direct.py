#!/usr/bin/env python3
"""Disjoint direct reproduction of L587's magnitude-two base scans.

Enumeration primitive: lower mechanical words from floor differences.
Arithmetic primitive: clear the least power-of-two denominator of rho and use
ordinary integer divisibility.  No candidate code, standard-word recursion,
Wronskian identity, collapse, or modular inverse is used.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


LEVELS = {
    3: (8, 5),
    4: (19, 12),
    6: (84, 53),
}


def mechanical_word(p: int, q: int) -> tuple[int, ...]:
    return tuple(((i + 1) * p) // q - (i * p) // q for i in range(q))


def move_at_seam(
    word: tuple[int, ...], seam: int, delta: int
) -> tuple[int, ...]:
    """Move at seam ``seam`` in 0-based cyclic indexing.

    The changed pair is (seam-1, seam), with wrap at seam 0.
    """

    moved = list(word)
    moved[(seam - 1) % len(word)] += delta
    moved[seam] -= delta
    return tuple(moved)


def rotate(word: tuple[int, ...], cut: int) -> tuple[int, ...]:
    return word[cut:] + word[:cut]


def rho_cleared(word: tuple[int, ...]) -> tuple[int, int]:
    """Return (N,h) with N = 2^h rho(word), h minimal and N integral."""

    prefixes = [0]
    height = 0
    for letter in word:
        height += letter
        prefixes.append(height)
    term_heights = prefixes[:-1]
    shift = max(0, -min(term_heights))
    q = len(word)
    numerator = sum(
        3 ** (q - 1 - i) * 2 ** (term_heights[i] + shift)
        for i in range(q)
    )
    return numerator, shift


def hit(word: tuple[int, ...], modulus: int) -> bool:
    numerator, _ = rho_cleared(word)
    return numerator % modulus == 0


@dataclass(frozen=True)
class Counts:
    canonical: int
    canonical_hits: int
    redundant: int
    redundant_hits: int
    invalid: int
    rotation_mismatches: int
    hit_rows: tuple[tuple[int, int, tuple[int, ...], int, int], ...]


def census(p: int, q: int, modulus: int) -> Counts:
    base = mechanical_word(p, q)
    canonical = canonical_hits = redundant = redundant_hits = 0
    invalid = rotation_mismatches = 0
    hit_rows: list[tuple[int, int, tuple[int, ...], int, int]] = []

    for seam in range(q):
        for delta in (2, -2):
            moved = move_at_seam(base, seam, delta)
            canonical += 1
            invalid += int(min(moved) <= 0)
            base_hit = hit(moved, modulus)
            canonical_hits += int(base_hit)
            if base_hit:
                numerator, shift = rho_cleared(moved)
                hit_rows.append((seam, delta, moved, numerator, shift))

            # All cuts except cut=seam present this same absolute seam as an
            # interior seam.  This independently reproduces the candidate's
            # q-1 redundant presentations per canonical row.
            for cut in range(q):
                if cut == seam:
                    continue
                redundant += 1
                rotated_hit = hit(rotate(moved, cut), modulus)
                redundant_hits += int(rotated_hit)
                rotation_mismatches += int(rotated_hit != base_hit)

    return Counts(
        canonical,
        canonical_hits,
        redundant,
        redundant_hits,
        invalid,
        rotation_mismatches,
        tuple(hit_rows),
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control",
        action="store_true",
        help="replace the j=4 conductor by 1; a real exclusion checker must fail",
    )
    args = parser.parse_args()

    expected = {
        3: (10, 1, 40, 4),
        4: (24, 0, 264, 0),
        6: (106, 0, 5512, 0),
    }
    checks: list[tuple[str, bool]] = []

    for j, (p, q) in LEVELS.items():
        conductor = abs(2**p - 3**q)
        modulus = 1 if args.control and j == 4 else conductor
        counts = census(p, q, modulus)
        ec, eh, er, erh = expected[j]
        checks.extend(
            [
                (f"j={j} canonical count", counts.canonical == ec),
                (f"j={j} canonical hits", counts.canonical_hits == eh),
                (f"j={j} redundant count", counts.redundant == er),
                (f"j={j} redundant hits", counts.redundant_hits == erh),
                (f"j={j} all magnitude-two words invalid", counts.invalid == ec),
                (f"j={j} rotation verdicts agree", counts.rotation_mismatches == 0),
            ]
        )
        print(
            f"j={j} p={p} q={q} D={conductor} modulus_used={modulus} "
            f"canonical={counts.canonical} hits={counts.canonical_hits} "
            f"redundant={counts.redundant} redundant_hits={counts.redundant_hits} "
            f"invalid={counts.invalid} rotation_mismatches={counts.rotation_mismatches}"
        )
        for seam, delta, word, numerator, shift in counts.hit_rows:
            print(
                f"  hit seam0={seam} delta={delta} word={list(word)} "
                f"2^h*rho={numerator} h={shift} quotient={numerator // modulus}"
            )

    for name, passed in checks:
        print(f"{'PASS' if passed else 'FAIL'} {name}")
    verdict = all(passed for _, passed in checks)
    print(f"CONTROL={args.control}")
    print(f"VERDICT={'PASS' if verdict else 'FAIL'}")
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
