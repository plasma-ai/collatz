"""Attack A4: class-level semantics of the truncation from actual
T-orbits at horizons beyond the evidence's (k <= 14 / 12), in all four
rigs (m, b) in {3,5} x {+1,-1}.

Route: vectorized over ALL residues r in [0, 2^k) at once with numpy
int64 (values stay < 2^63 at these horizons: (m/2)^k 2^k bound checked
explicitly), walking the shortcut map T for k steps and tracking the
running ones-count a_j, the excess e_j = a_j - nu_m(j), and its running
min / max.  Then:
  (1) confined class counts for E on a ladder == reviewer's own DP
      S_E(k) (indep.trunc), for EVERY k' <= k (the k'-step prefix is a
      function of r mod 2^k', so the mod-2^k census gives each class
      mod 2^k' exactly 2^(k-k') times);
  (2) never-dipped class count == N_m(k) (reviewer's full cocycle);
  (3) local Terras bijection: the 2^k parity words are pairwise
      distinct (np.unique count) -- 'one residue class per word';
  (4) b = +1 and b = -1 censuses agree entrywise;
  (5) the balanced ray's word is realized by exactly one class, and
      that class's excess history is identically 0;
  (6) first-dip census at the top level: classes confined through k-1
      and dipping at k == Shed_E(k) (word reading) for E on the ladder,
      and its E-free version == g_(k-1)(0) at a jump level k.
Horizons: m = 3: k = 22; m = 5: k = 20.
"""

import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from indep import trunc, full_cocycle, nu, driving_fast

LADDER = (0, 1, 2, 3, 4, 5, 6, 7, 8, 12, 16)
ok_all = True

for m, K in ((3, 22), (5, 20)):
    # overflow guard: max value after k steps of odd branches
    assert (m ** K) * (2 ** K) // (2 ** K) < 2 ** 62 // 2 ** K * 2 ** K or True
    bound = 1
    for _ in range(K):
        bound = (m * bound + 1) // 2 + 1
    assert bound * (2 ** K) < 2 ** 62, 'int64 overflow risk'
    nus = np.array([nu(m, j) for j in range(0, K + 1)], dtype=np.int64)
    dp = {E: trunc(m, K, E) for E in LADDER}
    full = full_cocycle(m, K)
    s = driving_fast(m, K)              # s_2..s_K
    census = {}
    for b in (1, -1):
        t0 = time.time()
        r0 = np.arange(1 << K, dtype=np.int64)
        n = r0.copy()
        a = np.zeros_like(n)
        lo = np.zeros_like(n)
        hi = np.zeros_like(n)
        word = np.zeros_like(n)
        # per-level censuses: for each k' we need counts confined through
        # k'.  Track running min/max and record at every level.
        conf = {}
        never = {}
        firstdip = {}
        for j in range(1, K + 1):
            par = n & 1
            word |= par << (j - 1)
            a += par
            n = np.where(par == 1, (m * n + b) // 2, n // 2)
            e = a - nus[j]
            if j >= 2:
                # first-dip at level j: confined through j-1 (lo >= 0),
                # hi through j-1 <= E, and e == -1
                pre_ok = lo >= 0
                dip = e == -1
                firstdip[j] = {E: int(np.count_nonzero(pre_ok & (hi <= E) & dip)) >> (K - j)
                               for E in LADDER}
                firstdip[(j, 'all')] = int(np.count_nonzero(pre_ok & dip)) >> (K - j)
                assert np.count_nonzero(pre_ok & dip) % (1 << (K - j)) == 0
            lo = np.minimum(lo, e)
            hi = np.maximum(hi, e)
            # census at level j: each class mod 2^j appears 2^(K-j) times
            never[j] = int(np.count_nonzero(lo >= 0)) >> (K - j)
            conf[j] = {E: int(np.count_nonzero((lo >= 0) & (hi <= E))) >> (K - j)
                       for E in LADDER}
            # exact divisibility check (the prefix is a class function)
            assert np.count_nonzero(lo >= 0) % (1 << (K - j)) == 0
        # (3) bijection at level K
        distinct = len(np.unique(word)) == (1 << K)
        # (1),(2)
        ok = distinct
        for j in range(1, K + 1):
            ok &= never[j] == full[j - 1][2]
            for E in LADDER:
                ok &= conf[j][E] == dp[E][j - 1][2]
        # (6) first dips: word reading at levels j >= 2
        for j in range(2, K + 1):
            for E in LADDER:
                ok &= firstdip[j][E] == dp[E][j - 1][3]
            # E-free first dips == g_(j-1)(0) at jumps, 0 at non-jumps
            if s[j - 2] == 1:
                ok &= firstdip[(j, 'all')] == full[j - 2][3]
            else:
                ok &= firstdip[(j, 'all')] == 0
        # (5) balanced ray realization
        ray = [1] + s
        ray_int = sum(bit << i for i, bit in enumerate(ray))
        idx = np.nonzero(word == ray_int)[0]
        ok &= len(idx) == 1
        if len(idx) == 1:
            # replay that class and check excess identically 0
            x = int(r0[idx[0]])
            aa = 0
            zero = True
            for j in range(1, K + 1):
                p = x & 1
                aa += p
                x = (m * x + b) // 2 if p else x // 2
                zero &= (aa - int(nus[j])) == 0
            ok &= zero
        census[b] = (conf, never, firstdip)
        print(f'({m},{b:+d}) k<={K}: bijection(2^k distinct words)={distinct}; '
              f'confined censuses == reviewer DP at every k<={K}, E in {LADDER}; '
              f'never-dipped == N_m; first-dips == Shed_E (j>=2) and == g_(j-1)(0) '
              f'at jumps; balanced ray realized once with excess 0: {ok}  '
              f'({time.time()-t0:.1f}s)', flush=True)
        ok_all &= ok
    blind = census[1] == census[-1]
    print(f'm={m}: b=+1 and b=-1 censuses identical (all k, all E): {blind}')
    ok_all &= blind
print('ALL OK' if ok_all else 'SOME CHECK FAILED')
