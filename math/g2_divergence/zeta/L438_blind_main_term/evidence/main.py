#!/usr/bin/env python3
"""Evidence for L438 (blind main term).

What this checks
----------------
1. The count itself, exhaustively: for both signs d = +1, -1, every
   depth A (quick A <= 10, full A <= 14), and a fixed y-panel that
   includes every realized shortcut twin-cycle element, evens
   included ({1, 2} at d = +1; {1}, {5, 7, 10}, and the 11-element
   orbit 17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34 at d = -1)
   plus 2-adically assorted values (0, negatives, powers of 2,
   large): #{V : v2(Delta(V) y - d C(V)) >= j} == 2^{A-j} for every
   0 <= j <= A. Discrepancies that vanish exactly (y a fixed point
   of its own branch word) count as >= A.
2. The halo-law bridge (Lemma P2'), letter by letter: for all V at
   A <= 8 (quick) / 10 (full), both signs, a y-subpanel:
   min(v2(Delta y - d C), CAP) == min(ell(W(y), V^inf), CAP) with
   CAP = A + 32, including the exact-vanishing cases.
3. The isometry bridge (Lemma I): v2(y - z) == ell(W(y), W(z))
   (capped) on all panel pairs, both signs.
4. The composite law (Lemma 0), exactly: with V = the A-prefix of
   W(y), 2^A T_d^A(y) == 3^k y + d C(V), all panel y, A <= 12.
5. Falsifiability: corrupting C(V) by +1 on one word with an odd
   discrepancy must break the j = 1 count -- the harness has teeth.

Exact integer arithmetic only; deterministic. Exit 0 iff all pass.
Runtime: ~0.1 s (--quick), ~0.4 s (full; dominated by the A = 14
exhaustive count over the y-panel, both signs).
"""

import sys

from tools import Checker, evidence_parser, v2

# realized shortcut-cycle elements (evens included), both twins, plus
# 2-adically assorted probes
Y_PANEL = (1, 2, 5, 7, 10, 17, 25, 37, 55, 82, 41, 61, 91, 136, 68,
           34, 0, 3, 26, 27, 100, 1024, 12345, -1, -5, -7, -17, 65536)
Y_SUBPANEL = (1, 2, 5, 17, 27, 0, -1, 12345)
CYCLES = {+1: ({1, 2},), -1: ({1}, {5, 7, 10},
                              {17, 25, 37, 55, 82, 41, 61, 91,
                               136, 68, 34})}


def branch_data(A):
    """[(C(V), k(V))] for all V in {0,1}^A (bit i of V = letter i)."""
    out = []
    for mask in range(1 << A):
        C, ones_above = 0, 0
        for i in range(A - 1, -1, -1):
            if (mask >> i) & 1:
                C += 3 ** ones_above << i
                ones_above += 1
        out.append((C, ones_above))
    return out


def t_step(y, d):
    """One shortcut step on an arbitrary integer (Z_2 embedded)."""
    return (3 * y + d) // 2 if y & 1 else y // 2


def ell_capped(y, seq, d, cap):
    """Agreement length of W(y) with the letter sequence seq
    (callable index -> letter), capped."""
    for t in range(cap):
        if (y & 1) != seq(t):
            return t
        y = t_step(y, d)
    return cap


def count_profile(y, d, data, A):
    """bins[s] = #V with min(v2(Delta y - d C), A) = s."""
    bins = [0] * (A + 1)
    pow2A = 1 << A
    for C, k in data:
        t = (pow2A - 3 ** k) * y - d * C
        bins[A if t == 0 else min(v2(t), A)] += 1
    return bins


def main():
    args = evidence_parser('Verify L438: the blind main term count '
                           '2^{A-j}, its halo-law engine, and the '
                           'composite law.').parse_args()
    ck = Checker()
    A_count = 10 if args.quick else 14
    A_bridge = 8 if args.quick else 10

    # 0. the panel's cycle claim is itself checked: each listed cycle
    # is closed under T_d and sits inside the panel
    ok = True
    for d, cycles in CYCLES.items():
        for cyc in cycles:
            ok &= {t_step(y, d) for y in cyc} == cyc
            ok &= cyc <= set(Y_PANEL)
    ck.check('panel contains the realized shortcut cycles, verified '
             'closed under T_d', ok)

    # 1. the count, exhaustively over V, panel y, both signs
    ok = True
    for A in range(1, A_count + 1):
        data = branch_data(A)
        for d in (+1, -1):
            for y in Y_PANEL:
                bins = count_profile(y, d, data, A)
                tail = 0
                for j in range(A, -1, -1):
                    tail += bins[j]
                    ok &= tail == 1 << (A - j)
    ck.check(f'blind count == 2^(A-j) for all A <= {A_count}, both '
             f'signs, {len(Y_PANEL)} y-values, every j', ok)

    # 2. halo-law bridge: v2(Delta y - d C) == ell(W(y), V^inf)
    ok = True
    for A in range(1, A_bridge + 1):
        data = branch_data(A)
        cap = A + 32
        for d in (+1, -1):
            for y in Y_SUBPANEL:
                for mask, (C, k) in enumerate(data):
                    t = ((1 << A) - 3 ** k) * y - d * C
                    lhs = cap if t == 0 else min(v2(t), cap)
                    rhs = ell_capped(
                        y, lambda i: (mask >> (i % A)) & 1, d, cap)
                    ok &= lhs == rhs
    ck.check(f'halo law v2 == ell on all V at A <= {A_bridge}, both '
             f'signs, {len(Y_SUBPANEL)} y-values', ok)

    # 3. isometry bridge on panel pairs
    ok = True
    cap = 40
    for d in (+1, -1):
        for y in Y_SUBPANEL:
            for z in Y_SUBPANEL:
                if y == z:
                    continue
                orbit_z = [z]
                for _ in range(cap):
                    orbit_z.append(t_step(orbit_z[-1], d))
                lhs = min(v2(y - z), cap)
                rhs = ell_capped(
                    y, lambda i: orbit_z[i] & 1, d, cap)
                ok &= lhs == rhs
    ck.check('isometry v2(y - z) == ell(W(y), W(z)) on all panel '
             'pairs, both signs', ok)

    # 4. composite law, exactly
    ok = True
    for d in (+1, -1):
        for y in Y_PANEL:
            image, mask, k = y, 0, 0
            for i in range(12):
                if image & 1:
                    mask |= 1 << i
                image = t_step(image, d)
                A = i + 1
                # C(V) for the prefix mask of length A
                C, ones_above = 0, 0
                for b in range(A - 1, -1, -1):
                    if (mask >> b) & 1:
                        C += 3 ** ones_above << b
                        ones_above += 1
                ok &= (1 << A) * image == 3 ** ones_above * y + d * C
    ck.check('composite law 2^A T_d^A(y) == 3^k y + d C(V), panel y, '
             'A <= 12, both signs', ok)

    # 5. falsifiability: corrupt one odd-discrepancy C by +1
    A, d, y = 8, +1, 27
    data = branch_data(A)
    victim = next(i for i, (C, k) in enumerate(data)
                  if (((1 << A) - 3 ** k) * y - d * C) % 2 == 1)
    corrupted = list(data)
    corrupted[victim] = (data[victim][0] + 1, data[victim][1])
    bins = count_profile(y, d, corrupted, A)
    ck.check('corrupted-C probe breaks the j = 1 count',
             sum(bins[1:]) != 1 << (A - 1))

    return ck.finish()


if __name__ == '__main__':
    sys.exit(main())
