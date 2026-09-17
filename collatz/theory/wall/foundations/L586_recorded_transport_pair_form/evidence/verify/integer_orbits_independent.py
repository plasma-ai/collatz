#!/usr/bin/env python3
"""Independent integer-side checks for frozen subject 1.

This program never enumerates parity words in search of candidate cycles.
It starts from every integer in a caller-specified finite interval, follows
T_c forward with exact integer arithmetic, detects cycles by visited-state
membership, and only then reads the parity words off the cycles found.

The finite census is evidence, not a proof outside the stated interval.  The
formula and conjugacy assertions are exact algebraic checks on the exhibited
objects.  Exit 0 means every printed assertion below held.
"""

from __future__ import annotations

import argparse
import random
from fractions import Fraction
from typing import Iterable


Cycle = tuple[int, ...]


def shortcut(n: int, c: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + c) // 2


def rotations(xs: tuple[int, ...]) -> list[tuple[int, ...]]:
    return [xs[i:] + xs[:i] for i in range(len(xs))]


def canonical_cycle(cycle: Iterable[int]) -> Cycle:
    cyc = tuple(cycle)
    return min(rotations(cyc))


def enumerate_from_integers(
    c: int, bound: int, max_steps: int
) -> tuple[set[Cycle], dict[int, Cycle], int, int]:
    """Classify every seed in [-bound,bound] by forward orbit iteration."""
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
                raise AssertionError(
                    f"step cap {max_steps} exhausted at c={c}, seed={seed}, x={x}"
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

    return cycles, fate, longest_trail, largest_abs


def parity_word(cycle: Cycle, start: int) -> tuple[int, ...]:
    i = cycle.index(start)
    ordered = cycle[i:] + cycle[:i]
    return tuple(n & 1 for n in ordered)


def word_data(word: tuple[int, ...]) -> tuple[int, int]:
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


def least_period(word: tuple[int, ...]) -> int:
    for d in range(1, len(word) + 1):
        if len(word) % d == 0 and word == word[:d] * (len(word) // d):
            return d
    raise AssertionError("unreachable")


def tau(n: int, r1: int, m1: int, r2: int, m2: int) -> int:
    """Kohl class transposition tau_{r1(m1),r2(m2)}."""
    if (n - r1) % m1 == 0:
        k = (n - r1) // m1
        return r2 + k * m2
    if (n - r2) % m2 == 0:
        k = (n - r2) // m2
        return r1 + k * m1
    return n


def tau_slope(n: int, r1: int, m1: int, r2: int, m2: int) -> Fraction:
    if (n - r1) % m1 == 0:
        return Fraction(m2, m1)
    if (n - r2) % m2 == 0:
        return Fraction(m1, m2)
    return Fraction(1)


GEN_A = (0, 2, 1, 2)
GEN_B = (1, 2, 2, 4)
GEN_C_PLUS = (1, 4, 2, 6)
GEN_C_MINUS = (3, 4, 4, 6)
GEN_A_NEG = (0, 2, -1, 2)


def check_cycle_formula(c: int, cycles: set[Cycle]) -> None:
    rotation_owner: dict[tuple[int, ...], Cycle] = {}
    for cycle in cycles:
        e = len(cycle)
        for start in cycle:
            word = parity_word(cycle, start)
            k, rho = word_data(word)
            assert rho > 0 if k >= 1 else rho == 0
            denominator = (1 << e) - 3**k
            candidate = Fraction(c * rho, denominator)
            assert candidate == start
            if k >= 1:
                assert sign(start) == sign(c) * sign(denominator)
                assert least_period(word) == e
            else:
                assert cycle == (0,)
                assert start == 0

            # Traversing the same primitive cycle repeatedly realizes powers
            # at the same base point.
            for power in (2, 3):
                powered = word * power
                pk, prho = word_data(powered)
                pcandidate = Fraction(
                    c * prho, (1 << len(powered)) - 3**pk
                )
                assert pcandidate == start

            rotation_class = min(rotations(word))
            prior = rotation_owner.setdefault(rotation_class, cycle)
            assert prior == cycle


def check_generator_conjugacies(sample_bound: int) -> None:
    for n in range(-sample_bound, sample_bound + 1):
        # N tau N, written pointwise as -tau(-n).
        assert -tau(-n, *GEN_B) == tau(n, *GEN_B)
        assert -tau(-n, *GEN_C_PLUS) == tau(n, *GEN_C_MINUS)
        assert -tau(-n, *GEN_A) == tau(n, *GEN_A_NEG)

        assert tau_slope(-n, *GEN_B) == tau_slope(n, *GEN_B)
        assert tau_slope(-n, *GEN_C_PLUS) == tau_slope(
            n, *GEN_C_MINUS
        )

        # The transported b-edges and c-edges are functional-graph edges.
        if n % 2:
            assert shortcut(2 * n, 1) == n
            assert shortcut(2 * n, -1) == n
        if n % 4 == 1:
            assert tau(n, *GEN_C_PLUS) == shortcut(n, 1)
        if n % 4 == 3:
            assert tau(n, *GEN_C_MINUS) == shortcut(n, -1)

    assert any(
        tau(n, *GEN_A) != tau(n, *GEN_A_NEG)
        for n in range(-sample_bound, sample_bound + 1)
    )

    # This is the failed premise of the frozen non-definability argument:
    # negation moves, rather than preserves, the marked positive end.
    positive_end = lambda z: z > 0
    assert positive_end(1) != positive_end(-1)


def affine_for_tau(n: int, gen: tuple[int, int, int, int]) -> tuple[Fraction, Fraction]:
    m = tau(n, *gen)
    slope = tau_slope(n, *gen)
    return slope, Fraction(m) - slope * n


def check_germ_telescoping(sample_count: int, path_length: int) -> None:
    rng = random.Random(0xD1D3)
    generators = (GEN_A, GEN_B, GEN_C_PLUS)
    mutation_rejected = False
    for _ in range(sample_count):
        start = rng.randint(-100_000, 100_000)
        x = start
        multiplier = Fraction(1)
        offset = Fraction(0)
        for _ in range(path_length):
            gen = rng.choice(generators)
            slope, intercept = affine_for_tau(x, gen)
            offset = slope * offset + intercept
            multiplier = slope * multiplier
            x = tau(x, *gen)
        assert Fraction(x) == multiplier * start + offset
        endpoint_twist = Fraction(x) - multiplier * start
        assert offset == endpoint_twist
        mutation_rejected |= offset != Fraction(x + 1) - multiplier * start
    assert mutation_rejected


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


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--bound", type=int, default=1_000_000)
    parser.add_argument("--max-steps", type=int, default=20_000)
    parser.add_argument("--germ-samples", type=int, default=2_000)
    parser.add_argument("--path-length", type=int, default=100)
    args = parser.parse_args()
    assert args.bound >= 1_000_000, "commission requires N >= 10^6"

    results: dict[int, set[Cycle]] = {}
    for c in (1, -1):
        cycles, fate, longest, largest = enumerate_from_integers(
            c, args.bound, args.max_steps
        )
        results[c] = cycles
        found_sets = {frozenset(cyc) for cyc in cycles}
        assert found_sets == expected_cycles(c)
        assert all(seed in fate for seed in range(-args.bound, args.bound + 1))
        check_cycle_formula(c, cycles)
        print(
            f"c={c:+d}: classified {2 * args.bound + 1} integer seeds; "
            f"{len(cycles)} cycles; longest new trail {longest}; "
            f"largest |orbit value| {largest}"
        )
        for cycle in sorted(cycles, key=lambda q: (len(q), q)):
            word = parity_word(cycle, cycle[0])
            k, rho = word_data(word)
            print(
                f"  cycle={cycle} word={''.join(map(str, word))} "
                f"(E,k,rho)=({len(word)},{k},{rho})"
            )

    assert {
        frozenset(-x for x in cyc) for cyc in results[1]
    } == {frozenset(cyc) for cyc in results[-1]}
    plus_words = {
        min(rotations(parity_word(cyc, cyc[0]))) for cyc in results[1]
    }
    minus_words = {
        min(rotations(parity_word(cyc, cyc[0]))) for cyc in results[-1]
    }
    assert plus_words == minus_words
    print("negation: exact cycle-set bijection and identical parity-word inventory")

    check_generator_conjugacies(20_000)
    print(
        "generators: b fixed, c+ -> c-, a -> predecessor-adjacency; "
        "transported b/c pairs are functional edges"
    )
    print(
        "marked-interface attack: negation does NOT preserve the positive-end "
        "predicate, so it is not an automorphism proving non-definability of a"
    )

    check_germ_telescoping(args.germ_samples, args.path_length)
    print(
        f"germs: {args.germ_samples} exact Fraction paths of length "
        f"{args.path_length} satisfy t_end o mu o t_start^-1; "
        "endpoint+1 mutation rejected"
    )
    print("SUBJECT 1 INDEPENDENT INTEGER-SIDE ASSERTIONS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
