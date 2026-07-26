#!/usr/bin/env python3
"""L333 attack leg B (original design): the two handoff concerns on
P1 -- the swapped-read BFS that never runs, and the imported
break-at-22 constant -- adjudicated by running the missing
computations.

CONCERN 1 (P1 swapped-read BFS short-circuits). The statement claims
the fresh BFS "returns the diagonals B_1^+(r) = 2r and B_1^-(r) = r
at every r <= 8 under the true read only". In the harness as
originally committed, p1_law under the swapped read returned FALSE at
the loop-identity guard BEFORE any BFS ran -- so the "true read only"
half rested entirely on the loop identity, and the swapped DIAGONAL
comparison was never executed. The routed repair reorders p1_law
(diagonals before the guard; source-pinned below). This leg executes
the comparison independently:
the BFS minima are computed once per (r, sign) and compared against
the SWAPPED slope prediction -- they fail at every r <= 8, both
signs. So the concern is real (dead code path in the committed
detector) and the CONSUMING verdict is ROBUST (it survives the
stronger detector that does not short-circuit).

CONCERN 2 (unchecked break-at-22 import). The transport-status
guardrail asserts "P1's globally certified ranges differ -- all r at
c = -1 against break-at-22 at c = +1" -- imported from L324's tables,
never computed in this claim's evidence. This leg computes it:
  - c = -1: B_1^-(r) = r for ALL r is a one-line theorem (every
    backward letter is >= 1 and the all-loop walk attains r);
    verified by BFS at r <= 12 on top of the argument.
  - c = +1: B_1^+(r) = 2r for every r <= 21 and B_1^+(22) = 43 < 44
    -- the first diagonal break is EXACTLY at r = 22 (budget 2r + 2
    suffices: the all-loop walk caps the minimum at 2r, so any break
    is visible within it). The imported constant is TRUE; the defect
    is that the committed evidence never checks it.

Source pins: the committed evidence's p1_law is verified (by reading
the file) to run its BFS diagonal loop before the loop-identity
guard -- the repaired order, under which the swapped comparison
executes; pins fail if the harness is edited, forcing
re-adjudication.

Runtime ~40 s (the r <= 22 BFS ladder dominates). Deterministic,
stdlib only.
"""

import re
import sys
from pathlib import Path

EV = Path(__file__).resolve().parents[1] / 'main.py'


def preds(u, c, max_e):
    out = []
    for e in range(1, max_e + 1):
        t = u * (1 << e) - c
        if t % 3 == 0 and t // 3 >= 1 and (t // 3) % 2 == 1:
            out.append((t // 3, e))
    return out


def b1(r, c, budget):
    frontier = {1: 0}
    for _ in range(r):
        nxt = {}
        for u, E in frontier.items():
            for v, e in preds(u, c, budget - E):
                if v not in nxt or E + e < nxt[v]:
                    nxt[v] = E + e
        frontier = nxt
    return min(frontier.values())


def main():
    failures = 0

    def check(label, ok):
        nonlocal failures
        print(('PASS' if ok else 'FAIL'), label)
        if not ok:
            failures += 1

    # concern 1: the un-short-circuited swapped diagonal comparison
    ok_swap = True
    for c, true_slope, swap_slope in ((1, 2, 1), (-1, 1, 2)):
        for r in range(1, 9):
            b = b1(r, c, 3 * r + 4)
            ok_swap &= b == true_slope * r and b != swap_slope * r
    check('the swapped-slope diagonal comparison, actually executed: '
          'B_1^c(r) equals the true-read slope and differs from the '
          'swapped-read slope at EVERY r <= 8, both signs -- the '
          'CONSUMING verdict survives the detector that does not '
          'short-circuit', ok_swap)

    src = EV.read_text()
    m = re.search(r'def p1_law\(c_map, c_read\):\n(.*?)\n\n', src, re.S)
    body = m.group(1) if m else ''
    guard_pos = body.find('3 + c_map != 2 ** s')
    bfs_pos = body.find('b1(')
    check('source pin, re-adjudicated after the routed repair: the '
          'committed p1_law now runs its BFS diagonal loop BEFORE '
          'the loop-identity guard, so the swapped-slope comparison '
          'executes (the original guard-first order left it dead '
          'code); this pin fails when the harness is edited',
          m is not None and 0 <= bfs_pos < guard_pos)

    # concern 2: the break-at-22 import, computed in place
    check('c = -1 all-r law: every backward letter is >= 1 and the '
          'all-loop walk attains E = r, so B_1^-(r) = r for ALL r; '
          'BFS confirms at r <= 12',
          all(b1(r, -1, 2 * r + 2) == r for r in range(1, 13)))
    ok_plus = all(b1(r, 1, 2 * r + 2) == 2 * r for r in range(1, 22))
    b22 = b1(22, 1, 46)
    check('c = +1: B_1^+(r) = 2r at every r <= 21 (budget 2r + 2 '
          'suffices since the all-loop walk caps the min at 2r)',
          ok_plus)
    check('c = +1: B_1^+(22) = 43 < 44 -- the first diagonal break '
          'is EXACTLY at r = 22: the guardrail\'s imported constant '
          'is TRUE (the committed evidence now carries the same '
          'ladder as Q6b)', b22 == 43)

    print('leg B verdict:',
          'SHORT-CIRCUIT REAL BUT VERDICT ROBUST; BREAK-AT-22 TRUE'
          if failures == 0 else '%d failed' % failures)
    return 0 if failures == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
