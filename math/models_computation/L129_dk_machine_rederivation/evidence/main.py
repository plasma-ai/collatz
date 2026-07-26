#!/usr/bin/env python3
"""Evidence for L129 (D_k machine re-derivation, general (m, b)).

What this checks
----------------
1. Prefix algebra, three rigs (3,+1)/(3,-1)/(5,+1): the affine identity
   T^j(n) = (m^a n + rho)/2^j exhaustively (n <= 2^8 quick / 2^10 full,
   j = 8/10) plus deterministic large-n probes; the recurrence-vs-
   symbolic-orbit agreement is asserted inside every level_data call.
2. Statement (iii) trichotomy vs direct orbit: per class, descent by
   level k is exactly {n >= L(c)} union {n <= U(c)} (ray fold / piece
   fold), exhaustive n <= 2^10 quick / 2^12 full at k = 8/12, all
   three rigs; b > 0 forces rho >= 0 (no pieces), b = -1 forces
   rho <= 0 and every ray effective from n = 1.
3. Dual construction (the target equivalence): the threshold-fold DFA
   B_k and the event-union DFA B'_k (built per level, no folds) are
   language-equivalent at every k <= 8 quick / 14 full for (3,+1) and
   k <= 8/12 for the cousins; event minimal sizes match the recorded
   table for (3,+1). (The k = 15..18 equivalence for (3,+1) is
   carried by the fold-side legs here; the naive event tries past
   depth 14 cost tens of minutes to minimize.)
4. Minimal sizes: fold-DFA minimal state counts equal the recorded
   tables at every k (all three rigs), and the nine even-k values for
   (3,+1) equal the corpus-internal DP-table values 5, 7, 10, 25, 38,
   75, 118, 352, 645 (full; prefixes in quick).
5. Oracle: B_k agrees with direct orbit simulation exhaustively
   (n <= 2^12 quick / 2^14 full, every k) and, at k in {17, 18} (full),
   on a deterministic adversarial class sample at threshold-straddling
   members and 63-bit lifts beyond every exhaustive band.
6. Coefficient blindness: per-level counts of ray-bearing classes and
   of never-dipped survivors are identical for (3,+1) and (3,-1) at
   every level (k <= 8 quick / 12 full).
7. Survivor counts equal the corpus-internal DP tables N3 (k <= 18)
   and N5 (k <= 12) (prefixes in quick).
8. Stability: the levels k with D_k = D_{k-1} (machine language
   equivalence, not size equality) are exactly {3,6,9,11,14,17} for
   (3,+1), {3,6,9,11} for (3,-1), {2,4,6,8,9,11} for (5,+1) in range.
9. Finite descent pieces (b = -1): the k <= 12 inventory has exactly
   1,755 class-level pieces (97 at k <= 8), first witness class
   2 mod 8 at level 3 with piece {2}, verified semantically
   (T^3(2) = 1 < 2, and no other member of the class in [1, 9]).
10. Every effective high-part ray bound is <= 1 (max exactly 1), all
    rigs, every k in range.
11. Mutation falsifiability: a bumped ray threshold, a flipped accept
    bit, and a widened witness piece bound must each be caught.

Exact integer arithmetic only. Deterministic (no sampling). Built on
the shared ``tools`` harness; constructions live in util/descent.py.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~15 s (full), measured niced under
concurrent load.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, class_word, evidence_parser, parity_word, \
    word_affine
from util.descent import (bits, build_dfa, class_fold, dips_at, dips_by,
                          equivalent, finite_pieces, level_data,
                          moore_quotient, piece_bound, run_dfa, t_step,
                          union)

RIGS = ((3, 1), (3, -1), (5, 1))

MIN_SIZES = {
    (3, 1): [4, 5, 5, 7, 10, 10, 15, 25, 25, 38, 38, 75, 118, 118,
             237, 352, 352, 645],
    (3, -1): [4, 5, 5, 7, 10, 10, 14, 24, 24, 40, 40, 77],
    (5, 1): [4, 4, 6, 6, 11, 11, 21, 21, 21, 51, 51, 109],
}
DP_TABLE_EVEN = {2: 5, 4: 7, 6: 10, 8: 25, 10: 38, 12: 75, 14: 118,
                 16: 352, 18: 645}
EVENT_SIZES_31 = [4, 6, 8, 11, 15, 26, 37, 50, 83, 112, 181, 254, 363,
                  564, 794, 1107, 1688, 2375]
STABLE = {(3, 1): {3, 6, 9, 11, 14, 17}, (3, -1): {3, 6, 9, 11},
          (5, 1): {2, 4, 6, 8, 9, 11}}
SURVIVORS = {
    3: [1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734, 1295,
        2114, 4228, 7495],
    5: [1, 2, 3, 6, 10, 20, 35, 70, 140, 266, 532, 1008],
}


def orbit_value(n, j, m, b):
    x = n
    for _ in range(j):
        x = t_step(x, m=m, b=b)
    return x


def check_algebra(checker, jmax):
    """Leg 1: affine identity, all rigs, exhaustive + large probes."""
    for m, b in RIGS:
        ok = True
        probes = list(range(1, (1 << jmax) + 1))
        probes += [2**60 + 1, 3**40 + 7, 5**30, 2**96 - 1]
        for n in probes:
            word = parity_word(n, jmax, m=m, b=b)
            a, rho = word_affine(word, m=m, b=b)
            if m**a * n + rho != orbit_value(n, jmax, m, b) << jmax:
                ok = False
            # level_data internally asserts the recurrence against an
            # independent symbolic-orbit derivation on affine forms
            if level_data(word, m, b)[-1][1] != rho:
                ok = False
        checker.check(f'({m},{b:+d}): affine identity T^j(n) = '
                      f'(m^a n + rho)/2^j, exhaustive n <= 2^{jmax} '
                      f'+ 4 large-n probes', ok)


def fold_member(n, fold_c):
    lo, up = fold_c
    return (lo is not None and n >= lo) or (up is not None and n <= up)


def check_trichotomy(checker, nmax, k):
    """Leg 2: fold membership == direct orbit; sign facts."""
    for m, b in RIGS:
        folds = class_fold(k, m, b)
        size = 1 << k
        ok = all(fold_member(n, folds[n % size]) == dips_by(n, k, m, b)
                 for n in range(1, nmax + 1))
        checker.check(f'({m},{b:+d}): fold membership == direct orbit, '
                      f'exhaustive n <= {nmax}, k = {k}', ok)
        rho_sign = True
        rays_from_1 = True
        for c in range(size):
            for d, rho in level_data(class_word(c, k, m=m, b=b), m, b):
                if b > 0 and rho < 0:
                    rho_sign = False
                if b < 0 and rho > 0:
                    rho_sign = False
                if b < 0 and d > 0 and rho // d + 1 > 1:
                    rays_from_1 = False
        if b > 0:
            no_pieces = all(u is None for _, u in folds)
            checker.check(f'({m},{b:+d}): rho >= 0 at every level '
                          f'(rays only, no finite pieces), k = {k}',
                          rho_sign and no_pieces)
        else:
            checker.check(f'({m},{b:+d}): rho <= 0 at every level and '
                          f'every ray effective from n = 1, k = {k}',
                          rho_sign and rays_from_1)


def adversarial_sample(k, m, b, stride):
    """Deterministic class sample at threshold-straddling members and
    a 63-bit lift (the regime beyond every exhaustive band)."""
    size = 1 << k
    folds = class_fold(k, m, b)
    for c in range(1, size, stride):
        lo, up = folds[c]
        highs = {1, 2, 2**63}
        if lo is not None:
            m_lo = max(0, -((c - lo) // size))
            highs |= {max(1, m_lo - 1), max(1, m_lo), m_lo + 1}
        if up is not None:
            m_up = (up - c) // size
            highs |= {max(1, m_up), max(1, m_up + 1)}
        for high in sorted(highs):
            yield c + size * high


def check_rig(checker, m, b, kmax, event_kmax, exhaustive_to, quick):
    """Legs 3-5, 7, 8, 10 for one rig, incrementally over k. The
    event-union side stops at event_kmax (the naive depth-j event
    tries grow too slowly to minimize past 14 in reasonable time);
    every fold-side leg runs to kmax."""
    sizes = []
    stable = set()
    bprime = None
    prev_min = None
    event_sizes = []
    max_lo = 0
    survivors = []
    equiv_all = True
    for k in range(1, kmax + 1):
        folds = class_fold(k, m, b)
        dfa = build_dfa(k, m, b, folds=folds)
        mind = moore_quotient(dfa)
        sizes.append(len(mind[2]))
        if k <= event_kmax:
            e_k = moore_quotient(build_dfa(k, m, b, event_level=k))
            event_sizes.append(len(e_k[2]))
            bprime = e_k if bprime is None else moore_quotient(
                union(bprime, e_k))
            equiv_all = equiv_all and equivalent(mind, bprime)
        if prev_min is not None and equivalent(mind, prev_min):
            stable.add(k)
        prev_min = mind
        size = 1 << k
        for c in range(size):
            lo, up = folds[c]
            if lo is not None:
                max_lo = max(max_lo, max(0, -((c - lo) // size)))
        # survivor = ray-less class (the coefficient-layer DP object;
        # b = -1 finite pieces do not retire a class from the table)
        survivors.append(sum(1 for lo, up in folds if lo is None))
        ok = all(run_dfa(dfa, bits(n)) == dips_by(n, k, m, b)
                 for n in range(1, exhaustive_to + 1))
        checker.check(f'({m},{b:+d}) k={k}: DFA == oracle, exhaustive '
                      f'n <= {exhaustive_to}', ok)
    checker.check(f'({m},{b:+d}): two constructions equivalent '
                  f'(B_k == B\'_k) at every k <= {event_kmax}',
                  equiv_all)
    checker.check(f'({m},{b:+d}): minimal sizes k = 1..{kmax} equal '
                  f'the recorded table',
                  sizes == MIN_SIZES[(m, b)][:kmax])
    if (m, b) == (3, 1):
        even_ok = all(sizes[k - 1] == DP_TABLE_EVEN[k]
                      for k in DP_TABLE_EVEN if k <= kmax)
        checker.check(f'(3,+1): even-k minimal sizes equal the '
                      f'corpus-internal DP-table values (k <= {kmax})',
                      even_ok)
        checker.check(f'(3,+1): event minimal sizes |E_k|min equal the '
                      f'recorded table (k <= {event_kmax})',
                      event_sizes == EVENT_SIZES_31[:event_kmax])
        if not quick:
            for k in (17, 18):
                dfa_k = build_dfa(k, m, b)
                ok = all(run_dfa(dfa_k, bits(n))
                         == dips_by(n, k, m, b)
                         for n in adversarial_sample(k, m, b, 511))
                checker.check(f'(3,+1) k={k}: adversarial class sample '
                              f'(straddles + 63-bit lifts)', ok)
    checker.check(f'({m},{b:+d}): stability levels (language equality '
                  f'D_k = D_(k-1)) exactly as recorded in range',
                  stable == {x for x in STABLE[(m, b)] if x <= kmax})
    checker.check(f'({m},{b:+d}): every effective high-part ray bound '
                  f'<= 1 (max exactly 1)', max_lo == 1)
    want = SURVIVORS[m][:kmax]
    checker.check(f'({m},{b:+d}): survivor counts equal the '
                  f'corpus-internal DP table (k <= {kmax})',
                  survivors == want)


def check_blindness(checker, kmax):
    """Leg 6: per-level ray/survivor class counts (3,+1) vs (3,-1)."""
    counts = {}
    for b in (1, -1):
        rays, surv = [], []
        for j in range(1, kmax + 1):
            r = 0
            s = 0
            for c in range(1 << j):
                data = level_data(class_word(c, j, m=3, b=b), 3, b)
                if data[-1][0] > 0:
                    r += 1
                if not any(d > 0 for d, _ in data):
                    s += 1
            rays.append(r)
            surv.append(s)
        counts[b] = (rays, surv)
    checker.check(f'coefficient blindness: per-level ray-class and '
                  f'survivor counts identical for (3,+1) and (3,-1), '
                  f'k <= {kmax}', counts[1] == counts[-1])


def check_pieces(checker, kmax, expect):
    """Leg 9: the b = -1 finite-piece inventory and its first witness."""
    pieces = finite_pieces(kmax, 3, -1)
    checker.check(f'(3,-1): exactly {expect} class-level finite pieces '
                  f'at levels k <= {kmax}', len(pieces) == expect)
    checker.check('(3,-1): first witness is class 2 mod 8 at level 3 '
                  'with bound U = 9', pieces[0] == (3, 2, 9))
    members = [n for n in range(1, 10) if n % 8 == 2]
    ok = (members == [2] and orbit_value(2, 3, 3, -1) == 1
          and dips_at(2, 3, 3, -1))
    checker.check('(3,-1): witness piece is {2} and T^3(2) = 1 < 2 by '
                  'direct orbit', ok)


def check_mutations(checker, k):
    """Leg 11: three deliberately false artifacts must be caught."""
    m, b = 3, 1
    folds = class_fold(k, m, b)
    size = 1 << k
    mutated = list(folds)
    for c in range(size - 1, 0, -1):
        lo, up = mutated[c]
        if lo is not None and lo <= c:
            mutated[c] = (c + size + 1, up)
            break
    bad = build_dfa(k, m, b, folds=mutated)
    caught = any(run_dfa(bad, bits(n)) != dips_by(n, k, m, b)
                 for n in range(1, (1 << (k + 2)) + 1))
    checker.check(f'k={k}: mutation (bumped ray threshold) is caught '
                  f'by the exhaustive sweep', caught)
    t0, t1, acc, start = moore_quotient(build_dfa(k, m, b))
    flipped = list(acc)
    flipped[start] = not flipped[start]
    checker.check(f'k={k}: mutation (flipped accept bit) breaks '
                  f'equivalence with a fresh build',
                  not equivalent((t0, t1, flipped, start),
                                 moore_quotient(build_dfa(k, m, b))))
    # widen the witness piece in the LEVEL-3 EVENT automaton (in the
    # cumulative fold the class is already ray-dipped at level 1)
    kw, cw = 3, 2
    foldsw = []
    for c in range(1 << kw):
        d, rho = level_data(class_word(c, kw, m=3, b=-1), 3, -1)[-1]
        if d > 0:
            foldsw.append((rho // d + 1, None))
        elif rho < 0:
            u = piece_bound(d, rho)
            foldsw.append((None, u if u >= 1 else None))
        else:
            foldsw.append((None, None))
    low, upw = foldsw[cw]
    foldsw[cw] = (low, (upw or 0) + (1 << kw))
    badw = build_dfa(kw, 3, -1, folds=foldsw, event_level=kw)
    caught = any(run_dfa(badw, bits(n)) != dips_at(n, kw, 3, -1)
                 for n in range(1, 65))
    checker.check('(3,-1) level 3: mutation (widened witness piece '
                  'bound in the event automaton) is caught by the '
                  'exhaustive sweep', caught)


def main():
    arguments = evidence_parser('Verify L129: independent re-derivation '
                                'of the D_k layer, general (m, b).'
                                ).parse_args()
    checker = Checker()
    quick = arguments.quick

    check_algebra(checker, 8 if quick else 10)
    check_trichotomy(checker, 1 << 10 if quick else 1 << 12,
                     8 if quick else 12)
    exhaustive_to = 1 << 12 if quick else 1 << 14
    check_rig(checker, 3, 1, 8 if quick else 18, 8 if quick else 14,
              exhaustive_to, quick)
    check_rig(checker, 3, -1, 8 if quick else 12, 8 if quick else 12,
              exhaustive_to, quick)
    check_rig(checker, 5, 1, 8 if quick else 12, 8 if quick else 12,
              exhaustive_to, quick)
    check_blindness(checker, 8 if quick else 12)
    check_pieces(checker, 8 if quick else 12, 97 if quick else 1755)
    check_mutations(checker, 6)

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
