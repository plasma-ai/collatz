#!/usr/bin/env python3
"""Evidence for L491 (negation conjugation and its transducer).

What this checks
----------------
1. Conjugation (i): for every rig (m, b), m in {3, 5}, b in {+1, -1},
   and every integer |x| <= 3000: T_{(m,-b)}(-x) = -T_{(m,b)}(x) and
   parity(-x) = parity(x); word equality word_l^{(m,-b)}(-x) =
   word_l^{(m,b)}(x) on the same range at l = 12.
2. Well-definedness mod 2^l: T(s + 2^l t) = T(s) + m^{parity(s)}
   2^{l-1} t for all s in [0, 2^l), l <= 10, t in {-2, -1, 1, 2},
   both m, both b -- the one-line affine step behind the descent of
   word_l to classes.
3. Transducer correctness (ii): the 2-state LSB-first transducer
   (A: 0/0->A, 1/1->B; B: 0/1->B, 1/0->B) computes
   neg_l(s) = (2^l - s) mod 2^l on every input s in [0, 2^l) for
   every l <= 14 (quick 8), including s = 0 (all-zeros in, all-zeros
   out).
4. Relation involution (ii): |R_l^{(m,b)}| = 2^l (graph of a
   function) and R_l^{(m,-b)} = {(neg_l(s), w) : (s, w) in
   R_l^{(m,b)}} as an exact set equality, for l <= 14 (quick 8),
   both m.
5. Fusion principle (iii): on the live extension-state assignment
   sigma_l(s) = (m^{a_l(s)}, T^l(s)) at full precision, Psi_l and
   its converse are BOTH right-unique for every l <= 12 (quick 8),
   both m -- so the principle applies and the reachable-state counts
   coincide (asserted); and the converse of the principle FAILS in
   general: an explicit 4-class synthetic assignment has equal
   reachable-state counts while Psi is not right-unique, witnessing
   that count coincidence never implies fusion (the sufficient-only
   direction discipline).
6. Mutation falsifiability: (a) a corrupted transducer (state B
   copies instead of flipping) MUST disagree with arithmetic
   negation; (b) the carry-less negation s -> bitwise-complement(s)
   MUST break the relation involution -- proving the checks can
   detect a false mechanism.

Exact integer arithmetic only. Deterministic. Built on the shared
``tools`` harness; claim-local machinery in util/conjugation.py.
Exit 0 iff all checks pass.

Runtime: ~0.15 s (--quick), ~0.4 s (default = full).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser
from util.conjugation import (TRANSDUCER, relation, right_unique,
                              state, t_step, transducer_neg, word)

MS = (3, 5)
X_RANGE = 3000


def check_conjugation(checker, m):
    """(i) on |x| <= 3000, both b, plus word equality at l = 12."""
    ok = words_ok = True
    for b in (1, -1):
        for x in range(-X_RANGE, X_RANGE + 1):
            if t_step(-x, m, -b) != -t_step(x, m, b) \
                    or ((-x) & 1) != (x & 1):
                ok = False
        for x in range(-X_RANGE, X_RANGE + 1):
            if word(-x, 12, m, -b) != word(x, 12, m, b):
                words_ok = False
    checker.check(f'm={m}: (i) conjugation T_(m,-b)(-x) = -T_(m,b)(x) '
                  f'and parity, |x| <= {X_RANGE}, both b', ok)
    checker.check(f'm={m}: (i) word equality word_12(-x) under (m,-b) '
                  f'= word_12(x) under (m,b), |x| <= {X_RANGE}',
                  words_ok)


def check_well_definedness(checker, m):
    """Step 2: the affine one-step identity behind class descent."""
    ok = True
    for b in (1, -1):
        for l in range(1, 11):
            n = 1 << l
            for s in range(n):
                me = m if s & 1 else 1
                for t in (-2, -1, 1, 2):
                    if t_step(s + n * t, m, b) != \
                            t_step(s, m, b) + me * (n // 2) * t:
                        ok = False
    checker.check(f'm={m}: T(s + 2^l t) = T(s) + m^parity(s) 2^(l-1) '
                  f't, l <= 10, both b', ok)


def check_transducer(checker, lmax):
    """(ii) transducer = arithmetic negation; mutation leg (a)."""
    ok = True
    mutant_caught = False
    bad = dict(TRANSDUCER)
    bad[('B', 0)] = (0, 'B')  # state B copies instead of flipping
    bad[('B', 1)] = (1, 'B')
    for l in range(1, lmax + 1):
        n = 1 << l
        for s in range(n):
            if transducer_neg(s, l) != (n - s) % n:
                ok = False
            if not mutant_caught \
                    and transducer_neg(s, l, bad) != (n - s) % n:
                mutant_caught = True
    checker.check(f'(ii) 2-state transducer computes neg_l on every '
                  f'input, l <= {lmax}', ok)
    checker.check('corrupted transducer (B copies) disagrees with '
                  'arithmetic negation', mutant_caught)


def check_relation_involution(checker, m, lmax):
    """(ii) relation identity as set equality; mutation leg (b)."""
    ok = size_ok = True
    mutant_caught = False
    for l in range(1, lmax + 1):
        n = 1 << l
        r_plus = relation(l, m, 1)
        r_minus = relation(l, m, -1)
        if len(r_plus) != n or len(r_minus) != n:
            size_ok = False
        mapped = {((n - s) % n, w) for (s, w) in r_plus}
        if mapped != r_minus:
            ok = False
        if l <= 6:
            bad = {((n - 1) ^ s, w) for (s, w) in r_plus}
            if bad != r_minus:
                mutant_caught = True
    checker.check(f'm={m}: |R_l| = 2^l (graph of a function), '
                  f'l <= {lmax}', size_ok)
    checker.check(f'm={m}: (ii) R_l^(m,-1) = (neg_l tensor id) '
                  f'R_l^(m,+1) as exact set equality, l <= {lmax}', ok)
    checker.check(f'm={m}: carry-less negation mutant breaks the '
                  f'relation involution', mutant_caught)


def check_fusion(checker, m, lmax):
    """(iii) live two-sided instance + synthetic converse failure."""
    ok = True
    for l in range(1, lmax + 1):
        n = 1 << l
        sig_plus = [state(s, l, m, 1) for s in range(n)]
        sig_minus = [state(s, l, m, -1) for s in range(n)]
        psi = {(sig_plus[s], sig_minus[(n - s) % n]) for s in range(n)}
        conv = {(y, x) for (x, y) in psi}
        if not (right_unique(psi) and right_unique(conv)):
            ok = False
        elif len(set(sig_plus)) != len(set(sig_minus)):
            ok = False  # principle's conclusion must follow
    checker.check(f'm={m}: (iii) Psi_l and converse right-unique at '
                  f'full precision, l <= {lmax}, counts coincide', ok)


def check_fusion_converse_fails(checker):
    """Counts equal, Psi not right-unique: converse is NOT a theorem."""
    # 4 classes 0..3, involution neg = identity; left states a,a,b,b;
    # right states c,d,c,d: counts are 2 = 2, Psi = all four pairs.
    sig = {0: 'a', 1: 'a', 2: 'b', 3: 'b'}
    sig2 = {0: 'c', 1: 'd', 2: 'c', 3: 'd'}
    psi = {(sig[s], sig2[s]) for s in range(4)}
    counts_equal = len(set(sig.values())) == len(set(sig2.values()))
    checker.check('synthetic witness: equal counts with Psi NOT '
                  'right-unique (converse of (iii) fails)',
                  counts_equal and not right_unique(psi))


def main():
    arguments = evidence_parser('Verify L491: negation conjugation, '
                                'prefix-relation involution, 2-state '
                                'transducer, fusion principle.'
                                ).parse_args()
    checker = Checker()
    quick = arguments.quick
    lrel = 8 if quick else 14
    lfus = 8 if quick else 12
    check_transducer(checker, lrel)
    check_fusion_converse_fails(checker)
    for m in MS:
        check_conjugation(checker, m)
        check_well_definedness(checker, m)
        check_relation_involution(checker, m, lrel)
        check_fusion(checker, m, lfus)
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
