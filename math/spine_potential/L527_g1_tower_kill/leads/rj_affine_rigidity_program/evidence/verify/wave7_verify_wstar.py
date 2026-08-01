#!/usr/bin/env python3
"""Disjoint exact-arithmetic verifier for the WSTAR guarded corridor.

The frozen author leg builds a long prefix and classifies pd times with a
right-to-left suffix maximum.  This leg never classifies global pd times.
Instead it checks the proof's *local next-guard certificates* directly, one
block transition at a time, and independently reconstructs the finite
parity-vector bijection by exhaustive residue inversion.

All decisions use Python integers.  The default bounds are finite and explicit.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class Block:
    j: int
    word: str
    guard: int


def binary_words(length: int) -> list[str]:
    """Generate lexicographic binary words by integer decoding, not product()."""
    return [format(value, f"0{length}b") for value in range(1 << length)]


def enumerate_passes(passes: int) -> list[str]:
    words: list[str] = []
    for ceiling in range(1, passes + 1):
        for length in range(1, ceiling + 1):
            words.extend(binary_words(length))
    return words


def blocks(passes: int, short_guard: bool) -> list[Block]:
    words = enumerate_passes(passes)
    result: list[Block] = []
    guard = 1
    for j, word in enumerate(words, start=1):
        result.append(Block(j, word, guard))
        q = len(word)
        guard = max(1, q) if short_guard else 2 * q + 2 * j + 2
    return result


def local_run_lengths(gadget: str) -> list[int]:
    """Forward local scans; the terminal zero certifies every returned run."""
    answer: list[int] = []
    for start in range(len(gadget)):
        run = 0
        while start + run < len(gadget) and gadget[start + run] == "1":
            run += 1
        answer.append(run)
    return answer


def parity_word(residue: int, length: int) -> str:
    x = residue
    out: list[str] = []
    for _ in range(length):
        odd = x & 1
        out.append("1" if odd else "0")
        x = (3 * x + 1) // 2 if odd else x // 2
    return "".join(out)


def evaluate(passes: int, cylinder_depth: int, short_guard: bool) -> tuple[int, list[str]]:
    bs = blocks(passes, short_guard)
    failures = 0
    lines: list[str] = []
    minimum_gadget_margin: int | None = None
    minimum_guard_floor_margin: int | None = None

    # Compare every position in gadget j with the next guard, using only the
    # local word and exact coordinate difference.  A positive margin is an
    # explicit later B-witness and therefore kills pd at that position.
    for left, right in zip(bs, bs[1:]):
        q = len(left.word)
        gadget = "0" + left.word + "0"
        runs = local_run_lengths(gadget)
        for offset, run in enumerate(runs):
            distance = q + 2 - offset
            margin = 3 * right.guard - 3 * run - 2 * distance
            minimum_gadget_margin = margin if minimum_gadget_margin is None else min(minimum_gadget_margin, margin)
            if margin <= 0:
                failures += 1

        # If 5a is below the claimed threshold then the next guard must beat
        # this guard-run position.  This proves the contrapositive of Claim 2
        # without identifying which positions are globally pd.
        threshold = 3 * right.guard - 2 * q - 4
        if not short_guard and threshold < 6 * left.j + 2:
            failures += 1
        for depth in range(1, left.guard + 1):
            if 5 * depth < threshold:
                margin = 3 * right.guard - 5 * depth - 2 * q - 4
                minimum_guard_floor_margin = margin if minimum_guard_floor_margin is None else min(minimum_guard_floor_margin, margin)
                if margin <= 0:
                    failures += 1

    lines.append(
        f"LOCAL_GUARD_CERTIFICATES blocks={len(bs)} transitions={max(0, len(bs) - 1)} "
        f"min_gadget_margin={minimum_gadget_margin} "
        f"min_contrapositive_margin={minimum_guard_floor_margin}"
    )

    # Inventory count, derived from the pass definition rather than substring
    # scanning: every K-word is listed exactly once in each pass m >= K.
    words = enumerate_passes(passes)
    inventory_failures = 0
    for length in range(1, passes + 1):
        expected = passes - length + 1
        for word in binary_words(length):
            got = sum(candidate == word for candidate in words)
            if got != expected:
                inventory_failures += 1
    failures += inventory_failures
    lines.append(
        f"INFINITE_LANGUAGE_FINITE_CERT lengths=1..{passes} "
        f"count_formula=passes-length+1 failures={inventory_failures}"
    )

    # Independent finite inverse of Q: enumerate residues, not words, and make
    # sure their pre-step parity strings are every binary word exactly once.
    residue_to_word = {
        residue: parity_word(residue, cylinder_depth)
        for residue in range(1 << cylinder_depth)
    }
    image = set(residue_to_word.values())
    cylinder_failures = int(len(image) != (1 << cylinder_depth))
    for word in binary_words(cylinder_depth):
        if sum(value == word for value in residue_to_word.values()) != 1:
            cylinder_failures += 1
    failures += cylinder_failures
    lines.append(
        f"PARITY_CYLINDER_INVERSION depth={cylinder_depth} "
        f"residues={len(residue_to_word)} image={len(image)} "
        f"failures={cylinder_failures}"
    )
    return failures, lines


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--passes", type=int, default=6)
    parser.add_argument("--cylinder-depth", type=int, default=9)
    parser.add_argument("--mutate-short-guard", action="store_true")
    args = parser.parse_args()
    if not (2 <= args.passes <= 9):
        parser.error("--passes must lie in [2,9]")
    if not (1 <= args.cylinder_depth <= 14):
        parser.error("--cylinder-depth must lie in [1,14]")

    failures, lines = evaluate(args.passes, args.cylinder_depth, args.mutate_short_guard)
    for line in lines:
        print(line)

    if args.mutate_short_guard:
        print(f"MUTANT_SHORT_GUARD failures={failures} (nonzero is required)")
        return 1 if failures else 0

    mutant_failures, _ = evaluate(args.passes, args.cylinder_depth, True)
    if mutant_failures == 0:
        failures += 1
    print(f"MUTATION_CONTROL short_guard_failures={mutant_failures}")
    print(f"WSTAR_DISJOINT failures={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
