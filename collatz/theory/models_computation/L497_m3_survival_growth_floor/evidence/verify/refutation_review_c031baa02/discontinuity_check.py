"""Exact check of the proof's discontinuity bookkeeping for (i): crossing
breakpoint P(-c) rightward flips exactly letters c (0->1) and c+1
(1->0) for 1 <= c <= L-1; crossing P(0) flips only letter 1 (1->0);
crossing P(-L) flips only letter L (0->1).  Uses the author's sorted
cell order (position k = cell right of breakpoint idx[k]) and the
independent visiting-index blocks."""
import sys
from functools import cmp_to_key
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[7] /
                'collatz/theory/models_computation/'
                'L497_m3_survival_growth_floor/evidence'))
import main as author
from indep_colsums import blocks_by_visit

ok = True
for m, L in [(3, 512), (5, 256), (3, 64), (5, 64), (3, 5), (5, 5)]:
    cache = {}
    idx = sorted(range(-L, 1), key=cmp_to_key(lambda x, y: author.cmp_points(m, x, y, cache)))
    bl = blocks_by_visit(m, L, 6000)
    good = True
    for k in range(L + 1):
        c = -idx[k]                      # breakpoint P(-c) is the left end of cell k
        prev = bl[k - 1]                 # k = 0 wraps to the last cell (left of P(0))
        cur = bl[k]
        diff = [i + 1 for i in range(L) if prev[i] != cur[i]]
        if c == 0:
            exp = [1]; dirs = prev[0] == 1 and cur[0] == 0
        elif c == L:
            exp = [L]; dirs = prev[L - 1] == 0 and cur[L - 1] == 1
        else:
            exp = [c, c + 1]
            dirs = prev[c - 1] == 0 and cur[c - 1] == 1 and prev[c] == 1 and cur[c] == 0
        good &= diff == exp and dirs
    ok &= good
    print('  [%s] m=%d L=%d: adjacent cells differ exactly in the predicted letters with the predicted directions' % ('ok' if good else 'FAIL', m, L))
print('ALL OK' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)
