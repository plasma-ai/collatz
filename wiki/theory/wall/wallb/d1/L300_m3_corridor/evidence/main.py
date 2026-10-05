#!/usr/bin/env python3
"""Evidence for L300 (the corridor at M = 3).

What this checks (exact integer arithmetic in every verdict path;
q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x; the M = 3 ramp
cap is L299's O_max(N) = floor((3N - 6)/4) for N >= 4 and N = 2,
O_max(3) = 1; FUNDED cell arithmetic = 41^O 2^N <= 124^O):

1. RC3-a kill table: every cell (O, N) with N <= 13 and
   0 <= O <= O_max(N) fails funding (41^O 2^N > 124^O; O = 0 dead
   by 2^N > 1) -- exhaustive.
2. RC3-b the floor cell (9, 14): funds exactly with margin
   124^9 - 41^9 2^14 = 1567162698576281600; ramp-TIGHT
   (4*9 = 36 = 3*14 - 6); at the tight residue 14 == 2 mod 4; and
   O = 9's minimal ramp-admissible N = ceil((4*9 + 6)/3) = 14
   exactly (the floor closes on itself).
3. RC3-c near-floor ladder N = 14..23: alive exactly
   {14, 17, 18, 19, 20, 21, 22, 23}; N = 15 DEAD with exact margin
   41^9 2^15 - 124^9 = 3796662914534375424 at its ramp cap O = 9;
   N = 16 DEAD with exact margin 41^10 2^16 - 124^10 =
   20224849900967362560 at its ramp cap O = 10; aliveness verified
   by the actual funded compare at the per-N minimal funded O,
   ramp-admissibility included.
4. RC3-d open above the floor: the admissible interval
   [9N/14, (3N - 6)/4] has length (3N - 42)/28 >= 1 exactly when
   N >= 24 (two-sided integer boundary check), and the explicit
   witness O = ceil(9N/14) is ramp-admissible AND funds by the
   actual integer inequality at every N = 24..40 (full: 24..60).
5. RC3-e the O-floor: every O = 1..8 fails funding at its minimal
   ramp-admissible N = ceil((4O + 6)/3) (and deadness is monotone
   upward in N: 2^N grows while the other factors are fixed) --
   O >= 9 forced.
6. RC3-f FR3's density-3/4 face (3, 4): funds pre-ramp
   (124^3 = 1906624 > 1102736 = 41^3 2^4) but is ramp-DEAD
   (4*3 = 12 > 6 = 3*4 - 6).
7. FENCE (battery datum, never non-existence): on a fresh orbit
   battery (convergent seeds 27, 703, 26623, 9663, windowed to
   points >= 41), no funded segment has M_seg <= 3; counts pinned
   (17 segments, 2 funded, min funded max-run 5).
8. Falsifier controls: named falsifying inputs fed through the
   same predicates come out False ((9, 13) fails ramp
   admissibility; N = 12 claimed alive fails; the witness O - 1
   at N = 24 fails funding and O + 1 fails the ramp).

Runtime: --quick and full both well under 1 s (full extends the
open-above witness table from N <= 40 to N <= 60).
"""

import sys

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L300 (the corridor at M = 3): the kill table, the '
    '(9, 14) floor with exact margins, the near-floor ladder, the '
    'open-above-the-floor witness table, the O-floor, the FR3 '
    'face, and the battery fence.'
).parse_args()
checker = Checker()

WITNESS_CAP = 40 if arguments.quick else 60


def omax(n_steps):
    """L299's sharp M = 3 ramp cap (exceptional cell included)."""
    return 1 if n_steps == 3 else (3 * n_steps - 6) // 4


def funds(odds, n_steps):
    """FR1(b) cell arithmetic, exact."""
    return 41 ** odds * 2 ** n_steps <= 124 ** odds


def min_funded_odds(n_steps):
    """Smallest O with 41^O 2^N <= 124^O."""
    odds = 0
    while not funds(odds, n_steps):
        odds += 1
    return odds


def ceil_div(a, b):
    return -(-a // b)


# ----------------------------------------------------------------------
# 1.-3. kill table, floor cell, near-floor ladder
# ----------------------------------------------------------------------

def corridor_block():
    ok_kill = all(not funds(o, n)
                  for n in range(2, 14)
                  for o in range(0, omax(n) + 1))
    checker.check(
        'RC3-a kill table: every ramp-admissible cell with N <= 13 '
        'fails funding (41^O 2^N > 124^O exact, O = 0 included)',
        ok_kill)

    margin = 124 ** 9 - 41 ** 9 * 2 ** 14
    checker.check(
        'RC3-b floor cell (9, 14): funds with exact margin '
        '124^9 - 41^9 2^14 = 1567162698576281600; ramp-tight '
        '4*9 = 36 = 3*14 - 6 at the tight residue 14 == 2 mod 4; '
        'minimal ramp-admissible N for O = 9 is 14 (floor closure)',
        funds(9, 14) and margin == 1567162698576281600
        and 4 * 9 == 3 * 14 - 6 and 14 % 4 == 2
        and ceil_div(4 * 9 + 6, 3) == 14)

    alive = {n for n in range(14, 24)
             if min_funded_odds(n) <= omax(n)}
    dead_15 = 41 ** 9 * 2 ** 15 - 124 ** 9
    dead_16 = 41 ** 10 * 2 ** 16 - 124 ** 10
    ok_alive = all(
        funds(min_funded_odds(n), n)
        and 4 * min_funded_odds(n) <= 3 * n - 6
        for n in sorted(alive))
    checker.check(
        'RC3-c ladder N = 14..23: alive exactly {14, 17..23}; '
        'N = 15 dead at its ramp cap O = 9 with exact margin '
        '3796662914534375424; N = 16 dead at O = 10 with exact '
        'margin 20224849900967362560; every alive N verified by the '
        'actual funded compare at its minimal funded O',
        alive == {14, 17, 18, 19, 20, 21, 22, 23}
        and omax(15) == 9 and dead_15 == 3796662914534375424
        and omax(16) == 10 and dead_16 == 20224849900967362560
        and ok_alive)


# ----------------------------------------------------------------------
# 4.-5. open above the floor; the O-floor
# ----------------------------------------------------------------------

def openness_block():
    ok_boundary = all((3 * n - 42 >= 28) == (n >= 24)
                      for n in range(14, WITNESS_CAP + 1))
    ok_witness = all(
        4 * ceil_div(9 * n, 14) <= 3 * n - 6
        and funds(ceil_div(9 * n, 14), n)
        for n in range(24, WITNESS_CAP + 1))
    checker.check(
        f'RC3-d open above the floor: interval length '
        f'(3N - 42)/28 >= 1 exactly when N >= 24 (two-sided); the '
        f'witness O = ceil(9N/14) is ramp-admissible and funds by '
        f'actual integer inequality at every N = 24..{WITNESS_CAP}',
        ok_boundary and ok_witness)

    ok_ofloor = all(
        not funds(o, ceil_div(4 * o + 6, 3))
        for o in range(1, 9))
    checker.check(
        'RC3-e O-floor: every O = 1..8 fails funding at its minimal '
        'ramp-admissible N = ceil((4O + 6)/3); deadness is monotone '
        'upward in N -- O >= 9 forced',
        ok_ofloor)


# ----------------------------------------------------------------------
# 6. the FR3 density-3/4 face
# ----------------------------------------------------------------------

def face_block():
    checker.check(
        'RC3-f FR3 face (3, 4): funds pre-ramp (124^3 = 1906624 > '
        '1102736 = 41^3 2^4) but is ramp-dead (4*3 = 12 > 6 = '
        '3*4 - 6)',
        124 ** 3 == 1906624 and 41 ** 3 * 2 ** 4 == 1102736
        and 124 ** 3 > 41 ** 3 * 2 ** 4
        and 4 * 3 > 3 * 4 - 6)


# ----------------------------------------------------------------------
# 7. the fence (fresh battery, funded segments)
# ----------------------------------------------------------------------

def t_map(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def fence_block():
    segments = []
    for seed in (27, 703, 26623, 9663):
        orbit = [seed]
        while orbit[-1] != 1:
            orbit.append(t_map(orbit[-1]))
        extended = orbit + [2, 1, 2, 1]
        d3 = [0] * len(extended)
        for j in range(len(extended) - 2, -1, -1):
            depth = v2(extended[j] + 1) if (extended[j] + 1) % 2 == 0 else 0
            d3[j] = max(3 * depth, d3[j + 1] - 2)
        coasts = [i for i, x in enumerate(orbit)
                  if x % 2 == 0 and d3[i] == 0 and x >= 41]
        for a, b in zip(coasts, coasts[1:]):
            if b - a >= 2 and all(orbit[j] >= 41 for j in range(a, b + 1)):
                word = [orbit[j] % 2 for j in range(a + 1, b)]
                max_run = current = 0
                for bit in word:
                    current = current + 1 if bit else 0
                    max_run = max(max_run, current)
                segments.append((b - a, sum(word), max_run,
                                 orbit[a], orbit[b]))
    funded = [s for s in segments if s[4] >= s[3]]
    checker.check(
        'FENCE on a fresh battery (seeds 27, 703, 26623, 9663, '
        'points >= 41): no funded segment has M_seg <= 3; counts '
        'pinned (17 segments, 2 funded, min funded max-run 5) -- a '
        'fence datum, never non-existence',
        len(segments) == 17 and len(funded) == 2
        and min(s[2] for s in funded) == 5
        and all(s[2] > 3 for s in funded))


# ----------------------------------------------------------------------
# 8. falsifier controls (named inputs, same predicates)
# ----------------------------------------------------------------------

def falsifier_block():
    bad_ramp = 9 <= omax(13)                       # (9, 13): 9 > 8
    bad_alive = min_funded_odds(12) <= omax(12)    # N = 12 alive?
    witness_24 = ceil_div(9 * 24, 14)
    bad_fund = funds(witness_24 - 1, 24)           # O - 1 loses funding
    bad_cap = 4 * (witness_24 + 1) <= 3 * 24 - 6   # O + 1 breaks the ramp
    checker.check(
        'falsifier controls: (9, 13) fails ramp admissibility; '
        'N = 12 claimed alive fails; at N = 24 the witness O - 1 '
        'fails funding and O + 1 fails the ramp',
        not bad_ramp and not bad_alive
        and not bad_fund and not bad_cap)


corridor_block()
openness_block()
face_block()
fence_block()
falsifier_block()
sys.exit(checker.finish())
