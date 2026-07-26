#!/usr/bin/env python3
"""Evidence for L70 (negation pairing law over the cousin rigs).

What this checks
----------------
1. Word transport (I): for m in {3, 5}, exhaustively for every class
   s in [0, 2^l) and every l <= 18 (quick 8), the forced parity word
   of s under (m,+1) equals the forced parity word of
   neg_l(s) = (-s) mod 2^l under (m,-1).
2. State transport (II): exhaustively for every s != 0 and l <= 16
   (quick 8), state^{(m,-1)}(neg_l(s)) = phi(state^{(m,+1)}(s)) with
   phi(A, u) = (A, A - u); s = 0 carries state (1, 0) in both rigs
   and phi(1, 0) = (1, 1) != (1, 0) (the exceptional class); the
   fixed classes of neg_l are exactly {0, 2^{l-1}} (scan l <= 12,
   arithmetic identity beyond), and transport at s = 2^{l-1} is
   asserted explicitly at every checked level.
3. Count identity and set surgery (III): at full precision, for
   l <= 20 (quick 10), S^-_l = phi(S^+_l minus {(1,0)}) union
   {(1,0)} as an exact set identity, hence |S^-_l| = |S^+_l|; the
   one-point facts feeding it -- the state (1, 0) arises in the (+)
   rig from s = 0 ONLY, and (1, 1) is never a (+) state -- are
   asserted per level.
4. Boundary deviation law (IV): for l <= 24 (quick 12) and every
   j <= 8, the brute-force count difference
   Delta(l,j) = |pi_j(S^-_l)| - |pi_j(S^+_l)| equals
   [(1,1) not in pi_j(S)] - [(1,0) not in pi_j(S)] with
   S = S^+_l minus {(1,0)}, so Delta in {-1, 0, +1}. The nonzero
   cells are pinned: for m = 3 exactly the 12 recorded cells (1,1),
   (2,2), (2,3), (3,2), (3,3), (4,4), (5,4), (6,4), (8,5), (9,5),
   (16,6), (17,6), all Delta = +1, and no others at l <= 24, j <= 8
   (quick: exactly the 10 cells with l <= 12); for m = 5 the pattern
   genuinely differs -- (1,1) has Delta = -1, (4,3) is a cell, (9,5)
   is not, 12 cells in all at l <= 24, j <= 8.
5. Mutation falsifiability: (a) the corrupted involution
   phi'(A, u) = (A, A + u) MUST break the set identity; (b) applying
   transport at the exceptional class s = 0 MUST fail; (c) the
   carry-less negation s -> bitwise-complement(s) MUST break word
   transport -- proving the checks can detect a false law.

Exact integer arithmetic only (states packed into 64-bit codes, see
util/pairing.py). Deterministic. Built on the shared ``tools``
harness. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~50 s (default = full; the level-24
sweeps of check 4 dominate).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser
from util.pairing import (ABITS, level_iter, mask_pair, phi_code,
                          pi8_pair, pow_table, word_iter)

MS = (3, 5)
CODE_10 = 0              # packed state (A, u) = (1, 0): a = 0, u = 0
CODE_11 = 1 << ABITS     # packed state (A, u) = (1, 1): a = 0, u = 1
P8_10 = 1 << 8           # packed mod-2^8 pair (1, 0)
P8_11 = (1 << 8) | 1     # packed mod-2^8 pair (1, 1)
CELLS_M3 = {(1, 1), (2, 2), (2, 3), (3, 2), (3, 3), (4, 4), (5, 4),
            (6, 4), (8, 5), (9, 5), (16, 6), (17, 6)}


def check_word_transport(checker, m, lmax):
    """(I) exhaustive word transport, plus the mutation leg (c)."""
    ok = True
    mutant_caught = False
    for (l, wp), (_, wm) in zip(word_iter(m, 1, lmax),
                                word_iter(m, -1, lmax)):
        n = 1 << l
        for s in range(n):
            if wp[s] != wm[(n - s) % n]:
                ok = False
        if l <= 6:  # (c): complement without the +1 carry must fail
            for s in range(n):
                if wp[s] != wm[(n - 1) ^ s]:
                    mutant_caught = True
                    break
    checker.check(f'm={m}: (I) word transport exhaustive, l <= {lmax}',
                  ok)
    checker.check(f'm={m}: carry-less negation mutant breaks word '
                  f'transport', mutant_caught)


def check_state_transport(checker, m, lmax):
    """(II) exhaustive state transport with the exceptional class."""
    powm = pow_table(m, lmax)
    ok = fixed_ok = half_ok = s0_exceptional = mutant_caught = True
    for (l, cp), (_, cm) in zip(level_iter(m, 1, lmax),
                                level_iter(m, -1, lmax)):
        n = 1 << l
        half = n >> 1
        for s in range(1, n):
            if cm[(n - s) % n] != phi_code(cp[s], powm):
                ok = False
        # s = 0: state (1, 0) both rigs; phi moves it off itself
        if not (cp[0] == CODE_10 and cm[0] == CODE_10
                and phi_code(CODE_10, powm) == CODE_11
                and CODE_11 != CODE_10):
            s0_exceptional = False
        # the other fixed class transports normally (s = 2^{l-1})
        if cm[half] != phi_code(cp[half], powm):
            half_ok = False
        # fixed classes of neg_l are exactly {0, 2^{l-1}}
        if l <= 12:
            fixed = {s for s in range(n) if (n - s) % n == s}
            if fixed != {0, half}:
                fixed_ok = False
        # (b): transport applied at s = 0 must fail
        if cm[0] == phi_code(cp[0], powm):
            mutant_caught = False
    checker.check(f'm={m}: (II) state transport exhaustive off s=0, '
                  f'l <= {lmax}', ok)
    checker.check(f'm={m}: s=0 exceptional -- state (1,0) both rigs, '
                  f'phi(1,0) = (1,1) != (1,0)', s0_exceptional)
    checker.check(f'm={m}: fixed classes of neg_l are exactly '
                  f'{{0, 2^(l-1)}} (scan l <= 12)', fixed_ok)
    checker.check(f'm={m}: transport holds at the other fixed class '
                  f's = 2^(l-1)', half_ok)
    checker.check(f'm={m}: transport at s=0 fails (mutation leg: the '
                  f'exclusion is necessary)', mutant_caught)


def check_sets_and_deviation(checker, m, lset, ldev):
    """(III) set surgery at l <= lset and (IV) deviations at l <= ldev.

    One lockstep sweep of both rigs to l = ldev; full-precision sets
    are only materialized for l <= lset, the mod-2^8 projections all
    the way up.
    """
    powm = pow_table(m, ldev)
    set_ok = onept_ok = law_ok = True
    phi_mutant_caught = False
    cells = {}
    for (l, cp), (_, cm) in zip(level_iter(m, 1, ldev),
                                level_iter(m, -1, ldev)):
        p8_plus = set()
        p8_minus = set()
        p8_s = set()
        n_10 = 0
        has_11 = False
        for code in cp:
            p = pi8_pair(code, powm)
            p8_plus.add(p)
            if code == CODE_10:
                n_10 += 1
            else:
                p8_s.add(p)
            if code == CODE_11:
                has_11 = True
        for code in cm:
            p8_minus.add(pi8_pair(code, powm))
        # one-point facts: (1,0) from s = 0 only; (1,1) never
        if n_10 != 1 or cp[0] != CODE_10 or has_11:
            onept_ok = False
        if l <= lset:
            sp = set(cp)
            sm = set(cm)
            surgery = {phi_code(c, powm) for c in sp if c != CODE_10}
            surgery.add(CODE_10)
            if sm != surgery or len(sm) != len(sp):
                set_ok = False
            if l <= 6:  # (a): corrupted involution must break it
                bad = {(((c >> ABITS) + powm[c & AMASK_LOCAL]) << ABITS)
                       | (c & AMASK_LOCAL)
                       for c in sp if c != CODE_10}
                bad.add(CODE_10)
                if bad != sm:
                    phi_mutant_caught = True
        for j in range(1, 9):
            dj = len({mask_pair(p, j) for p in p8_minus}) \
                - len({mask_pair(p, j) for p in p8_plus})
            sj = {mask_pair(p, j) for p in p8_s}
            pred = (P8_11 not in sj) - (P8_10 not in sj)
            if dj != pred or pred not in (-1, 0, 1):
                law_ok = False
            if dj != 0:
                cells[(l, j)] = dj
    checker.check(f'm={m}: (III) set identity S^- = phi(S^+ minus '
                  f'{{(1,0)}}) union {{(1,0)}} and count equality, '
                  f'l <= {lset}', set_ok)
    checker.check(f'm={m}: one-point facts -- (1,0) only from s=0, '
                  f'(1,1) never a (+) state, l <= {ldev}', onept_ok)
    checker.check(f'm={m}: corrupted involution (A,u)->(A,A+u) breaks '
                  f'the set identity', phi_mutant_caught)
    checker.check(f'm={m}: (IV) Delta(l,j) = bracket law, in '
                  f'{{-1,0,+1}}, l <= {ldev}, j <= 8', law_ok)
    if m == 3:
        expect = {c: 1 for c in CELLS_M3 if c[0] <= ldev}
        checker.check(f'm=3: nonzero cells are exactly the recorded '
                      f'{len(expect)} cells, all Delta = +1, '
                      f'l <= {ldev}', cells == expect)
    else:
        props = (cells.get((1, 1)) == -1 and (4, 3) in cells
                 and (9, 5) not in cells)
        checker.check(f'm=5: sign-flip pattern -- Delta(1,1) = -1, '
                      f'(4,3) a cell, (9,5) not, l <= {ldev}', props)
        if ldev >= 24:
            checker.check('m=5: 12 nonzero cells in all at l <= 24, '
                          'j <= 8', len(cells) == 12)


AMASK_LOCAL = (1 << ABITS) - 1


def main():
    arguments = evidence_parser('Verify L70: the negation pairing law '
                                '-- word/state transport, exact count '
                                'identity, boundary deviation law.'
                                ).parse_args()
    checker = Checker()
    quick = arguments.quick
    lword = 8 if quick else 18
    lstate = 8 if quick else 16
    lset = 10 if quick else 20
    ldev = 12 if quick else 24
    for m in MS:
        check_word_transport(checker, m, lword)
        check_state_transport(checker, m, lstate)
        check_sets_and_deviation(checker, m, lset, ldev)
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
