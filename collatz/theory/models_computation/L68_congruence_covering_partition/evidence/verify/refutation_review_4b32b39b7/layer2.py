#!/usr/bin/env python3
"""Reviewer leg 2: layer 2 of L68 by direct orbit arithmetic.

For every level j and every residue c in [0, 2^j): simulate T^j(c)
directly (exact Python ints), read a_j and T^j(c), and set
rho_j = 2^j T^j(c) - m^{a_j} c, d = 2^j - m^{a_j}.  No recurrence for
rho is used, so the proof's rho recurrence and the evidence's affine
bookkeeping are both tested against the definition.

(A) b = +1: rho_j >= 0 for all classes; per FIRST-DIP class at its
    first-dip level, lo(c) = max(0, ceil((floor(rho/d) + 1 - c)/2^j));
    max lo, attainers, and whether attainers == {T^j fixed points}.
    Ray semantics spot check: member c + t 2^j dips at level j iff
    t >= lo(c), for t = 0..3 (direct orbit).
(B) (3,-1): piece entries (d < 0, rho < 0, U = ceil(rho/d) - 1 >= 1)
    per (level, class) for j <= 12; first witness; alternative counts
    (distinct classes ignoring refinements of an already-counted class;
    pieces whose class is alive vs already-dipped).
"""
import sys


def orbit(c, j, m, b):
    n = c
    a = 0
    parities = []
    for _ in range(j):
        if n & 1:
            a += 1
            n = (m * n + b) >> 1
            parities.append(1)
        else:
            n >>= 1
            parities.append(0)
    return n, a, parities


def first_dip_level(c, k, m, b):
    n = c
    a = 0
    for j in range(1, k + 1):
        if n & 1:
            a += 1
            n = (m * n + b) >> 1
        else:
            n >>= 1
        if (1 << j) > m ** a:
            return j
    return 0


def ceil_div(p, q):
    return -((-p) // q)


def sweep_plus(m, b, K):
    max_lo = -1
    attainers = []
    fixed_points = []
    rho_neg = 0
    total = 0
    ray_bad = 0
    for j in range(1, K + 1):
        two_j = 1 << j
        for c in range(two_j):
            if first_dip_level(c, j, m, b) != j:
                continue
            total += 1
            v, a, _ = orbit(c, j, m, b)
            ma = m ** a
            rho = two_j * v - ma * c
            d = two_j - ma
            assert d > 0
            if rho < 0:
                rho_neg += 1
            nthr = rho // d + 1
            lo = max(0, ceil_div(nthr - c, two_j))
            if lo > max_lo:
                max_lo = lo
                attainers = [(j, c)]
            elif lo == max_lo:
                attainers.append((j, c))
            if v == c:
                fixed_points.append((j, c))
            # ray semantics: members c + t 2^j, t = 0..3
            for t in range(4):
                n = c + t * two_j
                vn, _, _ = orbit(n, j, m, b)
                if (vn < n) != (t >= lo):
                    ray_bad += 1
    return max_lo, attainers, fixed_points, rho_neg, total, ray_bad


def all_class_rho(m, b, K):
    """rho_j sign over ALL classes, every level j <= K (b = +1 claim)."""
    neg = 0
    for j in range(1, K + 1):
        two_j = 1 << j
        for c in range(two_j):
            v, a, _ = orbit(c, j, m, b)
            if two_j * v - (m ** a) * c < 0:
                neg += 1
    return neg


def pieces_minus(m, b, K):
    entries = []
    for j in range(1, K + 1):
        two_j = 1 << j
        for c in range(two_j):
            v, a, _ = orbit(c, j, m, b)
            ma = m ** a
            rho = two_j * v - ma * c
            d = two_j - ma
            if d < 0 and rho < 0:
                U = ceil_div(rho, d) - 1
                if U >= 1:
                    entries.append((j, c, U, first_dip_level(c, j, m, b)))
    return entries


def main():
    for (m, b, K) in ((3, 1, 18), (5, 1, 12)):
        max_lo, att, fp, rho_neg, total, ray_bad = sweep_plus(m, b, K)
        print(f'=== ({m},{b:+d}) first-dip lo sweep, k <= {K} ===')
        print('first-dip classes swept:', total)
        print('rho_j < 0 among first-dip classes:', rho_neg)
        print('max lo:', max_lo)
        print('attainers (level, class):', att)
        print('T^j fixed-point reps among first-dip classes:', fp)
        print('attainers == fixed points:', sorted(att) == sorted(fp))
        print('ray semantics mismatches (t=0..3):', ray_bad)
        Kall = min(K, 14)
        print(f'rho_j < 0 over ALL classes, j <= {Kall}:',
              all_class_rho(m, b, Kall))
    # the proof's non-first-dip example: m = 5, class 80 mod 128 at level 7
    v, a, par = orbit(80, 7, 5, 1)
    rho = 128 * v - 5 ** a * 80
    d = 128 - 5 ** a
    nthr = rho // d + 1
    print('m=5 class 80 mod 128 at level 7: a=%d T^7(80)=%d rho=%d d=%d '
          'nthr=%d lo=%d; T^7(208)=%d' % (a, v, rho, d, nthr,
          max(0, ceil_div(nthr - 80, 128)), orbit(208, 7, 5, 1)[0]))
    # (3,-1) pieces
    ent = pieces_minus(3, -1, 12)
    print('=== (3,-1) pieces j <= 12 ===')
    print('piece entries (level, class) count:', len(ent))
    print('entries at j <= 10:', sum(1 for e in ent if e[0] <= 10))
    print('first entry (level, class, U, firstdip):', ent[0])
    print('entries whose class already first-dipped at an earlier level:',
          sum(1 for e in ent if e[3] != 0))
    # refinement-free count: entries whose parent class (c mod 2^(j-1))
    # is not itself an entry
    S = {(j, c) for (j, c, U, f) in ent}
    fresh = [e for e in ent if (e[0] - 1, e[1] % (1 << (e[0] - 1))) not in S]
    print('entries whose level-(j-1) parent is not an entry:', len(fresh))
    per_level = {}
    for e in ent:
        per_level[e[0]] = per_level.get(e[0], 0) + 1
    print('entries per level:', per_level)
    # direct semantic check of the first witness and a sample
    bad = 0
    checked = 0
    for (j, c, U, f) in ent[:400]:
        two_j = 1 << j
        # positive members n = c + t 2^j up to a few periods past U
        n = c if c >= 1 else two_j
        while n <= U + 3 * two_j:
            vn, _, _ = orbit(n, j, 3, -1)
            if (vn < n) != (n <= U):
                bad += 1
            n += two_j
            checked += 1
    print('piece semantics (positive members dip iff n <= U), first 400 '
          'entries: members checked', checked, 'mismatches', bad)
    v, a, par = orbit(2, 3, 3, -1)
    print('witness class 2 mod 8: parities', par, 'a_3 =', a,
          'T^3(2) =', v, 'rho_3 =', 8 * v - 9 * 2, 'd =', 8 - 9,
          'U =', ceil_div(8 * v - 18, -1) - 1,
          '| T^3(10) =', orbit(10, 3, 3, -1)[0])
    # negative members under (3,-1) pieces: do they dip?  (domain probe)
    negs = 0
    for (j, c, U, f) in ent[:50]:
        n = c - (1 << j)
        vn, _, _ = orbit(n, j, 3, -1)
        if vn < n:
            negs += 1
    print('negative member c - 2^j dips (T^j(n) < n) in first 50 entries:',
          negs, 'of 50')


if __name__ == '__main__':
    main()
