"""Finite-size tests of the passage from equal bin sums to (8.3) in L13503, the
X = 2^48 control read with the proof's own p, and the outline remark on 5x + 1.

1. For X = 2^B, B = 30, 33, ..., 153, records are modelled by Sturmian advance
   schedules a_i = floor(u + (i+1) alpha) - floor(u + i alpha) for three phases
   u, with D = 2^(A_k - A_s + delta) for delta in {0, 3}, and Y in {X/2, the
   least integer >= X^0.95}. On each of the pieces I_1..I_4 of section 8 every
   string in {1, 2}^r is used (a superset of the allowed strings; Lemma 8.2 and
   Lemma 7.1 cover every string). For each case the program counts the
   quadruples with j1 + j2 = j3 + j4 (mod M) (bin energy), the quadruples with
   C1 + C2 = C3 + C4 (integer energy, which must equal 6^r by the 3-adic
   argument and the count 6), and the "bad" quadruples: equal bin sums with
   unequal integer sums. Pair statistics are computed with numpy on exact
   integers; bins are computed with Python integers.
2. X = 2^48, piece [8, 11), Y = X/2, the schedule of the evidence: the bin
   energy over all 8 strings (p = 0, the proof's own value, since a piece of
   3 positions contains no block of m >= 8 positions) and over the 6 strings
   allowed when the position 8 is paired (p = 1, the evidence's model).
3. The map 5x + 1 at short clocks: an exact coset family of clean paths of
   length 3, and exhaustive counts at X = 2^20 for clocks 1..10.
"""

import math
import sys
from fractions import Fraction as F

import numpy as np

ALPHA = F(
    '1.584962500721156181453738943947816508759814407692481060455752654541098227794358562522280474918'
)
failures = []


def check(name, ok, detail=''):
    print(('  [ok] ' if ok else '  [FAIL] ') + name + (f'   {detail}' if detail else ''), flush=True)
    if not ok:
        failures.append(name)


def clock(B):
    k = 0
    while 10 * k < 7 * B:
        k += 1
    return k


def piece_r(B, k):
    r = 0
    while 3 ** (20 * (r + 1)) * 2 ** (19 * B) <= 3 ** (19 * k):
        r += 1
    return r


def ceil_y0(B):
    X19 = 2 ** (19 * B)
    lo, hi = 1, 2**B
    while lo < hi:
        mid = (lo + hi) // 2
        if mid**20 >= X19:
            hi = mid
        else:
            lo = mid + 1
    return lo


def energies(Cs, js, M):
    """Return (bin energy, integer energy, bad quadruples)."""
    C = np.array(Cs, dtype=np.int64)
    J = np.array(js, dtype=np.int64)
    cp = (C[:, None] + C[None, :]).ravel()
    jp = ((J[:, None] + J[None, :]) % M).ravel()
    _, cb = np.unique(jp, return_counts=True)
    _, ci = np.unique(cp, return_counts=True)
    span = int(cp.max()) + 1
    if M * span < 2**62:
        key = jp * span + cp
        _, cboth = np.unique(key, return_counts=True)
    else:
        _, cboth = np.unique(np.stack([jp, cp], axis=1), axis=0, return_counts=True)
    eb = int((cb.astype(object) ** 2).sum())
    ei = int((ci.astype(object) ** 2).sum())
    eboth = int((cboth.astype(object) ** 2).sum())
    return eb, ei, eb - eboth


def schedule(k, u):
    f = [math.floor(u + i * ALPHA) for i in range(k + 1)]
    a = [f[i + 1] - f[i] for i in range(k)]
    A = [0]
    for x in a:
        A.append(A[-1] + x)
    return a, A


def piece_data(A, k, s, t, delta, M):
    P = 3**t
    D = 2 ** (A[k] - A[s] + delta)
    Dinv = pow(D, -1, P)
    r = t - s
    base = [3 ** (t - 1 - i) * 2 ** (A[i] - A[s]) for i in range(s, t)]
    Cs, js = [], []
    for mask in range(1 << r):
        lam = [1 + ((mask >> j) & 1) for j in range(r)]
        C = sum(b * l for b, l in zip(base, lam))
        Cs.append(C)
        js.append(Dinv * C % P * M // P)
    return Cs, js, lam


def part1(Bs):
    print('1. equal bin sums against equal numerators, Sturmian records, all strings')
    phases = [F(3, 100), F(41, 100), F(79, 100)]
    last_bad = None
    worst = (0, None)
    cases = bad_cases = 0
    ok_int = True
    for B in Bs:
        k = clock(B)
        q = 3**k
        r = piece_r(B, k)
        s1 = k // 4
        if r < 1 or s1 + 4 * r > k:
            continue
        nbad = 0
        for u in phases:
            a, A = schedule(k, u)
            for Y in (2 ** (B - 1), ceil_y0(B)):
                M = -(-q // Y)
                for delta in (0, 3):
                    for l in range(4):
                        s, t = s1 + l * r, s1 + (l + 1) * r
                        Cs, js, _ = piece_data(A, k, s, t, delta, M)
                        eb, ei, bad = energies(Cs, js, M)
                        cases += 1
                        ok_int &= ei == 6**r
                        if bad:
                            nbad += 1
                            bad_cases += 1
                            last_bad = (B, k, r, float(u), Y == 2 ** (B - 1), delta, l + 1, eb, 6**r, bad)
                        ratio = F(eb, 6**r)
                        if ratio > worst[0]:
                            worst = (ratio, (B, r, float(u), delta, l + 1, eb, 6**r))
        print(f'    B = {B:3d}: k = {k:3d}, r = {r:2d}, cases with bad quadruples: {nbad} of 48', flush=True)
    check('integer energy of every piece equals 6^r (all strings)', ok_int)
    print(f'    {cases} cases, {bad_cases} with bad quadruples; largest B with a bad case: {last_bad}')
    print(f'    largest bin energy / 6^r: {float(worst[0]):.4f} at (B, r, u, delta, piece, E_bin, 6^r) = {worst[1]}')
    return last_bad


def part2():
    print('2. the control at X = 2^48 read with the proof\'s p')
    B = 48
    k = clock(B)
    q = 3**k
    r = piece_r(B, k)
    s, t = k // 4, k // 4 + r
    Y = 2 ** (B - 1)
    M = -(-q // Y)
    # the evidence schedule f_i = floor(log2(3^(i+1)/2)) = floor((i+1) alpha) - 1
    f = [math.floor((i + 1) * ALPHA) - 1 for i in range(k + 1)]
    A = [x - f[0] for x in f]
    check('k = 34, r = 3, piece [8, 11), M = 119', (k, r, s, t, M) == (34, 3, 8, 11, 119), str((k, r, s, t, M)))
    Cs, js, _ = piece_data(A, k, s, t, 0, M)
    eb_all, ei_all, bad_all = energies(Cs, js, M)
    adv8 = A[9] - A[8]
    # allowed strings when position 8 is paired (a_8 = 1): tolls at (8, 9) not (2, 1)
    keep = [i for i in range(8) if not (adv8 == 1 and (1 + (i & 1), 1 + ((i >> 1) & 1)) == (2, 1))]
    eb_6, ei_6, bad_6 = energies([Cs[i] for i in keep], [js[i] for i in keep], M)
    print(f'    a_8 = {adv8}; all 8 strings: E_bin = {eb_all}, E_int = {ei_all}, bad = {bad_all}; '
          f'6 paired strings: E_bin = {eb_6}, E_int = {ei_6}, bad = {bad_6}')
    check('with p = 1 (evidence model) E_bin = 156 > 90 = 6 * 15', eb_6 == 156 and ei_6 == 90)
    check('with p = 0 (the proof: no block of m >= 8 positions in a piece of 3) E_bin = 420 > 6^3 = 216',
          eb_all == 420 and ei_all == 216, f'E_bin = {eb_all}')
    check('equal bin sums with unequal integer sums exist at X = 2^48 (the (8.3) step fails there)', bad_all > 0)
    # the three true paths named in section 12, followed with a halving loop
    Lb = 1 << 46
    D = 2 ** (A[k] - A[s])
    Dinv, P = pow(D, -1, 3**t), 3**t
    seen = []
    for z0 in (106591132944889, 107144640137721, 105186503309817):
        zs, es = [z0], []
        for _ in range(k):
            n, e = 3 * zs[-1] + 1, 0
            while n % 2 == 0:
                n, e = n // 2, e + 1
            zs.append(n)
            es.append(e)
        clean = all(Lb <= z < 4 * Lb for z in zs)
        b = [1 if z >= 2 * Lb else 0 for z in zs]
        adv = [es[i] - b[i] + b[i + 1] for i in range(k)]
        tol = [2 - x for x in b]
        C = sum(3 ** (t - 1 - i) * 2 ** (sum(adv[s:i])) * tol[i] for i in range(s, t))
        seen.append((clean, adv == [A[i + 1] - A[i] for i in range(k)], C, Dinv * C % P * M // P))
    print(f'    three named paths: (clean, schedule as modelled, C, bin) = {seen}')
    check('the three named paths are clean, follow the schedule, C = 46, 38, 37, bins 15, 12, 12',
          [x[:2] for x in seen] == [(True, True)] * 3 and [x[2:] for x in seen] == [(46, 15), (38, 12), (37, 12)])
    # the evidence's passing instance at X = 2^100, Y = X/4, same schedule: all strings against paired strings
    B = 100
    k = clock(B)
    q = 3**k
    r = piece_r(B, k)
    M = -(-q // 2 ** (B - 2))
    f = [math.floor((i + 1) * ALPHA) - 1 for i in range(k + 1)]
    A = [x - f[0] for x in f]
    rows = []
    for l in range(4):
        s, t = k // 4 + l * r, k // 4 + (l + 1) * r
        Cs, js, _ = piece_data(A, k, s, t, 0, M)
        pairs = [i - s for i in range(s, t - 1) if A[i + 1] - A[i] == 1]
        keep = [mk for mk in range(1 << r)
                if all((1 + ((mk >> j) & 1), 1 + ((mk >> (j + 1)) & 1)) != (2, 1) for j in pairs)]
        eb, ei, bad = energies(Cs, js, M)
        eb2, ei2, bad2 = energies([Cs[i] for i in keep], [js[i] for i in keep], M)
        rows.append((len(pairs), eb, ei, bad, eb2, ei2, bad2))
    print(f'    X = 2^100, Y = X/4, r = {r}: per piece (pairs, E_bin all, 6^r, bad all, E_bin paired, '
          f'6^(r-2p) 15^p, bad paired) = {rows}')


def odd5(z):
    n = 5 * z + 1
    return n // (n & -n)


def part3():
    print('3. the map 5x + 1 at short clocks (remark of section 12)')
    log5_2 = 0.43067655807339306
    # exact coset family: e = (2, 2, 2), z1 = (5 z0 + 1)/4, z2 = (25 z0 + 9)/16, z3 = (125 z0 + 61)/64
    for B in (24, 30):
        L = 1 << (B - 2)
        k = 3
        # odd z0 with v2(5 z0 + 1) = 2 three times: find the class mod 2^7 by search
        good = []
        for z in range(1, 1 << 7, 2):
            y, ok = z, True
            for _ in range(3):
                n = 5 * y + 1
                e = (n & -n).bit_length() - 1
                if e != 2:
                    ok = False
                    break
                y = n >> 2
            if ok:
                good.append(z)
        z0 = np.concatenate([np.arange(L + ((g - L) % 128), (19 * L) // 10 + 1, 128, dtype=np.int64) for g in good])
        z = z0.copy()
        inside = np.ones(z.size, dtype=bool)
        for _ in range(k):
            z = odd5(z)
            inside &= (z >= L) & (z < 4 * L)
        ends = np.unique(z[inside])
        bound = 2 ** (log5_2 * B)
        check(f'5x+1, B = {B}, k = 3: coset class {good} mod 128 in [L, 1.9L] gives {ends.size} distinct clean endpoints, '
              f'all {z0.size} starts clean; X^log5(2) = {bound:.0f}', bool(inside.all()) and ends.size > bound)
    B = 20
    L = 1 << (B - 2)
    z0 = np.arange(L + 1, 4 * L, 2, dtype=np.int64)
    counts = []
    for k in range(1, 11):
        z = z0.copy()
        inside = np.ones(z.size, dtype=bool)
        for _ in range(k):
            z = odd5(z)
            inside &= (z >= L) & (z < 4 * L)
        counts.append(int(np.unique(z[inside]).size))
    print(f'    5x+1 at X = 2^20, band [X/4, X), clean endpoints for k = 1..10: {counts}; '
          f'X^log5(2) = {2 ** (log5_2 * B):.0f}; ceil(log5(4X)) = {math.ceil(22 / math.log2(5))}')


def main():
    quick = '--quick' in sys.argv
    Bs = list(range(30, 91, 6)) if quick else list(range(30, 154, 3))
    part1(Bs)
    part2()
    part3()
    print('FAILURES:', failures if failures else 'none')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
