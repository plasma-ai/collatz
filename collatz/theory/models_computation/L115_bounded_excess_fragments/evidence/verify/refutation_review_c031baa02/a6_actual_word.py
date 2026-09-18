"""Attack A6: the (ii) bracketing step on the ACTUAL driving word by a
transfer-matrix route, and both (ii) conclusions against exact S_E(k).

For each certified cell (m, L, E) with recorded (lower, upper):
  (1) actual-window identity: for j = 1..JMAX, with w_j = (s_{j+1}..s_{j+L})
      the actual window, W = explicit matrix product over w_j (indep.mat
      route), check S_E(j+L) == sum_e colsum_e(W) g_j(e) exactly, where
      g_j is the reviewer's truncated vector at level j;
  (2) the bracket mincol * S_E(j) <= S_E(j+L) <= maxcol * S_E(j) for
      EVERY j <= KMAX - L, with mincol/maxcol from the A2 JSON (my own
      column sums), and record the tightest observed ratios
      S_E(j+L)/S_E(j) against [mincol, maxcol] (the claim's own units);
  (3) both conclusions for every k <= KMAX:
      S_E(k) >= (num/den)^(k-L)   and   S_E(k) <= (2den/num)^L (num/den)^k,
      as single integer inequalities;
  (4) the proof's chaining bound S_E(k) <= maxcol^t 2^r and
      S_E(k) >= mincol^t with k-1 = tL + r, every k <= KMAX.
KMAX = 6000 (beyond cycle 2's k = 4000), JMAX = 200 windows per cell for
the matrix identity (E <= 8), 40 for larger E.
"""

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from indep import driving_fast, trunc_vectors, window_product, colsums

KMAX = 6000
cols = json.load(open(Path(__file__).resolve().parent / 'a2_colsums.json'))
CELLS = {(3, 512): {2: ((5, 3), (7, 4)), 4: ((9, 5), (28, 15)),
                    5: ((28, 15), (17, 9)), 6: ((15, 8), (243, 128)),
                    7: ((15, 8), (39, 20)), 8: ((17, 9), (39, 20)),
                    12: ((19, 10), (39, 20)), 16: ((19, 10), (39, 20)),
                    24: ((19, 10), (63, 32)), 32: ((19, 10), (63, 32)),
                    48: ((19, 10), (255, 128))},
         (5, 256): {2: ((7, 4), (9, 5)), 4: ((15, 8), (39, 20)),
                    8: ((19, 10), (63, 32)), 16: ((19, 10), (255, 128)),
                    32: ((19, 10), (2, 1))}}
ok_all = True
for (m, L), cells in CELLS.items():
    s = driving_fast(m, KMAX + 1)     # s_2 .. s_{KMAX+1}
    for E, ((ln, ld), (un, ud)) in sorted(cells.items()):
        t0 = time.time()
        mincol = int(cols[f'{m}:{E}']['mincol'])
        maxcol = int(cols[f'{m}:{E}']['maxcol'])
        vecs = trunc_vectors(m, KMAX, E)          # vecs[j-1] = g_j
        S = [None] + [sum(v) for v in vecs]       # S[k] = S_E(k)
        # (1) actual-window identity
        JMAX = 200 if E <= 8 else 40
        ok1 = True
        for j in range(1, JMAX + 1):
            w = tuple(s[j - 1: j - 1 + L])        # s_{j+1}..s_{j+L}
            cs = colsums(window_product(w, E))
            ok1 &= S[j + L] == sum(cs[e] * vecs[j - 1][e] for e in range(E + 1))
            ok1 &= mincol <= min(cs) and max(cs) <= maxcol
        # (2) bracket for every j
        ok2 = True
        tight_lo = tight_hi = None
        for j in range(1, KMAX - L + 1):
            ok2 &= mincol * S[j] <= S[j + L] <= maxcol * S[j]
        # tightest observed ratio in the claim's units: L-th root proxy via
        # exact comparison against ladder rationals is done in (3); here
        # report min/max of S[j+L]/S[j] relative to mincol/maxcol as floats
        import math
        rat = [S[j + L] / S[j] for j in range(1, KMAX - L + 1, 37)]
        lo_gap = min(r / mincol for r in rat)
        hi_gap = max(r / maxcol for r in rat)
        # (3) both conclusions, single integer inequalities
        ok3 = True
        for k in range(1, KMAX + 1):
            # lower: S(k) >= (ln/ld)^(k-L)
            if k >= L:
                ok3 &= S[k] * ld ** (k - L) >= ln ** (k - L)
            else:
                ok3 &= S[k] * ln ** (L - k) >= ld ** (L - k)
            # upper: S(k) <= (2ud/un)^L (un/ud)^k  <=> S(k) un^L ud^k <= (2ud)^L un^k
            ok3 &= S[k] * un ** L * ud ** k <= (2 * ud) ** L * un ** k
        # (4) the proof's raw chaining bounds
        ok4 = True
        for k in range(1, KMAX + 1):
            t, r = divmod(k - 1, L)
            ok4 &= S[k] >= mincol ** t
            ok4 &= S[k] <= maxcol ** t * 2 ** r
        ok = ok1 and ok2 and ok3 and ok4
        ok_all &= ok
        print(f'm={m} L={L} E={E}: window identity+in-bracket for j<={JMAX}: {ok1}; '
              f'bracket every j<={KMAX-L}: {ok2} (min ratio/mincol={lo_gap:.3g}, '
              f'max ratio/maxcol={hi_gap:.3g}); both (ii) conclusions k<={KMAX}: {ok3}; '
              f'chaining bounds: {ok4}  ({time.time()-t0:.1f}s)', flush=True)
print('ALL OK' if ok_all else 'SOME CHECK FAILED')
