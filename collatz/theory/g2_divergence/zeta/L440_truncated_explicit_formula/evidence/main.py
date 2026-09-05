#!/usr/bin/env python3
"""Evidence for L440 (truncated explicit formula).

What this checks
----------------
1. (a) per-y identity, exhaustively over V: for A <= 8, both signs,
   a y-panel including every realized twin-cycle element: the
   multiset { min(ell(W(y), V^inf), cap) : V } equals
   { m with multiplicity 2^{A-1-m} : m < A } + { min(ell*, cap) },
   at cap = A and cap = j*(A, A) (two caps exercise the min).
2. (b) window counts: over the full window [1, 2^L]
   (quick L = 12, full L = 16), both signs, A <= 6 (quick) / 8
   (full), every j in [A, L]: #{y : ell*_A(y) >= j} == 2^{A+L-j}.
3. (c) deep range: same windows, j = j*(A, L): the survivor SET
   equals the realized cycle elements of period dividing A inside
   the window (cycle lists verified closed under T_d), and the
   counts match N_{-1}(A) = 1[1|A] + 3[3|A] + 11[11|A],
   N_{+1}(A) = 2[2|A] whenever 2^L >= 136; A up to 12 (quick and
   full -- the sweep is shared with 2).
4. F-1 boundary witness: at (A, L) = (11, 7) the set equality holds
   but the count is 11 != 12 = N_{-1}(11) -- the hypothesis
   2^L >= 136 (not 91) and A <= L are both real.
5. +1 mirror at every tested A: deep-range survivors == {1, 2} for
   2|A, empty otherwise (a depth-certified reformulation check,
   never evidence toward the infinite statement).
6. Middle range (full mode only, MEASURED DATA, no claim): at
   L = 16 re-measure the quoted transient points, e.g. d = -1,
   A = 11: count 1022 at j = 17 and 12 at j = 28; d = +1, A = 12:
   2034 at j = 17 and 2 at j = 28.
7. Falsifiability: corrupting one C(V) by +1 must break the per-y
   identity multiset -- the harness has teeth.

ell*_A(y) is computed 2-adically as v2(Delta(V) y - d C(V)) with
V = the A-prefix of W(y) (the halo law is L438's proved engine; its
letter-level bridge is machine-checked on L438's own evidence page,
not re-checked here).

Exact integer arithmetic only; deterministic. Exit 0 iff all pass.
Runtime: ~0.5 s (--quick, window 2^12), ~12 s (full; dominated by
the window-2^16 sweep at A <= 12, both signs).
"""

import sys

from tools import Checker, evidence_parser, v2

CYCLES = {+1: ({1, 2},), -1: ({1}, {5, 7, 10},
                              {17, 25, 37, 55, 82, 41, 61, 91,
                               136, 68, 34})}
Y_PANEL = (1, 2, 5, 7, 10, 17, 25, 37, 55, 82, 41, 61, 91, 136, 68,
           34, 0, 3, 27, 100, 12345, -1, -17, 65536)


def t_step(y, d):
    return (3 * y + d) // 2 if y & 1 else y // 2


def prefix_data(y, d, A):
    """(mask, C, k) of the A-prefix of W(y)."""
    mask, C, k, img = 0, 0, 0, y
    letters = []
    for _ in range(A):
        letters.append(img & 1)
        img = t_step(img, d)
    for i in range(A - 1, -1, -1):
        if letters[i]:
            mask |= 1 << i
            C += 3 ** k << i
            k += 1
    return mask, C, k


def ell_star(y, d, A, cap):
    """min(ell*_A(y), cap) via the halo law at the A-prefix."""
    _, C, k = prefix_data(y, d, A)
    t = ((1 << A) - 3 ** k) * y - d * C
    return cap if t == 0 else min(v2(t), cap)


def branch_data(A):
    out = []
    for mask in range(1 << A):
        C, k = 0, 0
        for i in range(A - 1, -1, -1):
            if (mask >> i) & 1:
                C += 3 ** k << i
                k += 1
        out.append((C, k))
    return out


def j_star(A, L):
    j = 0
    while (1 << j) <= 3 ** A << (L + 1):
        j += 1
    return j


def n_atoms(d, A):
    if d == -1:
        return (1 if A % 1 == 0 else 0) + (3 if A % 3 == 0 else 0) \
            + (11 if A % 11 == 0 else 0)
    return 2 if A % 2 == 0 else 0


def profile(y, d, A, data, cap):
    """multiset (as sorted list) of min(ell(W(y), V^inf), cap)."""
    pow2A = 1 << A
    out = []
    for C, k in data:
        t = (pow2A - 3 ** k) * y - d * C
        out.append(cap if t == 0 else min(v2(t), cap))
    return sorted(out)


def expected_profile(y, d, A, cap):
    out = []
    for m in range(A):
        out.extend([m] * (1 << (A - 1 - m)))
    out.append(ell_star(y, d, A, cap))
    return sorted(out)


def survivors(d, A, L, j):
    return {y for y in range(1, (1 << L) + 1)
            if ell_star(y, d, A, j) >= j}


def cycle_atoms(d, A, L):
    out = set()
    for cyc in CYCLES[d]:
        if A % len(cyc) == 0:
            out |= {y for y in cyc if y <= (1 << L)}
    return out


def main():
    args = evidence_parser('Verify L440: the per-y identity, blind '
                           'window counts, deep-range atom collapse, '
                           'the F-1 boundary, the +1 mirror, and the '
                           'measured middle range.').parse_args()
    ck = Checker()
    L = 12 if args.quick else 16
    A_win = 6 if args.quick else 8
    A_deep = 12

    # 0. cycle lists verified closed under T_d
    ok = all({t_step(y, d) for y in cyc} == cyc
             for d, cycles in CYCLES.items() for cyc in cycles)
    ck.check('atom lists are closed T_d-cycles', ok)

    # 1. per-y identity, exhaustive V, two caps
    ok = True
    for A in range(1, 9):
        data = branch_data(A)
        for d in (+1, -1):
            for y in Y_PANEL:
                for cap in (A, j_star(A, A)):
                    ok &= (profile(y, d, A, data, cap)
                           == expected_profile(y, d, A, cap))
    ck.check('per-y identity: main term 2^{A-1-m} + one defect '
             f'monomial, A <= 8, both signs, {len(Y_PANEL)} '
             'y-values, two caps', ok)

    # 2 + 3. window counts (blind range) and deep-range survivors
    ok_blind, ok_deep, ok_mirror = True, True, True
    for d in (+1, -1):
        for A in range(1, A_deep + 1):
            js = j_star(A, L)
            if A <= A_win:
                for j in range(A, L + 1):
                    ok_blind &= (len(survivors(d, A, L, j))
                                 == 1 << (A + L - j))
            surv = survivors(d, A, L, js)
            ok_deep &= surv == cycle_atoms(d, A, L)
            if (1 << L) >= 136:
                ok_deep &= len(surv) == n_atoms(d, A)
            if d == +1:
                ok_mirror &= surv == ({1, 2} if A % 2 == 0 else set())
    ck.check(f'blind-range count == 2^(A+L-j), window 2^{L}, '
             f'A <= {A_win}, every j in [A, L], both signs', ok_blind)
    ck.check(f'deep range at j*(A, {L}): survivors == cycle atoms of '
             f'period | A, counts == N_d(A), A <= {A_deep}, both '
             'signs', ok_deep)
    ck.check(f'+1 mirror: deep survivors == {{1, 2}} iff 2|A else '
             f'empty, A <= {A_deep} (depth-certified reformulation '
             'check)', ok_mirror)

    # 4. F-1 boundary witness at (A, L) = (11, 7)
    surv = survivors(-1, 11, 7, j_star(11, 7))
    ck.check('F-1 witness (11, 7): set equality holds, count 11 != '
             '12 = N_{-1}(11) (136 exits the window)',
             surv == cycle_atoms(-1, 11, 7) and len(surv) == 11
             and n_atoms(-1, 11) == 12)

    # 5. middle range: measured data re-measured (full mode only)
    if not args.quick:
        ok = (len(survivors(-1, 11, 16, 17)) == 1022
              and len(survivors(-1, 11, 16, 28)) == 12
              and len(survivors(+1, 12, 16, 17)) == 2034
              and len(survivors(+1, 12, 16, 28)) == 2)
        ck.check('middle-range transient points re-measured (DATA, '
                 'not a claim): (-1, 11): 1022@17, 12@28; (+1, 12): '
                 '2034@17, 2@28', ok)

    # 6. falsifiability: corrupt one C by +1
    A, d, y = 8, -1, 27
    data = branch_data(A)
    corrupted = list(data)
    corrupted[5] = (data[5][0] + 1, data[5][1])
    ck.check('corrupted-C probe breaks the per-y identity',
             profile(y, d, A, corrupted, A)
             != expected_profile(y, d, A, A))

    return ck.finish()


if __name__ == '__main__':
    sys.exit(main())
