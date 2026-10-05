#!/usr/bin/env python3
"""Reviewer leg 1: per-residue brute force for L68 layer 1.

Route: for every residue c in [0, 2^K) simulate T_{m,b} directly on the
integer c for K steps (numpy int64 vectors, exact: values stay far below
2^63 at K <= 22), record a_j and the LEAST j with 2^j > m^{a_j} (the
first-dip level, 0 if none through K).  Nothing here uses the affine
identity, an alive trie, or hash-consing.  From that one array we read,
for every k <= K:
  N(k), g(j), the P2 identity, the staircase (P3),
  ND_k as a residue set, and its minimal complete-DFA size by counting
  distinct (depth, residual-suffix-set) pairs plus one dead sink.
Also the (3,+1) vs (3,-1) per-residue diff counts and the 1 mod 4 probe.
"""
import sys
import numpy as np


def first_dip_levels(m, b, K):
    """Array L[c] = least j <= K with 2^j > m^{a_j(c)}, or 0."""
    n = np.arange(1 << K, dtype=np.int64)
    a = np.zeros(1 << K, dtype=np.int64)
    L = np.zeros(1 << K, dtype=np.int64)
    for j in range(1, K + 1):
        odd = (n & 1) == 1
        a += odd
        n = np.where(odd, (m * n + b) >> 1, n >> 1)
        # exact: 3^22 ~ 3.1e10, 5^12 ~ 2.4e8 fit in int64
        dips = (1 << j) > (m ** a)
        newly = dips & (L == 0)
        L[newly] = j
    return L


def per_level_data(L, K):
    """N(k), g(j) for k, j = 1..K from the level-K array."""
    N = [0] * (K + 1)
    g = [0] * (K + 1)
    for k in range(1, K + 1):
        Lk = L[: 1 << k]          # residues mod 2^k, their own classes
        N[k] = int(np.count_nonzero((Lk == 0) | (Lk > k)))
    for j in range(1, K + 1):
        Lj = L[: 1 << j]
        g[j] = int(np.count_nonzero(Lj == j))
    return N, g


def staircase(m, K):
    return {j for j in range(1, K + 1)
            if any((1 << (j - 1)) <= m ** a < (1 << j) for a in range(0, 64))}


def min_dfa_size(nd, k):
    """Minimal complete DFA of the fixed-length language {word(c): c in nd}
    (LSB-first k letters), counted as distinct Nerode residuals + dead.
    A prefix of depth j is the residue c mod 2^j; its residual is the set
    of suffixes s with c + s 2^j in nd; residuals at different depths are
    distinct unless empty (words of different lengths)."""
    nd = np.asarray(sorted(nd), dtype=np.int64)
    if nd.size == 0:
        return 1  # only the dead sink (start is dead)
    total = 0
    for j in range(0, k + 1):
        pre = nd & ((1 << j) - 1)
        suf = nd >> j
        order = np.lexsort((suf, pre))
        pre, suf = pre[order], suf[order]
        # group boundaries by prefix
        cuts = np.flatnonzero(np.diff(pre)) + 1
        groups = np.split(suf, cuts)
        distinct = {tuple(gr.tolist()) for gr in groups}
        total += len(distinct)
    return total + 1  # dead sink (reachable: any word of length k+1)


def main():
    out = {}
    rigs = {(3, 1): 22, (3, -1): 12, (5, 1): 12}
    if '--minus22' in sys.argv:
        rigs[(3, -1)] = 22
    arrays = {}
    for (m, b), K in rigs.items():
        L = first_dip_levels(m, b, K)
        arrays[(m, b)] = L
        N, g = per_level_data(L, K)
        print(f'=== rig ({m},{b:+d}) K={K} ===')
        print('N(k), k=1..K:', N[1:])
        print('g(j), j=1..K:', g[1:])
        p2 = all(sum(g[j] << (k - j) for j in range(1, k + 1)) + N[k] == 1 << k
                 for k in range(1, K + 1))
        print('P2 identity all k:', p2)
        occupied = {j for j in range(1, K + 1) if g[j] > 0}
        print('P3 occupied levels:', sorted(occupied), 'staircase:',
              sorted(staircase(m, K)), 'equal:', occupied == staircase(m, K))
        sizes = []
        for k in range(1, K + 1):
            Lk = L[: 1 << k]
            nd = np.flatnonzero((Lk == 0) | (Lk > k))
            sizes.append(min_dfa_size(nd, k))
        print('|ND_k|min k=1..K:', sizes)
        nd2 = [int(c) for c in np.flatnonzero((L[:4] == 0) | (L[:4] > 2))]
        print('ND_2 residues:', nd2, 'words:',
              [format(c, '02b')[::-1] for c in nd2])
        out[(m, b)] = (N, g, sizes)
    # DC1 numerics
    Kc = min(rigs[(3, 1)], rigs[(3, -1)])
    Np, gp, sp = out[(3, 1)]
    Nm, gm, sm = out[(3, -1)]
    print('DC1 N equal k<=%d:' % Kc, Np[1:Kc + 1] == Nm[1:Kc + 1])
    print('DC1 g equal j<=%d:' % Kc, gp[1:Kc + 1] == gm[1:Kc + 1])
    print('DC1 sizes equal k<=%d:' % Kc, sp[:Kc] == sm[:Kc])
    if rigs[(3, -1)] > 12:
        print('(3,-1) sizes k=13..22:', sm[12:], ' (3,+1):', sp[12:])
    # DC2 per-residue diff counts
    Lp, Lm = arrays[(3, 1)], arrays[(3, -1)]
    diffs = {}
    for k in range(1, Kc + 1):
        cp = np.where(Lp[: 1 << k] > k, 0, Lp[: 1 << k]); cm = np.where(Lm[: 1 << k] > k, 0, Lm[: 1 << k])
        diffs[k] = int(np.count_nonzero(cp != cm))
    print('DC2 diff counts k=1..%d:' % Kc, diffs)
    # conjugacy check: class of c under (3,-1) == class of -c under (3,+1)
    k = Kc
    c = np.arange(1 << k, dtype=np.int64)
    neg = (-c) & ((1 << k) - 1)
    print('conjugacy L-(c) == L+(-c) at k=%d:' % k,
          bool(np.all(Lm[: 1 << k] == Lp[neg])))
    # 1 mod 4 probe under (3,-1) at k = 12
    k = 12
    cs = np.arange(1 << k)
    Lm12 = np.where(Lm[: 1 << k] > k, 0, Lm[: 1 << k])
    sel = (cs % 4 == 1) & (Lm12 != 0)
    print('(3,-1) k=12: residues == 1 mod 4 with a first dip <= 12:',
          int(np.count_nonzero(sel)), 'smallest:', cs[sel][:8].tolist(),
          'levels:', Lm12[sel][:8].tolist())
    print('(3,-1) k=12: residue 1 level:', int(Lm12[1]),
          '(3,+1) k=12: residue 1 level:', int(np.where(Lp[1] > k, 0, Lp[1])))
    print('(3,+1) k=12: residues == 1 mod 4 with level != 2:',
          int(np.count_nonzero((cs % 4 == 1) & (Lp[: 1 << k] != 2))))


if __name__ == '__main__':
    main()
