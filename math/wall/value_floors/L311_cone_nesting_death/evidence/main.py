"""Machine evidence for L311 (cone-nesting death).

Checks, in exact integer arithmetic throughout:

  A  universality: at every realized coast anchor of the battery
     (as on the L310 evidence: T-orbits of 27, 703, 26623, 9663,
     41-fenced), the strict-tightening count over prior anchors
     equals the anchor index -- the quantum 2 x lag is positive at
     every pair -- so the candidate reads the anchor count only.
  B  teeth: across non-coast pd anchors the quantum 2g - 3 dv
     differs from 2g at realized pairs (the counter would NOT
     collapse off the coast stratum: the collapse is a coast fact,
     not an artifact of the counter).
  C  the no-wall family: along the T-orbit of 2^j the coasts are
     exactly the values 2^i with i >= 2 (D3(2) = 1, D3(1) = 3, and
     no coast inside the terminal cycle), so the orbit carries
     exactly j - 1 coasts; verified at j in {2, 3, 8, 32, 64, 128,
     200} (quick: {2, 3, 8, 32}), strictly increasing: convergent
     orbits realize unbounded coast counts, so no true
     integral-orbit wall bounds the anchor count.

Runtime: --quick ~0.5 s; default (full) ~1 s. Exit 0 = all pass.
"""

import sys

from tools import Checker, evidence_parser, v2
from tools.core.maps import collatz_t

arguments = evidence_parser('Verify L311, cone-nesting death.').parse_args()
checker = Checker()

seeds = (27, 703) if arguments.quick else (27, 703, 26623, 9663)
family = (2, 3, 8, 32) if arguments.quick else (2, 3, 8, 32, 64, 128, 200)


def v(x):
    return v2(x + 1)


def orbit_to_cycle(x0):
    xs = [x0]
    while xs[-1] != 1:
        xs.append(collatz_t(xs[-1]))
    for _ in range(6):
        xs.append(collatz_t(xs[-1]))
    return xs


def d3_array(xs):
    vs = [v(x) for x in xs]
    return vs, [max(3 * vs[t + k] - 2 * k for k in range(len(xs) - t))
                for t in range(len(xs) - 3)]


# -- A/B: universality on the battery ----------------------------------
a_ok, n_anchors = True, 0
b_diff, n_pd_pairs = 0, 0
for x0 in seeds:
    xs = orbit_to_cycle(x0)
    vs, d3s = d3_array(xs)
    hi = next((t for t, x in enumerate(xs) if x < 41), len(xs))
    window = range(min(hi, len(d3s)))
    coast_ts = [t for t in window if d3s[t] == 0]
    for j, sj in enumerate(coast_ts):
        count = sum(1 for si in coast_ts[:j]
                    if 2 * (sj - si) - 3 * (vs[sj] - vs[si]) > 0)
        a_ok &= (count == j)
        n_anchors += 1
    pd_ts = [t for t in window if d3s[t] == 3 * vs[t] and d3s[t] > 0]
    for ta, tb in zip(pd_ts, pd_ts[1:]):
        n_pd_pairs += 1
        b_diff += (2 * (tb - ta) - 3 * (vs[tb] - vs[ta]) != 2 * (tb - ta))
checker.check('A strict-tightening count == anchor index at every realized '
              'coast anchor', a_ok and n_anchors > 0, f'{n_anchors} anchors')
checker.check('B teeth: off the coast stratum the quantum reads depth '
              '(2g - 3dv != 2g realized)', 0 < b_diff <= n_pd_pairs,
              f'{b_diff} of {n_pd_pairs} pd pairs')

# -- C: the 2^j family --------------------------------------------------
prev, c_ok = -1, True
for j in family:
    xs = orbit_to_cycle(2 ** j)
    vs, d3s = d3_array(xs)
    n_coasts = sum(1 for t in range(len(d3s)) if d3s[t] == 0)
    c_ok &= (n_coasts == j - 1 > prev)
    prev = n_coasts
    # boundary values: D3(2) = 1, D3(1) = 3 on this orbit's own tail
    t2 = xs.index(2)
    t1 = xs.index(1)
    if t2 < len(d3s) and t1 < len(d3s):
        c_ok &= (d3s[t2] == 1 and d3s[t1] == 3)
checker.check('C the orbit of 2^j carries exactly j - 1 coasts, strictly '
              'increasing (D3(2) = 1, D3(1) = 3 pinned)',
              c_ok, f'j in {family}')

sys.exit(checker.finish())
