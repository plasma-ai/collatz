#!/usr/bin/env python3
"""Evidence for L209 (the s2 word-only wholesale kill + the
separation theorem).

What this checks
----------------
1. Canonical-checker gate: the dsc1 certificate checker is imported
   at runtime from L167's landed evidence home (custody: cited,
   never copied) and its selftest legs pass -- the LP-closure leg of
   Theorem A consumes L167's committed kill, so the gate keeps the
   checker's health observable beside this row.
2. Theorem A, q = 3 domain: the four kill families have
   (t, w)-CONSTANT K-window parity words -- CLIMB 1^K, DESC 0^K,
   JUMP_X1 0^K, JUMP_X 0^{K-1}1 (K = 5) -- constant across the full
   grid (t up to 601, both jump directions exercised by the grid
   itself: the t-jumps move t, the family parameter moves w).
3. Theorem A, general-q leg: the q-adapted climb anchors (the
   -(q-2)^{-1} mod 2^t progressions) have constant letter word 1^8
   at q in {3, 5, 9}.
4. Theorem B, forward witnesses: at q = 3: x = 9 word (2, 1) vs
   x = 11 word (1, 2); q = 5: 7 vs 9; q = 9: 11 vs 13 -- each pair
   has equal (r, E) = (2, 3) and different first letter e_0.
5. Theorem B, INTO-1 witness (pair convention, interiors > 1):
   227 -> 341 -> 1 ORBIT (1, 10) vs 213 -> 5 -> 1 ORBIT (7, 4),
   both (r, E) = (2, 11), e_0 = 1 vs 7; both chains replay forward
   exactly. The witness is re-FOUND by the backward tree from 1
   (FENCE: depth <= 4, letters e <= 20 -- the witness sits at
   depth 2), and the E = 11 fiber at (r, q) = (2, 3) is censused:
   it contains more than one word, so the witness is generic, not a
   boundary accident.
6. s4 ROW-ADJACENT LEG (FENCED: outside this row's statement; the
   verdict is cited by L208's label-discipline block and the door's
   candidate ledger): the fixed-point coordinate scalars
   v_2(x -+ 1/q) = nu_2(qx -+ 1) are nu_2 of affine integer forms
   (identity, exact Fraction valuations) -- standard potentials of
   the killed class -- and their family responses are affine: L3
   constant 1, L5 constant 0, L6 slope exactly 1 in t. The s4
   raw-scalar observable FAILS the bar by reduction.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick, t-grid to 200), ~0.3 s (default = full,
t-grid to 601).
"""

import os
import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.dyadic import v2, v2_fraction

HERE = os.path.dirname(os.path.abspath(__file__))
MATH_ROOT = os.path.abspath(os.path.join(HERE, *(['..'] * 5)))
L167_UTIL = os.path.join(MATH_ROOT, 'g0_cycles',
                         'L167_marf_no_decrease_certificate',
                         'evidence', 'util')

K = 5
W_GRID = [0, 1, 2, 7, 100]


def mixed_step(x):
    """One accelerated q = 3 step in the kill's mixed even/odd view."""
    if x % 2 == 0:
        return x // 2
    return (3 * x + 1) // 2


def parity_word(x, length):
    """Parity word of the length-window from x (1 = odd step)."""
    word = []
    for _ in range(length):
        word.append(x % 2)
        x = mixed_step(x)
    return tuple(word)


def odd_letters(q, c, x, r):
    """ORBIT-ordered odd-map letter word (e_0, ..., e_{r-1})."""
    word = []
    for _ in range(r):
        s = q * x + c
        e = v2(s)
        word.append(e)
        x = s >> e
    return tuple(word)


def jump_x_interior(t):
    """L6's odd interior point z = (2^{t+1} w~ - 1)/3, smallest odd
    valid w~ (re-derived from the family definition)."""
    for w_tilde in (1, 3, 5):
        numerator = 2 ** (t + 1) * w_tilde - 1
        if numerator % 3 == 0 and (numerator // 3) % 2 == 1:
            return numerator // 3, w_tilde
    raise AssertionError('no valid odd interior point')


def main():
    arguments = evidence_parser(
        'L209: word-only s2 observables fail the bar wholesale '
        '(constant window words on all four kill families); the '
        'first-letter machine does not factor through (r, E).').parse_args()
    checker = Checker()
    t_grid = [10, 50, 181, 200] if arguments.quick \
        else [10, 50, 181, 200, 601]

    # -- 1. canonical-checker gate (runtime import from L167's home) --
    sys.path.insert(0, L167_UTIL)
    import marf
    checker.check('gate: L167 checker enclosure witnesses re-proved',
                  marf.enclosure_witnesses_hold())
    killing = [marf.Row(marf.Qt.of(1), {}, {}, marf.Qt.of(-1)),
               marf.Row(marf.Qt.of(-1), {}, {}, marf.Qt.of(0))]
    checker.check('gate: Farkas cancellation known-answer kills',
                  marf.combination_kills(killing, [1, 1]))
    checker.check('gate: armed negative control (uncancelled alpha) refused',
                  not marf.combination_kills(killing, [1, 2]))

    # -- 2. Theorem A: window-word constancy on the four families -----
    expected = {
        'CLIMB': tuple([1] * K),
        'DESC': tuple([0] * K),
        'JUMP_X1': tuple([0] * K),
        'JUMP_X': tuple([0] * (K - 1) + [1]),
    }
    seen = {family: set() for family in expected}
    for t in t_grid:
        for w in W_GRID:
            seen['CLIMB'].add(parity_word(2 ** t * (2 * w + 1) - 1, K))
            seen['DESC'].add(parity_word(2 ** t * (2 * w + 1), K))
            seen['JUMP_X1'].add(
                parity_word(2 ** K * (2 ** t * (2 * w + 1) - 1), K))
        z, _ = jump_x_interior(t)
        seen['JUMP_X'].add(parity_word(2 ** (K - 1) * z, K))
    for family in ('CLIMB', 'DESC', 'JUMP_X1', 'JUMP_X'):
        checker.check(
            f'Theorem A: {family} window word == {expected[family]} '
            f'constant across the (t, w) grid',
            seen[family] == {expected[family]})

    # -- 3. Theorem A: general-q climb anchors, letter word 1^8 -------
    for q in (3, 5, 9):
        inverse = pow(q - 2, -1, 2 ** 210)
        words = set()
        for t in (181, 200, 210):
            base = (-inverse) % 2 ** t
            for w in (0, 1, 7):
                words.add(odd_letters(q, +1, base + 2 ** (t + 1) * w, 8))
        checker.check(
            f'Theorem A general-q: climb anchor letter word 1^8 constant '
            f'at q = {q} (-(q-2)^-1 mod 2^t progression)',
            words == {tuple([1] * 8)})

    # -- 4. Theorem B: forward witness pairs --------------------------
    forward_pairs = {3: (9, 11), 5: (7, 9), 9: (11, 13)}
    for q, (x1, x2) in forward_pairs.items():
        w1 = odd_letters(q, +1, x1, 2)
        w2 = odd_letters(q, +1, x2, 2)
        checker.check(
            f'Theorem B forward q = {q}: x = {x1} word {w1} vs x = {x2} '
            f'word {w2} -- same (r, E) = (2, 3), e_0 differs',
            w1 == (2, 1) and w2 == (1, 2)
            and sum(w1) == sum(w2) == 3 and w1[0] != w2[0])

    # -- 5. Theorem B: INTO-1 witness via the backward tree -----------
    # Backward tree from 1 at q = 3, c = +1 (FENCE: depth <= 4,
    # letters e <= 20); chains with interior value 1 are excluded.
    fibers = {}  # (r, E) -> {e_0: chain}
    frontier = [((1,), ())]
    for depth in range(1, 5):
        grown = []
        for values, word in frontier:
            v_next = values[0]
            for e in range(1, 21):
                numerator = 2 ** e * v_next - 1
                if numerator % 3 == 0:
                    v = numerator // 3
                    if v >= 1 and v % 2 == 1:
                        chain = (v,) + values
                        letters = (e,) + word
                        grown.append((chain, letters))
                        if all(u > 1 for u in chain[:-1]):
                            fibers.setdefault((depth, sum(letters)), {}) \
                                .setdefault(letters[0], chain)
        frontier = grown
    witness = fibers.get((2, 11), {})
    checker.check(
        'Theorem B INTO-1: backward tree (depth <= 4, e <= 20) finds the '
        'committed pair at (r, E) = (2, 11): chains (227, 341, 1) with '
        'e_0 = 1 and (213, 5, 1) with e_0 = 7',
        witness.get(1) == (227, 341, 1) and witness.get(7) == (213, 5, 1))
    checker.check(
        'Theorem B INTO-1: ORBIT words are (1, 10) and (7, 4), both '
        'summing to E = 11',
        odd_letters(3, +1, 227, 2) == (1, 10)
        and odd_letters(3, +1, 213, 2) == (7, 4))
    replay_ok = True
    for chain in ((227, 341, 1), (213, 5, 1)):
        for i in range(len(chain) - 1):
            s = 3 * chain[i] + 1
            replay_ok = replay_ok and (s >> v2(s)) == chain[i + 1]
    checker.check('Theorem B INTO-1: both chains replay forward exactly',
                  replay_ok)
    checker.check(
        'Theorem B INTO-1: the E = 11 fiber at (r, q) = (2, 3) contains '
        'more than one word (the witness is generic, not a boundary '
        'accident)', len(witness) >= 2)

    # -- 6. s4 row-adjacent leg (FENCED: outside this row's statement) --
    identity_ok = True
    for q in (3, 5, 9):
        for c in (1, -1):
            for x in range(1, 402, 2):
                identity_ok = identity_ok and v2(q * x + c) == \
                    v2_fraction(Fraction(x) + Fraction(c, q))
    checker.check(
        's4 (row-adjacent, fenced): v_2(x + c/q) = nu_2(qx + c) -- the '
        'coordinate scalars are nu_2 of affine integer forms (identity '
        'on odd x <= 401, q in {3, 5, 9}, both signs)', identity_ok)
    climb_response = all(
        v2(3 * (2 ** t * (2 * w + 1) - 1) + 1) == 1
        for t in t_grid for w in W_GRID)
    checker.check(
        's4 (row-adjacent, fenced): CLIMB response nu_2(3x + 1) == 1 '
        'constant in (t, w)', climb_response)
    jump_x1_response = all(
        v2(3 * (2 ** K * (2 ** t * (2 * w + 1) - 1)) + 1) == 0
        for t in t_grid for w in W_GRID)
    checker.check(
        's4 (row-adjacent, fenced): JUMP_X1 response nu_2(3x + 1) == 0 '
        'constant along the jump', jump_x1_response)
    slope_ok = True
    for t in t_grid:
        z, _ = jump_x_interior(t)
        slope_ok = slope_ok and v2(3 * z + 1) == t + 1
    checker.check(
        's4 (row-adjacent, fenced): JUMP_X interior response '
        'nu_2(3z + 1) == t + 1 exactly (affine, slope 1 in t) -- the '
        'raw scalar fails the bar by reduction', slope_ok)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
