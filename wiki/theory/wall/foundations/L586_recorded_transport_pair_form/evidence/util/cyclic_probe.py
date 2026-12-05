#!/usr/bin/env python3
"""Exact finite probe for the candidate L586 pair-form interface theorem.

This is finite corroboration, not a proof of the universal classification.
It uses Python integers and fractions.Fraction only.  Every check is explicit
and remains active under ``python -O``.

The output destination is caller-controlled and defaults to ``output/``
beside this script.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
from fractions import Fraction
from pathlib import Path
from typing import Iterable


Cycle = tuple[int, ...]
Word = tuple[int, ...]


class CheckFailure(RuntimeError):
    """Raised on the first failed certificate check."""


class Checker:
    def __init__(self) -> None:
        self.count = 0
        self.labels: list[str] = []

    def require(self, condition: bool, label: str) -> None:
        self.count += 1
        if not condition:
            raise CheckFailure(label)
        self.labels.append(label)


def shortcut(n: int, c: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + c) // 2


def rotations(xs: tuple[int, ...]) -> list[tuple[int, ...]]:
    return [xs[i:] + xs[:i] for i in range(len(xs))]


def canonical_cycle(cycle: Iterable[int]) -> Cycle:
    cyc = tuple(cycle)
    return min(rotations(cyc))


def canonical_word(word: Word) -> Word:
    return min(rotations(word))


def enumerate_from_integers(
    c: int, bound: int, max_steps: int, checker: Checker
) -> tuple[set[Cycle], dict[int, Cycle], int, int]:
    """Classify every seed in [-bound,bound] by exact forward iteration."""
    fate: dict[int, Cycle] = {}
    cycles: set[Cycle] = set()
    longest_trail = 0
    largest_abs = 0

    for seed in range(-bound, bound + 1):
        trail: list[int] = []
        first_at: dict[int, int] = {}
        x = seed
        while x not in fate and x not in first_at:
            if len(trail) >= max_steps:
                raise CheckFailure(
                    f"step cap {max_steps} exhausted at c={c}, "
                    f"seed={seed}, x={x}"
                )
            first_at[x] = len(trail)
            trail.append(x)
            largest_abs = max(largest_abs, abs(x))
            x = shortcut(x, c)

        longest_trail = max(longest_trail, len(trail))
        if x in first_at:
            cycle = canonical_cycle(trail[first_at[x] :])
            cycles.add(cycle)
        else:
            cycle = fate[x]
        for y in reversed(trail):
            fate[y] = cycle

    checker.require(
        all(seed in fate for seed in range(-bound, bound + 1)),
        f"c={c:+d}: every seed in the bounded inventory classified",
    )
    return cycles, fate, longest_trail, largest_abs


def parity_word(cycle: Cycle, start: int) -> Word:
    i = cycle.index(start)
    ordered = cycle[i:] + cycle[:i]
    return tuple(n & 1 for n in ordered)


def word_data(word: Word) -> tuple[int, int]:
    """Return (k,rho) in 2^E T_c^E(n)=3^k n+c*rho."""
    rho = 0
    k = 0
    for j, bit in enumerate(word):
        if bit:
            rho = 3 * rho + (1 << j)
            k += 1
    return k, rho


def sign(n: int) -> int:
    return (n > 0) - (n < 0)


def least_period(word: Word) -> int:
    for d in range(1, len(word) + 1):
        if len(word) % d == 0 and word == word[:d] * (len(word) // d):
            return d
    raise CheckFailure("least-period search exhausted")


def v2(n: int) -> int:
    if n <= 0:
        raise CheckFailure(f"v2 expects a positive integer, got {n}")
    return (n & -n).bit_length() - 1


def decode_word(e: int, k: int, rho: int) -> Word:
    """Recover the parity word from (E,k,rho) by 2-adic peeling."""
    if k == 0:
        if rho != 0:
            raise CheckFailure("k=0 with nonzero rho")
        return (0,) * e
    positions: list[int] = []
    remainder = rho
    for remaining_ones in range(k, 0, -1):
        j = v2(remainder)
        positions.append(j)
        remainder -= 3 ** (remaining_ones - 1) * (1 << j)
        if remainder < 0:
            raise CheckFailure("word decoder produced a negative remainder")
    if remainder != 0:
        raise CheckFailure(f"word decoder left remainder {remainder}")
    if positions != sorted(set(positions)) or positions[-1] >= e:
        raise CheckFailure(f"invalid decoded positions {positions} at E={e}")
    bits = [0] * e
    for j in positions:
        bits[j] = 1
    return tuple(bits)


def expected_cycles(c: int) -> set[frozenset[int]]:
    plus = {
        frozenset({0}),
        frozenset({1, 2}),
        frozenset({-1}),
        frozenset({-5, -7, -10}),
        frozenset(
            {-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34}
        ),
    }
    return plus if c == 1 else {frozenset(-x for x in cyc) for cyc in plus}


def check_cycle_inventory(
    c: int, cycles: set[Cycle], checker: Checker
) -> set[Word]:
    checker.require(
        {frozenset(cycle) for cycle in cycles} == expected_cycles(c),
        f"c={c:+d}: expected bounded numerical cycle inventory",
    )
    inventory: set[Word] = set()
    for cycle in cycles:
        ray_signs = {sign(n) for n in cycle}
        checker.require(
            len(ray_signs) == 1,
            f"c={c:+d}, cycle={cycle}: component cycle has one ray sign",
        )
        for start in cycle:
            word = parity_word(cycle, start)
            e = len(word)
            k, rho = word_data(word)
            denominator = (1 << e) - 3**k
            checker.require(
                denominator != 0,
                f"c={c:+d}, start={start}: nonzero cycle denominator",
            )
            checker.require(
                Fraction(c * rho, denominator) == start,
                f"c={c:+d}, start={start}: exact candidate reconstruction",
            )
            checker.require(
                decode_word(e, k, rho) == word,
                f"c={c:+d}, start={start}: (E,k,rho) reconstructs word",
            )
            if k:
                checker.require(
                    rho > 0,
                    f"c={c:+d}, start={start}: nontrivial rho positive",
                )
                checker.require(
                    sign(start) == c * sign(denominator),
                    f"c={c:+d}, start={start}: marked-end sign law",
                )
                checker.require(
                    least_period(word) == e,
                    f"c={c:+d}, start={start}: minimal cycle word primitive",
                )
                for power in (2, 3):
                    powered = word * power
                    pk, prho = word_data(powered)
                    checker.require(
                        Fraction(
                            c * prho,
                            (1 << len(powered)) - 3**pk,
                        )
                        == start,
                        f"c={c:+d}, start={start}: power {power} is same lap",
                    )
            else:
                checker.require(
                    cycle == (0,) and start == 0 and rho == 0,
                    f"c={c:+d}: all-even exception is exactly zero cycle",
                )
        word = canonical_word(parity_word(cycle, cycle[0]))
        checker.require(
            word not in inventory,
            f"c={c:+d}, word={word}: primitive class has unique component",
        )
        inventory.add(word)
    return inventory


def exhaustive_word_reconstruction(max_e: int, checker: Checker) -> int:
    tested = 0
    for e in range(1, max_e + 1):
        for mask in range(1 << e):
            word = tuple((mask >> j) & 1 for j in range(e))
            k, rho = word_data(word)
            checker.require(
                decode_word(e, k, rho) == word,
                f"word reconstruction E={e}, mask={mask}",
            )
            tested += 1
    return tested


def tau(n: int, r1: int, m1: int, r2: int, m2: int) -> int:
    if (n - r1) % m1 == 0:
        return r2 + ((n - r1) // m1) * m2
    if (n - r2) % m2 == 0:
        return r1 + ((n - r2) // m2) * m1
    return n


def tau_slope(n: int, r1: int, m1: int, r2: int, m2: int) -> Fraction:
    if (n - r1) % m1 == 0:
        return Fraction(m2, m1)
    if (n - r2) % m2 == 0:
        return Fraction(m1, m2)
    return Fraction(1)


GEN_A = (0, 2, 1, 2)
GEN_A_NEG = (0, 2, -1, 2)
GEN_B = (1, 2, 2, 4)
GEN_C_PLUS = (1, 4, 2, 6)
GEN_C_MINUS = (3, 4, 4, 6)


def check_transport_edges(sample_bound: int, checker: Checker) -> None:
    moved_a = False
    for n in range(-sample_bound, sample_bound + 1):
        checker.require(
            -tau(-n, *GEN_B) == tau(n, *GEN_B),
            f"b-generator negation conjugacy at n={n}",
        )
        checker.require(
            -tau(-n, *GEN_C_PLUS) == tau(n, *GEN_C_MINUS),
            f"c-generator twin conjugacy at n={n}",
        )
        moved_a |= -tau(-n, *GEN_A) == tau(n, *GEN_A_NEG) != tau(
            n, *GEN_A
        )
        if n % 2:
            checker.require(
                shortcut(2 * n, 1) == n and shortcut(2 * n, -1) == n,
                f"halving pair is a functional edge at odd n={n}",
            )
        if n % 4 == 1:
            checker.require(
                tau(n, *GEN_C_PLUS) == shortcut(n, 1),
                f"plus mixed-modulus pair is functional edge at n={n}",
            )
        if n % 4 == 3:
            checker.require(
                tau(n, *GEN_C_MINUS) == shortcut(n, -1),
                f"minus mixed-modulus pair is functional edge at n={n}",
            )
    checker.require(moved_a, "order-adjacency generator is not transported")


def affine_for_tau(
    n: int, generator: tuple[int, int, int, int]
) -> tuple[Fraction, Fraction]:
    endpoint = tau(n, *generator)
    slope = tau_slope(n, *generator)
    return slope, Fraction(endpoint) - slope * n


def check_germ_telescoping(
    sample_count: int, path_length: int, checker: Checker
) -> None:
    rng = random.Random(0x1586)
    generators = (GEN_A, GEN_B, GEN_C_PLUS)
    mutation_rejected = False
    for sample in range(sample_count):
        start = rng.randint(-100_000, 100_000)
        endpoint = start
        multiplier = Fraction(1)
        offset = Fraction(0)
        for _ in range(path_length):
            generator = rng.choice(generators)
            slope, intercept = affine_for_tau(endpoint, generator)
            # A germ formula must hold on the whole active residue class,
            # not merely interpolate the named endpoint.  Adding the lcm of
            # the two moduli preserves whichever branch is active.
            period = math.lcm(generator[1], generator[3])
            lifted = endpoint + period
            checker.require(
                Fraction(tau(lifted, *generator))
                == slope * lifted + intercept,
                f"germ sample {sample}: local affine formula on a lift",
            )
            if slope != 1:
                # Plant a genuine implementation mutation.  The reciprocal
                # slope is given an intercept that still fits the original
                # endpoint, so only the off-endpoint lift can reject it.
                bad_slope = 1 / slope
                bad_intercept = Fraction(tau(endpoint, *generator)) - (
                    bad_slope * endpoint
                )
                mutation_rejected |= (
                    Fraction(tau(lifted, *generator))
                    != bad_slope * lifted + bad_intercept
                )
            offset = slope * offset + intercept
            multiplier = slope * multiplier
            endpoint = tau(endpoint, *generator)
        checker.require(
            Fraction(endpoint) == multiplier * start + offset,
            f"germ sample {sample}: affine composition",
        )
        checker.require(
            offset == Fraction(endpoint) - multiplier * start,
            f"germ sample {sample}: endpoint coboundary",
        )
    checker.require(
        mutation_rejected,
        "reciprocal-slope germ implementation mutation rejected on a lift",
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bound", type=int, default=100_000)
    parser.add_argument("--max-steps", type=int, default=20_000)
    parser.add_argument("--word-depth", type=int, default=16)
    parser.add_argument("--germ-samples", type=int, default=500)
    parser.add_argument("--path-length", type=int, default=80)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
    )
    args = parser.parse_args(argv)
    if args.bound < 1 or args.word_depth < 1:
        print("bounds must be positive", file=sys.stderr)
        return 2

    checker = Checker()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    results: dict[int, set[Cycle]] = {}
    inventories: dict[int, set[Word]] = {}
    census: dict[str, object] = {}

    try:
        for c in (1, -1):
            cycles, fate, longest, largest = enumerate_from_integers(
                c, args.bound, args.max_steps, checker
            )
            results[c] = cycles
            inventories[c] = check_cycle_inventory(c, cycles, checker)
            census[f"{c:+d}"] = {
                "seed_count": 2 * args.bound + 1,
                "cycle_count": len(cycles),
                "longest_new_trail": longest,
                "largest_abs_orbit_value": largest,
                "cycles": [list(x) for x in sorted(cycles)],
                "words": [
                    "".join(map(str, word))
                    for word in sorted(inventories[c])
                ],
            }
            print(
                f"TWIN {c:+d}: classified {2 * args.bound + 1} seeds; "
                f"{len(cycles)} cycles; longest trail {longest}; "
                f"largest |value| {largest}"
            )

        checker.require(
            {
                frozenset(-x for x in cycle)
                for cycle in results[1]
            }
            == {frozenset(cycle) for cycle in results[-1]},
            "negation bijects bounded numerical cycle inventories",
        )
        checker.require(
            inventories[1] == inventories[-1],
            "PAIR CHECK (i): twins have identical unmarked word inventories",
        )
        checker.require(
            tuple(2 * shortcut(1, c) - 3 for c in (1, -1)) == (1, -1),
            "PAIR CHECK (ii): global bit separates marked interfaces",
        )

        # A deliberately wrong mark orientation must fail on every nonzero
        # cycle point; this makes the mark-law leg mutation-sensitive.
        wrong_mark_survives = True
        for c, cycles in results.items():
            for cycle in cycles:
                for start in cycle:
                    word = parity_word(cycle, start)
                    k, _ = word_data(word)
                    if not k:
                        continue
                    denominator = (1 << len(word)) - 3**k
                    wrong_mark_survives &= (
                        sign(start) == -c * sign(denominator)
                    )
        checker.require(
            not wrong_mark_survives,
            "PAIR CHECK (iii): reversed marked-end law rejected",
        )

        word_count = exhaustive_word_reconstruction(args.word_depth, checker)
        check_transport_edges(2_000, checker)
        check_germ_telescoping(
            args.germ_samples, args.path_length, checker
        )
    except CheckFailure as exc:
        print(f"L586 PROBE FAILED: {exc}", file=sys.stderr)
        return 1

    payload = {
        "arithmetic": "Python integers and fractions.Fraction",
        "bound": args.bound,
        "max_steps": args.max_steps,
        "word_depth": args.word_depth,
        "words_exhaustively_decoded": word_count,
        "germ_samples": args.germ_samples,
        "path_length": args.path_length,
        "substantive_check_count": checker.count,
        "census": census,
        "verdicts": {
            "unmarked_twin_inventories_agree": True,
            "global_bit_not_deletable": True,
            "all_found_nonzero_cycle_marks_match": True,
            "word_reconstruction": True,
            "transported_edges_component_local": True,
            "germ_coboundary": True,
        },
    }
    output = args.output_dir / "results.json"
    output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print("PAIR CHECK (i): unmarked twin inventories agree")
    print("PAIR CHECK (ii): I = sign(c) splits the marked pair")
    print("PAIR CHECK (iii): every found nonzero cycle mark obeys c*sign(D)")
    print(
        f"WORD CHECK: decoded all {word_count} words through E="
        f"{args.word_depth}"
    )
    print(
        f"GERM CHECK: {args.germ_samples} paths of length "
        f"{args.path_length}; reciprocal-slope lift mutation rejected"
    )
    print(f"wrote {output}")
    print("L586 EXACT FINITE PROBE PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
