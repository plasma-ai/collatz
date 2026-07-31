#!/usr/bin/env python3
"""Disjoint finite attack on the cylinder-equivalence mechanism.

The author evidence advances affine recurrences and closed-form residues.
This reproduction instead enumerates ordinary integer seeds, runs the actual
T map, and inverts the resulting finite itinerary permutation by brute force.
It uses only exact Python integers.

# rerun: .fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python .fractal/main.collatz.verify_wstar_chain/harness/lot1/cylinder_equivalence_reproduction.py --depth 16 --bound 63
# mutation rerun: .fractal/main.collatz.verify_wstar_chain/tmp/venv/bin/python .fractal/main.collatz.verify_wstar_chain/harness/lot1/cylinder_equivalence_reproduction.py --depth 16 --bound 63 --mutate cylinder
"""

from __future__ import annotations

import argparse


def t_step(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def itinerary(n: int, length: int) -> tuple[int, ...]:
    bits: list[int] = []
    for _ in range(length):
        bits.append(n & 1)
        n = t_step(n)
    return tuple(bits)


def cylinder_maps(depth: int) -> list[dict[tuple[int, ...], int]]:
    """Invert the finite itinerary map by exhaustive seed enumeration."""
    maps: list[dict[tuple[int, ...], int]] = [{(): 0}]
    for length in range(1, depth + 1):
        table: dict[tuple[int, ...], int] = {}
        for seed in range(1 << length):
            word = itinerary(seed, length)
            if word in table:
                raise AssertionError(
                    f"cylinder collision input=length:{length},word:{word},"
                    f"seeds:{table[word]},{seed}"
                )
            table[word] = seed
        if len(table) != 1 << length:
            raise AssertionError(
                f"cylinder omission input=length:{length},"
                f"count:{len(table)},expected:{1 << length}"
            )
        maps.append(table)
    return maps


def representatives(
    word: tuple[int, ...], maps: list[dict[tuple[int, ...], int]]
) -> list[int]:
    return [maps[length][word[:length]] for length in range(len(maps))]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--depth", type=int, default=16)
    parser.add_argument("--bound", type=int, default=63)
    parser.add_argument("--mutate", choices=("none", "cylinder"), default="none")
    args = parser.parse_args()
    if args.depth < 8:
        raise SystemExit("--depth must be at least 8")
    if not 0 <= args.bound < (1 << args.depth):
        raise SystemExit("--bound must lie in [0,2^depth)")

    try:
        maps = cylinder_maps(args.depth)
        if args.mutate == "cylinder":
            target_word = itinerary(5, 8)
            maps[8][target_word] = 6

        seeds = (0, 1, 2, 3, 5, 17, 31, 64, 255, 1024)
        stabilization_rows: list[tuple[int, int]] = []
        for seed in seeds:
            word = itinerary(seed, args.depth)
            reps = representatives(word, maps)
            for length, rep in enumerate(reps):
                expected = seed % (1 << length) if length else 0
                if rep != expected:
                    raise AssertionError(
                        f"nonnegative-realizer input=seed:{seed},N:{length},"
                        f"expected:{expected},got:{rep}"
                    )
            first_stable = seed.bit_length()
            if any(rep != seed for rep in reps[first_stable:]):
                raise AssertionError(
                    f"stabilization input=seed:{seed},N0:{first_stable},"
                    f"tail:{reps[first_stable:]}"
                )
            stabilization_rows.append((seed, first_stable))

        bounded_words = 0
        stabilization_start = args.bound.bit_length()
        full_map = maps[args.depth]
        for word in full_map:
            reps = representatives(word, maps)
            if max(reps) <= args.bound:
                bounded_words += 1
                tail = reps[stabilization_start:]
                if any(value != tail[0] for value in tail):
                    raise AssertionError(
                        f"bounded-nonconstant input=word:{word},"
                        f"bound:{args.bound},tail:{tail}"
                    )
        if bounded_words != args.bound + 1:
            raise AssertionError(
                f"bounded-count input=depth:{args.depth},bound:{args.bound},"
                f"expected:{args.bound + 1},got:{bounded_words}"
            )

        negative_rows: list[tuple[int, int, int]] = []
        for value in (-1, -3, -5, -17):
            word = itinerary(value, args.depth)
            reps = representatives(word, maps)
            for length, rep in enumerate(reps):
                expected = value % (1 << length) if length else 0
                if rep != expected:
                    raise AssertionError(
                        f"negative-2adic input=value:{value},N:{length},"
                        f"expected:{expected},got:{rep}"
                    )
            negative_rows.append((value, reps[-2], reps[-1]))
        if itinerary(-1, args.depth) != (1,) * args.depth:
            raise AssertionError("negative-boundary input=value:-1 is not all ones")

        print(
            "PASS cylinder permutation: "
            f"all {1 << args.depth} words at depth {args.depth} have one "
            "least representative"
        )
        print(
            "PASS bounded attack: "
            f"{bounded_words} towers with every R_N <= {args.bound}; "
            f"all constant from N={stabilization_start}"
        )
        print(f"PASS nonnegative realizers: {stabilization_rows}")
        print(
            "PASS excluded negative 2-adic integers grow: "
            f"{negative_rows}; value -1 gives the all-ones word"
        )
        print(
            "FAIL-INPUTS: a duplicate/omitted finite itinerary; a bounded "
            "tower nonconstant after 2^N > bound; a seed with R_N != seed "
            "mod 2^N; or an admitted negative 2-adic integer"
        )
        return 0
    except AssertionError as exc:
        print(f"FAIL {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
