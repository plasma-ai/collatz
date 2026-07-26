#!/usr/bin/env python3
"""Evidence for L270 (EF reduction and truncation error).

What this checks
----------------
1. (a) EF reduction by two genuinely independent routes, at every
   (d, A, j) with A <= A_max, j in [A, j*(A, L)], both signs: the
   y-side computes ell*_A(y) LETTER BY LETTER from the T_d orbit
   (no halo law anywhere on this route), the V-side counts the
   residue classes x_d(V) mod 2^j arithmetically (modular inverse
   of Delta(V), floor counts in the window); the two sums are
   asserted equal. The halo-law bridge itself is machine-checked on
   L438's evidence page, not re-checked here.
2. Partition teeth at one modest (d, A, j): the per-V landing SETS
   equal {survivors whose A-prefix is V} exactly.
3. Necessity of j >= A: at (A, L) = (11, 7) the V-side strictly
   over-counts for every j in {8, 9, 10} and equality resumes at
   j = 11 = A; plus _proof.md's hand witness (d = -1, A = 2,
   j = 1): y = 5 lands on both V = (1, 0) and V = (1, 1).
4. (b) T-EF: every V classified exactly (Fractions) as window atom
   / near / far; at every j in (L, j*]: S == N + G + F, each atom
   contributes exactly one landing, N equals the closure-verified
   cycle-element count (== the census formula since 2^L >= 136 and
   A <= L), every near landing satisfies the proved cutoff
   2^j <= 3 |Delta(V)| 2^L, far support is EMPTY at the swept
   (A, L) (the near-critical inequality has no solution k <= A),
   and hence F == 0.
5. Observed collapse (full mode, MEASURED DATA, no claim): the
   smallest j with S_d(j) == N is <= A + L on 23 of the 24 swept
   (d, A) pairs; the one straggler is (d, A) = (-1, 6), where the
   single near word V = (1,1,1,1,0,1) holds the survivor y = 46865
   to depth exactly 23 (Delta(V) y - d C(V) = -2^23 exactly), so
   collapse lands at j = 24 = A + L + 2. An earlier record of this
   sweep claimed <= A + L on all 24 pairs; the witness refutes
   that, and the pinned exception is re-verified here.
6. Falsifiability: corrupting one C(V) by +1 breaks the reduction
   equality -- the harness has teeth.

Exact integer arithmetic only; deterministic. Exit 0 iff all pass.
Runtime: ~0.2 s (--quick: A <= 8, window 2^12), ~0.8 s (full:
A <= 12, window 2^16; the letter-by-letter y-side sweep dominates).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2

CYCLES = {+1: ({1, 2},), -1: ({1}, {5, 7, 10},
                              {17, 25, 37, 55, 82, 41, 61, 91,
                               136, 68, 34})}


def t_step(y, d):
    return (3 * y + d) // 2 if y & 1 else y // 2


def letters_of(y, d, n):
    out = []
    for _ in range(n):
        out.append(y & 1)
        y = (3 * y + d) // 2 if y & 1 else y // 2
    return out


def ell_star_from(letters, A, cap):
    """min(ell*_A, cap) by direct letter comparison (no halo law)."""
    for i in range(A, cap):
        if letters[i] != letters[i - A]:
            return i
    return cap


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
        return 1 + (3 if A % 3 == 0 else 0) + (11 if A % 11 == 0 else 0)
    return 2 if A % 2 == 0 else 0


def cycle_atoms(d, A, L):
    out = set()
    for cyc in CYCLES[d]:
        if A % len(cyc) == 0:
            out |= {y for y in cyc if y <= (1 << L)}
    return out


def count_in_window(rep, j, L):
    """#{y in [1, 2^L] : y == rep (mod 2^j)}, 0 <= rep < 2^j."""
    if rep == 0:
        return (1 << L) >> j if j <= L else 0
    if rep > (1 << L):
        return 0
    return (((1 << L) - rep) >> j) + 1


def rep_of(d, C, delta, jmax):
    """x_d(V) mod 2^jmax."""
    return (d * C * pow(delta, -1, 1 << jmax)) % (1 << jmax)


def y_side(d, A_max, L, jmax_of):
    """S_d(j; A, L) for every A <= A_max, letter route only."""
    nlet = max(jmax_of[A] for A in range(1, A_max + 1))
    hists = {A: [0] * (jmax_of[A] + 1) for A in range(1, A_max + 1)}
    for y in range(1, (1 << L) + 1):
        arr = letters_of(y, d, nlet)
        for A in range(1, A_max + 1):
            hists[A][ell_star_from(arr, A, jmax_of[A])] += 1
    S = {}
    for A in range(1, A_max + 1):
        cum, out = 0, [0] * (jmax_of[A] + 1)
        for e in range(jmax_of[A], -1, -1):
            cum += hists[A][e]
            out[e] = cum
        S[A] = out  # S[A][j] = #{y : ell*_A(y) >= j}, j <= jmax
    return S


def v_side(d, A, L, jmax, data, j_lo=None):
    """sum over V of landing counts, per j in [j_lo, jmax]."""
    j_lo = A if j_lo is None else j_lo
    acc = [0] * (jmax + 1)
    for C, k in data:
        rep_full = rep_of(d, C, (1 << A) - 3 ** k, jmax)
        for j in range(j_lo, jmax + 1):
            acc[j] += count_in_window(rep_full & ((1 << j) - 1), j, L)
    return acc


def main():
    args = evidence_parser('Verify L270: the EF reduction by two '
                           'independent routes, both necessity '
                           'witnesses, the T-EF classification with '
                           'the near cutoff and empty far support, '
                           'the measured collapse, and a corruption '
                           'probe.').parse_args()
    ck = Checker()
    L = 12 if args.quick else 16
    A_max = 8 if args.quick else 12
    jmax_of = {A: j_star(A, L) for A in range(1, A_max + 1)}
    bdata = {A: branch_data(A) for A in range(1, A_max + 1)}

    # 0. cycle lists closed under T_d (they feed the N-term checks)
    ok = all({t_step(y, d) for y in cyc} == cyc
             for d, cycles in CYCLES.items() for cyc in cycles)
    ck.check('atom lists are closed T_d-cycles', ok)

    # 1 + 4 + 5. main sweep, both signs
    ok_red, ok_tef, ok_cut, ok_far, ok_n = True, True, True, True, True
    collapse_ok = True
    for d in (+1, -1):
        S = y_side(d, A_max, L, jmax_of)
        for A in range(1, A_max + 1):
            jmax = jmax_of[A]
            acc = v_side(d, A, L, jmax, bdata[A])
            for j in range(A, jmax + 1):
                ok_red &= acc[j] == S[A][j]
            # T-EF classification (exact rationals)
            atoms, near = [], []
            far_cells_ok, no_far = True, True
            for C, k in bdata[A]:
                delta = (1 << A) - 3 ** k
                x = Fraction(d * C, delta)
                entry = (delta, rep_of(d, C, delta, jmax))
                if x.denominator == 1 and 1 <= x <= (1 << L):
                    atoms.append((x, entry))
                elif abs(x) <= (1 << (L + 1)):
                    near.append(entry)
                else:
                    no_far = False
                    far_cells_ok &= (abs(delta) << (L + 1)) \
                        < 3 ** k << A
            # at the swept (A, L) the far support is in fact EMPTY
            ok_far &= far_cells_ok and no_far
            ok_far &= not any(abs((1 << A) - 3 ** k) << (L + 1)
                              < 3 ** k << A for k in range(A + 1))
            # N-term: atoms == cycle elements, count == census formula
            ok_n &= {x for x, _ in atoms} == set(cycle_atoms(d, A, L))
            ok_n &= len(atoms) == n_atoms(d, A)  # 2^L >= 136, A <= L
            # per-j: partition, one landing per atom, near cutoff
            for j in range(max(A, L + 1), jmax + 1):
                m = (1 << j) - 1
                n_j = g_j = 0
                for _, (delta, rep_full) in atoms:
                    c = count_in_window(rep_full & m, j, L)
                    ok_tef &= c == 1
                    n_j += c
                for delta, rep_full in near:
                    c = count_in_window(rep_full & m, j, L)
                    if c:
                        ok_cut &= (1 << j) <= 3 * abs(delta) << L
                    g_j += c
                # far is empty, so F_j = 0; partition against y-side
                ok_tef &= S[A][j] == n_j + g_j
            # measured collapse point (DATA, not a claim)
            if not args.quick:
                first = next((j for j in range(A, jmax + 1)
                              if S[A][j] == len(atoms)), None)
                if (d, A) == (-1, 6):
                    collapse_ok &= first == A + L + 2
                    collapse_ok &= -179 * 46865 + 227 == -(1 << 23)
                    collapse_ok &= S[A][23] == len(atoms) + 1
                else:
                    collapse_ok &= first is not None and first <= A + L
    ck.check(f'EF reduction: y-side (letters) == V-side (residue '
             f'classes) at every (d, A <= {A_max}, j in [A, j*]), '
             f'window 2^{L}, both signs', ok_red)
    ck.check('T-EF partition S == N + G + F with F == 0, and one '
             'landing per window atom, at every j in (L, j*]', ok_tef)
    ck.check('near cutoff 2^j <= 3|Delta(V)|2^L holds at every near '
             'landing', ok_cut)
    ck.check(f'far support empty at L = {L} for all A <= {A_max} '
             '(no k satisfies the near-critical inequality), and no '
             'V classifies far', ok_far)
    ck.check('N-term: window atoms == closure-verified cycle '
             'elements of period | A; counts match the census '
             f'formula (2^{L} >= 136, A <= L)', ok_n)
    if not args.quick:
        ck.check('measured collapse (DATA, not a claim): smallest j '
                 'with S_d(j) == N is <= A + L on 23 of 24 swept '
                 '(d, A) pairs; straggler (-1, 6) collapses at '
                 'A + L + 2 via y = 46865 (Delta y - d C = -2^23 '
                 'exactly)', collapse_ok)

    # 2. partition teeth: per-V landing sets == prefix-V survivors
    d, A, j, Lp = -1, 6, 14, 12
    win = range(1, (1 << Lp) + 1)
    pref, estar = {}, {}
    for y in win:
        arr = letters_of(y, d, j)
        pref[y] = sum(arr[i] << i for i in range(A))
        estar[y] = ell_star_from(arr, A, j)
    ok = True
    for mask, (C, k) in enumerate(branch_data(A)):
        delta = (1 << A) - 3 ** k
        landing = {y for y in win
                   if (delta * y - d * C) % (1 << j) == 0}
        prefv = {y for y in win if pref[y] == mask and estar[y] >= j}
        ok &= landing == prefv
    ck.check(f'partition teeth at (d, A, j, L) = ({d}, {A}, {j}, '
             f'{Lp}): every per-V landing set equals the prefix-V '
             'survivor set', ok)

    # 3a. necessity, machine witness at (A, L) = (11, 7)
    A, Lw = 11, 7
    S = y_side(-1, A, Lw, {a: 16 for a in range(1, A + 1)})
    acc = v_side(-1, A, Lw, 16, branch_data(A), j_lo=8)
    ok = all(acc[j] > S[A][j] for j in (8, 9, 10)) \
        and all(acc[j] == S[A][j] for j in range(11, 17))
    ck.check('necessity of j >= A at (11, 7): V-side strictly '
             'over-counts for j in {8, 9, 10}, equality resumes at '
             'j = 11 = A', ok)

    # 3b. necessity, hand witness (d, A, j) = (-1, 2, 1), y = 5
    ok = (v2(1 * 5 - (-1) * 1) == 1          # V = (1, 0): C 1, D 1
          and v2(-5 * 5 - (-1) * 5) == 2     # V = (1, 1): C 5, D -5
          and letters_of(5, -1, 3) == [1, 1, 0]
          and ell_star_from(letters_of(5, -1, 4), 2, 4) == 2)
    ck.check('hand witness: y = 5 lands on V = (1, 0) and V = (1, 1) '
             'at j = 1 < A = 2 while surviving once (ell*_2(5) = 2)',
             ok)

    # 6. falsifiability: corrupt one C by +1 (the A = 5 atom word)
    d, A, Lc = -1, 5, 12
    S = y_side(d, A, Lc, {a: j_star(a, Lc) for a in range(1, A + 1)})
    data = list(branch_data(A))
    data[31] = (data[31][0] + 1, data[31][1])
    acc = v_side(d, A, Lc, j_star(A, Lc), data)
    ck.check('corrupted-C probe breaks the reduction equality',
             any(acc[j] != S[A][j]
                 for j in range(A, j_star(A, Lc) + 1)))

    return ck.finish()


if __name__ == '__main__':
    sys.exit(main())
