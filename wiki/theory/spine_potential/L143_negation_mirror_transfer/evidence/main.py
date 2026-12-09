#!/usr/bin/env python3
"""Machine evidence for L143 (negation mirror transfer).

The claim is a certificate-level fixed-point theorem: no valid descent
certificate for 3n+1 over the ingredient dialect has a check set
invariant under the mirror substitution (cells r -> -r, valuation
anchors c -> -c, step data b -> -b). Its proof rests on finitely many
machine-checkable facts about the negation mirror s(x) = -x, exercised
here standalone with exact integer and Fraction arithmetic only:

  leg A  conjugacy: s . T_{a,b} . s = T_{a,-b} -- each parity branch
         determined as an affine map from two points (so the identity
         holds for ALL x of that parity, not just the sweep) and
         swept on integers for (3, 1), (3, -1), (5, 1);
  leg B  parity-word correspondence: the T_{a,-b}-parity word of x
         equals the T_{a,b}-parity word of -x, pointwise and
         cell-exhaustively mod 2^k; includes the cross-sign
         determinism lemma (the k-step word is a function of
         x mod 2^k over BOTH signs of representative);
  leg C  the T-form 3n-1 cycles on Z_{>=1} from seeds 1, 5, 17, and
         their s-images realized as T_{3,1}-cycles on negatives;
  leg D  b-blind transport: a check reading only (cell, parity word)
         has identical pass/fail tables for 3n+1 and 3n-1 under the
         cell bijection r -> -r, with BOTH verdicts realized
         (non-vacuous agreement), for the count check 2^e >= 3^p;
  leg E  the falsifier: the T_{3,-1}-orbit of 5 is the cycle
         {5, 7, 10}, never 1, while T_{3,-1}(1) = 1 (the bare target
         transfers coherently);
  leg F  mu data-level sanity: residue negation is a bijective
         involution mod 2^k and anchor negation is an involution
         (mirrored cells partition Z_{>=1});
  leg G  mutation falsifiability: (G1) a genuinely b-READING check
         (the count obligation conjoined with the dialect sentence
         b > 0) produces transport tables that DISAGREE (the b-blind
         hypothesis in leg D is load-bearing); (G2) refusing to flip
         b breaks the word correspondence (leg B is not a tautology);
         (G3) the falsifier is map-specific: the T_{3,1}-orbit of 5
         DOES reach 1.

Usage:
    python3 main.py           # full mode
    python3 main.py --quick   # reduced sweep bounds

Exit 0 = all legs green. Deterministic; no randomness, no floats.
Measured runtime: --quick ~0.05 s, full ~0.2 s (Python 3.13).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

COLLATZ = (3, 1)
MINUS = (3, -1)
FIVE = (5, 1)


def t_step(x: Any, ab: Any) -> Any:
    """The shortcut (T-form) map: x/2 for even x, (a x + b)/2 odd."""
    a, b = ab
    return x // 2 if x % 2 == 0 else (a * x + b) // 2


def mirror_ab(ab: Any) -> Any:
    """The mirror of step data (a, b) under s(x) = -x: (a, -b)."""
    a, b = ab
    return (a, -b)


def parity_word(x: Any, k: Any, ab: Any) -> Any:
    """The first k parities of the T_{a,b}-iteration of x."""
    word = []
    for _ in range(k):
        word.append(x % 2)
        x = t_step(x, ab)
    return tuple(word)


def cell_word(r: Any, k: Any, ab: Any) -> Any:
    """The parity word of the cell r mod 2^k (positive representative; well-definedness across representatives is leg B's determinism check, not an assumption here)."""
    n = r % (2**k)
    if n == 0:
        n = 2**k
    return parity_word(n, k, ab)


def mirror_cell(r: Any, k: Any) -> Any:
    """The mirror image of the cell r mod 2^k under s: (-r) mod 2^k."""
    return (-r) % (2**k)


def affine_of(f: Any, x0: Any, x1: Any) -> Any:
    """The (slope, intercept) of an affine map read off two points; an affine map is determined by two points, so agreement of two such interpolants proves the maps equal on the whole branch."""
    slope = Fraction(f(x1) - f(x0), x1 - x0)
    return (slope, f(x0) - slope * x0)


def leg_a(bound: Any) -> None:
    """Conjugacy -T_{a,b}(-x) == T_{a,-b}(x): each parity branch is affine, so two-point determination proves the branch identity for ALL x of that parity; then swept over 0 < |x| <= bound for three step data."""
    for ab in (COLLATZ, MINUS, FIVE):
        a, b = ab
        # odd branch: -T_{a,b}(-x) vs T_{a,-b}(x) at two odd points,
        # against the expected form (a x - b)/2.
        lhs = affine_of(lambda x, ab=ab: -t_step(-x, ab), 1, 3)
        rhs = affine_of(lambda x, ab=ab: t_step(x, mirror_ab(ab)), 1, 3)
        if not (lhs == rhs == (Fraction(a, 2), Fraction(-b, 2))):
            raise AssertionError(ab)
        # even branch at two even points, against x/2.
        lhs = affine_of(lambda x, ab=ab: -t_step(-x, ab), 2, 4)
        rhs = affine_of(lambda x, ab=ab: t_step(x, mirror_ab(ab)), 2, 4)
        if not (lhs == rhs == (Fraction(1, 2), Fraction(0))):
            raise AssertionError(ab)
        if not (mirror_ab(mirror_ab(ab)) == ab):
            raise AssertionError('check failed: mirror_ab(mirror_ab(ab)) == ab')
        for x in range(-bound, bound + 1):
            if x == 0:
                continue
            if not (-t_step(-x, ab) == t_step(x, mirror_ab(ab))):
                raise AssertionError((ab, x))
    print(f'leg A  conjugacy on three maps, |x| <= {bound}: green')


def leg_b(bound: Any, steps: Any, kmax: Any) -> None:
    """Word correspondence, pointwise then cell-exhaustive, plus the cross-sign determinism of cell words."""
    # pointwise iterate form: T'^i(x) = -T^i(-x), parity included.
    for x in range(-bound, bound + 1):
        if x == 0:
            continue
        y, z = x, -x
        for i in range(steps):
            if not (y % 2 == z % 2):
                raise AssertionError((x, i))
            y = t_step(y, MINUS)
            z = t_step(z, COLLATZ)
            if not (y == -z):
                raise AssertionError((x, i))
    # cell form: determinism across representatives of BOTH signs
    # (the mirror argument sends positive representatives of cell -r
    # to negative integers), then word_{3,-1}(r) == word_{3,1}(-r).
    for k in range(1, kmax + 1):
        m = 2**k
        for r in range(m):
            w = cell_word(r, k, COLLATZ)
            if not (w == parity_word(r + m, k, COLLATZ)):
                raise AssertionError((k, r))
            if not (w == parity_word(r - m, k, COLLATZ)):
                raise AssertionError((k, r))
            if not (cell_word(r, k, MINUS) == cell_word(mirror_cell(r, k), k, COLLATZ)):
                raise AssertionError((k, r))
    print(
        f'leg B  word correspondence: pointwise |x| <= {bound} '
        f'x {steps} steps, cells k <= {kmax}, both signs: green'
    )


def orbit_cycle(seed: Any, ab: Any, max_steps: Any = 64) -> Any:
    """The cycle through seed (seed must lie on it); the step bound makes a wrong-map mutation fail fast instead of looping."""
    cycle = [seed]
    n = t_step(seed, ab)
    while n != seed:
        if not (len(cycle) <= max_steps):
            raise AssertionError((seed, ab))
        cycle.append(n)
        n = t_step(n, ab)
    return cycle


def leg_c() -> None:
    """The three T-form 3n-1 cycles on Z_{>=1}; their negated members form T_{3,1}-cycles on the negatives, member by member."""
    cycles = [orbit_cycle(seed, MINUS) for seed in (1, 5, 17)]
    if not (cycles[0] == [1]):
        raise AssertionError('check failed: cycles[0] == [1]')
    if not (cycles[1] == [5, 7, 10]):
        raise AssertionError('check failed: cycles[1] == [5, 7, 10]')
    if not (len(cycles[2]) == 11):
        raise AssertionError('check failed: len(cycles[2]) == 11')
    for cyc in cycles:
        p = len(cyc)
        for i, x in enumerate(cyc):
            if not (t_step(-x, COLLATZ) == -cyc[(i + 1) % p]):
                raise AssertionError((cyc, i))
    print(
        'leg C  3n-1 cycles {1}, {5,7,10}, len-11; s-images are '
        'T-cycles on negatives: green'
    )


def count_check(word: Any) -> Any:
    """A concrete b-blind check: 2^e >= 3^p over the word's step counts (e = even steps, p = odd steps), exact integers."""
    p = sum(word)
    e = len(word) - p
    return 2**e >= 3**p


def transport_tables(k: Any, check: Any) -> Any:
    """Pass/fail tables of a word-only check over all cells mod 2^k for (3, 1), and for (3, -1) under the mirror cell bijection."""
    m = 2**k
    t_table = {r: check(cell_word(r, k, COLLATZ)) for r in range(m)}
    tp_table = {r: check(cell_word(mirror_cell(r, k), k, MINUS)) for r in range(m)}
    return t_table, tp_table


def leg_d(ks: Any) -> None:
    """b-blind transport with non-vacuity at each depth."""
    for k in ks:
        t_table, tp_table = transport_tables(k, count_check)
        if not (t_table == tp_table):
            raise AssertionError(k)
        if True not in t_table.values():
            raise AssertionError(k)
        if False not in t_table.values():
            raise AssertionError(k)
    print(
        f'leg D  b-blind count-check tables agree cell-for-cell, '
        f'both verdicts realized, k in {tuple(ks)}: green'
    )


def leg_e(max_steps: Any = 64) -> None:
    """The falsifier orbit and the fixed target."""
    values, n = [5], 5
    for _ in range(max_steps):
        n = t_step(n, MINUS)
        values.append(n)
    if not (1 not in values):
        raise AssertionError('check failed: 1 not in values')
    if not (set(values) == {5, 7, 10}):
        raise AssertionError('check failed: set(values) == {5, 7, 10}')
    if not (t_step(1, MINUS) == 1):
        raise AssertionError('check failed: t_step(1, MINUS) == 1')
    print("leg E  T'-orbit of 5 cycles {5,7,10}, never 1; T'(1) = 1: green")


def leg_f(kmax: Any) -> None:
    """Mu data-level sanity: negation is a bijective involution on residues mod 2^k, and anchor negation is an involution."""
    for k in range(1, kmax + 1):
        m = 2**k
        image = {mirror_cell(r, k) for r in range(m)}
        if not (image == set(range(m))):
            raise AssertionError(k)
        for r in range(m):
            if not (mirror_cell(mirror_cell(r, k), k) == r):
                raise AssertionError((k, r))
    for c in range(-64, 65):
        neg_c = -c
        if -neg_c != c:
            raise AssertionError('check failed: -(-c) == c')
    print(f'leg F  residue negation bijective involution, k <= {kmax}: green')


def breading_check(word: Any, b: Any) -> Any:
    """A genuinely b-READING check: the count obligation conjoined with the dialect sentence b > 0 (the step-data constant b is an ING ingredient, so its sign is a legitimate check ingredient -- exactly what the b-blind letter forbids reading)."""
    return count_check(word) and b > 0


def leg_g(ks: Any) -> None:
    """Mutation falsifiability: the legs above can fail."""
    # G1: a b-READING check -- the same predicate text evaluated with
    # each side's own b -- must break the transport agreement leg D
    # certifies for b-blind checks, non-vacuously.
    for k in ks:
        m = 2**k
        t_table = {
            r: breading_check(cell_word(r, k, COLLATZ), COLLATZ[1]) for r in range(m)
        }
        tp_table = {
            r: breading_check(cell_word(mirror_cell(r, k), k, MINUS), MINUS[1])
            for r in range(m)
        }
        if not (t_table != tp_table):
            raise AssertionError(k)
        if True not in t_table.values():
            raise AssertionError(k)
    # G2: refusing to flip b (mirroring cells only) breaks the word
    # correspondence at some cell.
    broken = any(
        cell_word(r, 6, COLLATZ) != cell_word(mirror_cell(r, 6), 6, COLLATZ)
        for r in range(2**6)
    )
    if not (broken):
        raise AssertionError('check failed: broken')
    # G3: the falsifier is map-specific: the T_{3,1}-orbit of 5
    # reaches 1.
    n, seen = 5, []
    for _ in range(16):
        n = t_step(n, COLLATZ)
        seen.append(n)
    if 1 not in seen:
        raise AssertionError('check failed: 1 in seen')
    print(
        'leg G  mutations detected (b-reading check, unflipped '
        'mirror, wrong-map falsifier): green'
    )


def main() -> Any:
    """Run the evidence verification suite."""
    quick = '--quick' in sys.argv[1:]
    if quick:
        leg_a(10**4)
        leg_b(1024, 20, 10)
        leg_d((6, 8))
        leg_g((6, 8))
    else:
        leg_a(10**5)
        leg_b(4096, 30, 12)
        leg_d((6, 8, 10))
        leg_g((6, 8, 10))
    leg_c()
    leg_e()
    leg_f(12 if not quick else 10)
    print(f'L143 evidence: all legs green ({"quick" if quick else "full"} mode)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
