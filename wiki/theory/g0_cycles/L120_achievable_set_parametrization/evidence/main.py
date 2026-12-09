#!/usr/bin/env python3
"""Evidence for L120 (achievable-set parametrization).

What this checks
----------------
1. Bijection, exhaustive on the rungs (5, 3), (7, 4), (8, 5): every
   shape-(n, k) word with s[0] = 1 maps to a valid displacement of
   the mechanical base word and back (round trip), and an independent
   recursive enumeration of valid displacements has the same count
   C(n-1, k-1).
2. Evaluation: on every word of those rungs AND on seeded random
   valid displacements at the deeper rung (27, 17), the mass
   evaluator sum_t M_t 2^{u_t} equals rho computed independently
   over the word (tools word_affine), and the fixed point rho/D
   equals the cycle-equation realizer (tools realizer).
3. Reachability: greedy block-move paths from the base to random
   targets at (27, 17) -- per-step validity (donor >= 2 before the
   move, all blocks >= 1 after), step count exactly
   sum |b_t - c_t| / 2, and the reversed path valid step by step.
4. Single-move shift algebra: every single move from the base word
   at (8, 5), and moves from random words at (27, 17): rho difference
   equals +S (later-to-earlier donation) or -S/2 (earlier-to-later),
   S the prefix-sum of affected masses at the current displacement.

Exact integer / Fraction arithmetic only. Deterministic (seeded).
Exit 0 iff all checks pass. Runtime: < 1 s (--quick trims the random
counts).
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction
from itertools import combinations, pairwise
from typing import Any

from tools import Checker, evidence_parser, realizer, word_affine

SMALL_RUNGS = ((5, 3), (7, 4), (8, 5))
DEEP_RUNG = (27, 17)


def base_positions(n: Any, k: Any) -> Any:
    """Mechanical (Sturmian) rung word 1-positions p_t = floor(tn/k)."""
    return [t * n // k for t in range(k)]


def masses(n: Any, k: Any) -> Any:
    """M_t = 3^(k-1-t) 2^(p_t) of the base word."""
    return [3 ** (k - 1 - t) * 2**p for t, p in enumerate(base_positions(n, k))]


def word_of_positions(n: Any, positions: Any) -> Any:
    """The 0/1 word with ones at the given positions."""
    word = [0] * n
    for p in positions:
        word[p] = 1
    return tuple(word)


def displacement_valid(n: Any, k: Any, u: Any) -> Any:
    """u_0 = 0, shifted positions strictly increasing in [0, n-1]."""
    if u[0] != 0:
        return False
    shifted = [p + du for p, du in zip(base_positions(n, k), u)]
    return all(0 <= q <= n - 1 for q in shifted) and all(
        a < b for a, b in pairwise(shifted)
    )


def valid_displacements(n: Any, k: Any) -> Any:
    """Independent recursive enumeration of all valid displacements."""
    base = base_positions(n, k)

    def extend(prefix: Any, last: Any) -> Any:
        t = len(prefix)
        if t == k:
            yield tuple(prefix)
            return
        for q in range(last + 1, n):
            yield from extend([*prefix, q - base[t]], q)

    yield from extend([0], 0)


def mass_rho(n: Any, k: Any, u: Any) -> Any:
    """The evaluator sum_t M_t 2^(u_t) (negative u_t via Fractions, asserted integral)."""
    total = sum(Fraction(m) * Fraction(2) ** du for m, du in zip(masses(n, k), u))
    if not (total.denominator == 1):
        raise AssertionError('check failed: total.denominator == 1')
    return int(total)


def composition_of_positions(n: Any, positions: Any) -> Any:
    """Cyclic block sizes c_t (gap from the t-th one to the next)."""
    return [positions[t + 1] - positions[t] for t in range(len(positions) - 1)] + [
        n - positions[-1]
    ]


def positions_of_composition(composition: Any) -> Any:
    """Partial sums p'_t = c_0 + ... + c_(t-1)."""
    positions, running = [0], 0
    for c in composition[:-1]:
        running += c
        positions.append(running)
    return positions


def greedy_path(n: Any, source: Any, target: Any) -> Any:
    """Single block-moves source -> target; yields each intermediate composition, asserting donor legality per step."""
    b = list(source)
    while b != list(target):
        i = next(t for t in range(len(b)) if b[t] > target[t])
        j = next(t for t in range(len(b)) if b[t] < target[t])
        if not (b[i] >= 2):
            raise AssertionError('donor must hold >= 2')
        b[i] -= 1
        b[j] += 1
        if not (all(c >= 1 for c in b) and sum(b) == n):
            raise AssertionError('check failed: all(c >= 1 for c in b) and sum(b) == n')
        yield i, j, list(b)


def random_valid_displacement(n: Any, k: Any, rng: Any) -> Any:
    """A uniform random word of the rung, as a displacement."""
    positions = [0, *sorted(rng.sample(range(1, n), k - 1))]
    return tuple(q - p for q, p in zip(positions, base_positions(n, k)))


def main() -> Any:
    """Run the evidence verification suite."""
    parser = evidence_parser(
        'Verify the L120 achievable-set parametrization in exact arithmetic.'
    )
    arguments = parser.parse_args()
    checker = Checker()
    rng = random.Random(20260723)
    n_deep, k_deep = DEEP_RUNG

    # 1 + 2. exhaustive small rungs
    for n, k in SMALL_RUNGS:
        d = 2**n - 3**k
        checker.check(f'rung ({n}, {k}): positive side (D = {d} > 0)', d > 0)
        base = base_positions(n, k)
        words_ok = eval_ok = True
        count = 0
        for tail in combinations(range(1, n), k - 1):
            positions = [0, *list(tail)]
            u = tuple(q - p for q, p in zip(positions, base))
            word = word_of_positions(n, positions)
            count += 1
            if not displacement_valid(n, k, u):
                words_ok = False
            back = [p + du for p, du in zip(base, u)]
            if word_of_positions(n, back) != word:
                words_ok = False
            _, rho = word_affine(word)
            if mass_rho(n, k, u) != rho:
                eval_ok = False
            if realizer(word) != Fraction(rho, d):
                eval_ok = False
        enumerated = sum(1 for _ in valid_displacements(n, k))
        checker.check(
            f'rung ({n}, {k}): bijection, all {count} words '
            '<-> valid displacements (round trip)',
            words_ok,
        )
        checker.check(
            f'rung ({n}, {k}): independent displacement '
            f'enumeration count = {enumerated}',
            enumerated == count,
        )
        checker.check(
            f'rung ({n}, {k}): evaluator = rho over the word; fixed point = realizer',
            eval_ok,
        )

    # 2. deep rung, random displacements
    samples = 50 if arguments.quick else 200
    d_deep = 2**n_deep - 3**k_deep
    deep_ok = True
    for _ in range(samples):
        u = random_valid_displacement(n_deep, k_deep, rng)
        if not displacement_valid(n_deep, k_deep, u):
            deep_ok = False
        positions = [p + du for p, du in zip(base_positions(n_deep, k_deep), u)]
        word = word_of_positions(n_deep, positions)
        _, rho = word_affine(word)
        if mass_rho(n_deep, k_deep, u) != rho:
            deep_ok = False
        if realizer(word) != Fraction(rho, d_deep):
            deep_ok = False
    checker.check(
        f'rung {DEEP_RUNG}: evaluator and realizer on '
        f'{samples} random valid displacements',
        deep_ok,
    )

    # 3. reachability by greedy block-moves
    targets = 5 if arguments.quick else 20
    base_comp = composition_of_positions(n_deep, base_positions(n_deep, k_deep))
    reach_ok = True
    for _ in range(targets):
        u = random_valid_displacement(n_deep, k_deep, rng)
        positions = [p + du for p, du in zip(base_positions(n_deep, k_deep), u)]
        target = composition_of_positions(n_deep, positions)
        path = list(greedy_path(n_deep, base_comp, target))
        distance = sum(abs(b - c) for b, c in zip(base_comp, target))
        if len(path) != distance // 2:
            reach_ok = False
        if path and path[-1][2] != target:
            reach_ok = False
        # the reversed path is legal move by move
        back = list(greedy_path(n_deep, target, base_comp))
        if len(back) != distance // 2:
            reach_ok = False
    checker.check(
        f'rung {DEEP_RUNG}: greedy block-move paths to '
        f'{targets} random targets (per-step validity, '
        'exact length, both directions)',
        reach_ok,
    )

    # 4. single-move shift algebra
    def shift_checks(n: Any, k: Any, u: Any, exhaustive_pairs: Any) -> Any:
        base = base_positions(n, k)
        positions = [p + du for p, du in zip(base, u)]
        comp = composition_of_positions(n, positions)
        _, rho_here = word_affine(word_of_positions(n, positions))
        mass = masses(n, k)
        ok = True
        for i, j in exhaustive_pairs:
            if i == j or comp[i] < 2:
                continue
            moved = list(comp)
            moved[i] -= 1
            moved[j] += 1
            new_positions = positions_of_composition(moved)
            if any(not 0 <= q <= n - 1 for q in new_positions):
                continue
            _, rho_moved = word_affine(word_of_positions(n, new_positions))
            lo, hi = min(i, j), max(i, j)
            s = sum(
                Fraction(mass[t]) * Fraction(2) ** u[t] for t in range(lo + 1, hi + 1)
            )
            expected = s if j < i else -s / 2
            if Fraction(rho_moved - rho_here) != expected:
                ok = False
        return ok

    n_small, k_small = 8, 5
    all_pairs = [(i, j) for i in range(k_small) for j in range(k_small)]
    checker.check(
        'rung (8, 5): single-move shift algebra, every move from the base word',
        shift_checks(n_small, k_small, (0,) * k_small, all_pairs),
    )
    words = 10 if arguments.quick else 30
    deep_pairs = [(i, j) for i in range(k_deep) for j in range(k_deep)]
    moves_ok = all(
        shift_checks(
            n_deep, k_deep, random_valid_displacement(n_deep, k_deep, rng), deep_pairs
        )
        for _ in range(words)
    )
    checker.check(
        f'rung {DEEP_RUNG}: single-move shift algebra from '
        f'{words} random words (all block pairs)',
        moves_ok,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
