#!/usr/bin/env python3
"""Reviewer leg 3 (fresh context): survivor counts N_m(k) from the raw
survival definition (no driving word, no excess, no M matrices) and
the (iii)/(iv) inequalities checked exactly.

Route: c[i][a] = number of length-i words with a ones surviving through
level i; c[i][a] = c[i-1][a] + c[i-1][a-1] if m^a > 2^i (exact big
ints) else 0.  N_m(i) = sum_a c[i][a].  Anchored to brute force at
k <= 16.

Checks:
  1. N3(1..14) equals the evidence's hard-coded prefix (independently).
  2. N_m nondecreasing to K.
  3. exact floors for k = 1..K: N3(k) 10^(k-512) >= 19^(k-512)
     (k >= 512) and N3(k) 19^(512-k) >= 10^(512-k) (k < 512); same
     for m = 5 with 99/50, 256.  Also the sharper B^floor((k-1)/L).
  4. chaining N_m(j+L) >= B N_m(j) for j = 1..K-L, and the transfer
     identity N_m(j+L) = sum_e colsum_e(w_j) g_j(e) at a few j, with
     g_j(e) = c[j][nu(j)+e] and colsum_e by the dominance DP.
  5. uniform (iii) at small L: for L = 1..24, N_m(k) >= B(m,L)^floor((k-1)/L)
     for all k <= 400, B(m,L) by visiting-index blocks + dominance DP.
  6. the k < L direction: (B^(1/L))^(k-L) < (19/10)^(k-L) there, i.e.
     the proof's 'convert' step is reversed for k < L (documented gap),
     while the target holds because N >= 1.
"""

import itertools
import sys

from indep_blocks import word
from indep_colsums import blocks_by_visit, colsum_dominance


def counts_raw(m, K):
    """N_m(1..K) and the survivor tables c[i] = {a: count}."""
    tables = [None]
    c = {0: 1}
    N = []
    for i in range(1, K + 1):
        t = 1 << i
        nc = {}
        for a, cnt in c.items():
            for da in (0, 1):
                a2 = a + da
                if m ** a2 > t:
                    nc[a2] = nc.get(a2, 0) + cnt
        c = nc
        tables.append(dict(c))
        N.append(sum(c.values()))
    return N, tables


def brute(m, K):
    out = []
    for k in range(1, K + 1):
        n = 0
        for v in itertools.product((0, 1), repeat=k):
            a = 0
            ok = True
            for i in range(k):
                a += v[i]
                if not (m ** a > (1 << (i + 1))):
                    ok = False
                    break
            n += ok
        out.append(n)
    return out


def nu(m, j):
    a, p = 0, 1
    t = 1 << j
    while p <= t:
        p *= m
        a += 1
    return a


def main():
    ok = True

    def chk(name, cond):
        nonlocal ok
        ok &= bool(cond)
        print('  [%s] %s' % ('ok' if cond else 'FAIL', name))

    K = 720
    prefix = (1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734)
    for m, L, (num, den) in [(3, 512, (19, 10)), (5, 256, (99, 50))]:
        print('counts m=%d' % m)
        N, tables = counts_raw(m, K)
        chk('raw-definition counts == brute force k <= 16',
            N[:16] == brute(m, 16))
        if m == 3:
            chk('N3(1..14) == evidence hard-coded prefix', tuple(N[:14]) == prefix)
        chk('N_m nondecreasing to %d' % K,
            all(N[i] <= N[i + 1] for i in range(K - 1)))
        chk('N_m(1) == 1', N[0] == 1)
        # exact floors
        floor_ok = True
        for k in range(1, K + 1):
            Nk = N[k - 1]
            if k >= L:
                floor_ok &= Nk * den ** (k - L) >= num ** (k - L)
            else:
                floor_ok &= Nk * num ** (L - k) >= den ** (L - k)
        chk('N_m(k) >= (%d/%d)^(k-%d) exactly for k = 1..%d' % (num, den, L, K),
            floor_ok)
        bl = blocks_by_visit(m, L, 6000)
        sums = [colsum_dominance(w, 0) for w in bl]
        B = min(sums)
        chk('N_m(k) >= B^floor((k-1)/L) for k = 1..%d' % K,
            all(N[k - 1] >= B ** ((k - 1) // L) for k in range(1, K + 1)))
        # chaining for every j
        chk('N_m(j+L) >= B N_m(j) for j = 1..%d' % (K - L),
            all(N[j + L - 1] >= B * N[j - 1] for j in range(1, K - L + 1)))
        # window-specific: N_m(j+L) >= colsum_0(w_j) N_m(j), and the
        # transfer identity, for j = 1..min(60, K-L)
        s = word(m, K + 1)
        tid = True
        tight = True
        for j in range(1, min(60, K - L) + 1):
            w = tuple(s[j:j + L])
            gj = tables[j]
            nj = nu(m, j)
            assert min(gj) == nj, (j, min(gj), nj)   # lowest a is nu(j)
            emax = max(gj) - nj
            tot = 0
            for e in range(emax + 1):
                ge = gj.get(nj + e, 0)
                if ge:
                    tot += colsum_dominance(w, e) * ge
            tid &= tot == N[j + L - 1]
            tight &= N[j + L - 1] >= colsum_dominance(w, 0) * N[j - 1]
        chk('transfer identity N(j+L) == sum_e colsum_e(w_j) g_j(e), j <= 60', tid)
        chk('N(j+L) >= colsum_0(w_j) N(j), j <= 60', tight)
        # the k < L direction of the display conversion
        k = L - 1
        # (B^(1/L))^(k-L) = B^(-1/L)  vs (num/den)^(-1) = den/num:
        # B^(1/L) > num/den  <=>  B^(-1/L) < den/num, i.e. the displayed
        # 'convert' inequality is reversed for k < L.
        chk('k = L-1: (B^(1/L))^(k-L) < (%d/%d)^(k-L) (conversion reversed; '
            'target still holds since N >= 1)' % (num, den),
            (B * den ** L > num ** L) and N[k - 1] >= 1)

    # uniform (iii) at small L
    print('uniform (iii) at small L')
    for m in (3, 5):
        N, _ = counts_raw(m, 400)
        allL = True
        for L in range(1, 25):
            bl = blocks_by_visit(m, L, 5000)
            B = min(colsum_dominance(w, 0) for w in bl)
            allL &= all(N[k - 1] >= B ** ((k - 1) // L) for k in range(1, 401))
        chk('m=%d: N_m(k) >= B(m,L)^floor((k-1)/L) for L = 1..24, k <= 400' % m,
            allL)
    print('ALL OK' if ok else 'SOME FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
