#!/usr/bin/env python3
"""Second (independent) evidence route for L295: replay of the five
realized (19, 30) funded floor-segment witnesses.

The claim page's realized-witness addendum exhibits five integers
realizing the full pure-(III) funded floor-segment predicate at
cell (O, N) = (19, 30). This leg replays each witness with the
evaluator alone — T steps and the certified D3 — INDEPENDENT of all
word/segment machinery in main.py:

- both endpoints are certified coasts (D3 = 0, even, pd);
- the interior is coast-free (D3 != 0 at all 29 interior points);
- the 31-point parity string is exactly
  0010110110110110110110110110110 (19 odd points, 30 steps);
- funded strictly (x_30 > x_0) with every odd point >= 41;
- witness #1's endpoint 6,973,568,792 and gain +531,117,876 exact,
  and all five gains pinned.

Runtime: --quick and full identical, < 1 s (the predicate is a
fixed finite replay; both modes run all five witnesses).
"""

import sys

from tools import Checker, evidence_parser, t_step, v2

evidence_parser(
    'Replay the five (19, 30) funded floor-segment witnesses with '
    'T + D3 only (independent of the word machinery).'
).parse_args()
checker = Checker()

WORD = '0010110110110110110110110110110'      # 31-point convention
N_STEPS = 30
WITNESSES = (
    (6442450916, 6973568792, 531117876),
    (10737418212, 11622614660, 885196448),
    (27917287396, 30218798132, 2301510736),
    (32212254692, 34867844000, 2655589308),
    (45097156580, 48814981604, 3717825024),
)


def v(x):
    """Germ(-1) depth v(x) = v_2(x + 1)."""
    return v2(x + 1)


def d3(x):
    """D3(x) = max_{k>=0} (3 v(T^k x) - 2k) under the certified
    stopping rule (soundness constant 3^3 < 2^5)."""
    best = 3 * v(x)
    y = x
    k = 0
    while True:
        if (1 << (best + 2 * k)) >= (y + 1) ** 3:
            return best
        y = t_step(y)
        k += 1
        term = 3 * v(y) - 2 * k
        if term > best:
            best = term


for i, (x0, x_end, gain) in enumerate(WITNESSES, 1):
    xs = [x0]
    for _ in range(N_STEPS):
        xs.append(t_step(xs[-1]))
    parity = ''.join(str(x % 2) for x in xs)
    odd_pts = [x for x in xs[:N_STEPS] if x % 2 == 1]
    ok_ends = (d3(xs[0]) == 0 and d3(xs[N_STEPS]) == 0
               and xs[0] % 2 == 0 and xs[N_STEPS] % 2 == 0)
    ok_interior = all(d3(xs[t]) != 0 for t in range(1, N_STEPS))
    checker.check(
        f'witness #{i} x_0 = {x0}: coast endpoints, coast-free '
        f'interior, word exact (19 odd / 30 steps), funded '
        f'strictly with odd points >= 41 — x_30 = {xs[N_STEPS]}, '
        f'gain = {xs[N_STEPS] - x0}',
        ok_ends and ok_interior and parity == WORD
        and len(odd_pts) == 19 and min(odd_pts) >= 41
        and xs[N_STEPS] == x_end and xs[N_STEPS] - x0 == gain
        and xs[N_STEPS] > x0)

sys.exit(checker.finish())
