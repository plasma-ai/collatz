"""Attack A1: independent derivation of the block family.

Route: the L+1 length-L windows of the TWO-SIDED lower mechanical word
t_d = floor((d+1) theta) - floor(d theta), theta = log_m 2, at start
positions c = -L..0.  Derivation: the window read at a circle point x
has letter i = 1 iff {x + (i-1) theta} >= 1 - theta iff x lies in the
arc [P(-i), P(-i+1)); so letters are constant on the cells cut by
P(0), P(-1), ..., P(-L); the point P(c) = {c theta} is the LEFT endpoint
of one cell and, with the floor (>=) convention, reads that cell's word.
Hence the L+1 windows at c = -L..0 are the L+1 cell words.  No sorting
of breakpoints, no pairwise circle comparisons, no factor scan.

Checks: (a) L+1 distinct blocks; (b) as a SET equal to the evidence's
interval_blocks(m, L); (c) sanity: every actual window
(s_{j+1}..s_{j+L}), j = 1..HORIZON, of the driving word is in the set,
and every block is hit (exactness of 'exact superset').
"""

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[7] /
                'collatz/theory/models_computation/'
                'L115_bounded_excess_fragments/evidence'))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from util.fragments import interval_blocks  # author's, for comparison only
from indep import blocks_two_sided, driving_fast

HORIZON = 300_000

for m, L in ((3, 512), (5, 256)):
    t0 = time.time()
    mine = blocks_two_sided(m, L)
    theirs = interval_blocks(m, L)
    distinct = len(set(mine)) == L + 1 == len(mine)
    same = set(mine) == set(theirs)
    print(f'm={m} L={L}: mine distinct L+1: {distinct}; '
          f'set-equal to evidence blocks: {same}; '
          f'order-equal: {mine == theirs}  ({time.time()-t0:.1f}s)')
    # sanity factor scan of the actual one-sided driving word
    s = driving_fast(m, HORIZON + L + 2)      # s_2 .. s_{HORIZON+L+2}
    # window (s_{j+1} .. s_{j+L}) for j >= 1 -> s index j+1-2 = j-1
    S = set(mine)
    hit = set()
    bad = 0
    for j in range(1, HORIZON + 1):
        w = tuple(s[j - 1: j - 1 + L])
        if w in S:
            hit.add(w)
        else:
            bad += 1
    print(f'   actual windows j<= {HORIZON}: not-in-family = {bad}; '
          f'blocks hit = {len(hit)} of {L+1}')
    # ones-counts of the blocks: a Sturmian factor set has exactly two
    # ones-counts h, h+1 at each length
    ones = sorted(set(sum(b) for b in mine))
    print(f'   ones-counts among blocks: {ones}')
