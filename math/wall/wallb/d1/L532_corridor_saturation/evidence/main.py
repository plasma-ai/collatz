#!/usr/bin/env python3
"""Evidence for L532 (corridor saturation at depth 4).

What this checks (exact integer arithmetic in every verdict path;
q = 3; the depth-M constraint set is L299's with the run cap at M:
offset-1 even, maximal 1-runs of length L <= M, entry gates
3L <= 2k; O_max^M(N) by exact DP over words of length m = N - 1;
M = None is the uncapped cone; FUNDED = 41^O 2^N <= 124^O):

1. DP validation: the M = 3 column of the DP equals L299's proved
   closed form floor((3N - 6)/4) (exceptional cell N = 3) at every
   N = 2..60 -- the DP is checked against a theorem before it is
   consumed.
2. SAT-a cone equality: O_max^M(N) is identical across
   M = 4..12 and M = inf at every N <= 12 (the cone-equality
   lemma's arithmetic 3*5 = 15 <= 2k forces k >= 8 and end
   >= 12 is displayed); the M = 4 and M = 5 columns first differ
   at N = 17 (m = 16, the falsifier boundary); and O_max^M(N) is
   nondecreasing in M for M = 3..12 at every N <= 40.
3. RC45-a kill table: every cell (O, N) with N <= 10 and
   0 <= O <= O_max^M(N) fails funding at M = 4 and 5 -- and at the
   CONE caps, so the kill transfers to every M.
4. RC45-b the floor (7, 11), twice tight: funds with exact margin
   124^7 - 41^7 2^11 = 51909916686336;
   O_max^4(11) = O_max^5(11) = O_max^inf(11) = 7; the deficit
   displays 5*7 = 35 = 4*11 - 9 and 6*7 = 42 = 5*11 - 13; minimal
   ramp-admissible N for O = 7 is 11 at both depths (the floor
   closes on itself twice).
5. RC45-c ladder N = 11..17: alive exactly {11, 14, 15, 16, 17},
   dead exactly {12, 13}, at BOTH depths; the caps at N = 12, 13
   coincide (O = 7, 8), dead margins 41^7 2^12 - 124^7 =
   346946836221952 and 41^8 2^13 - 124^8 = 9517440447225856; and
   N = 12, 13 are dead against the CONE caps (7 < 8 and 8 < 9
   funded minima) -- dead at EVERY depth.
6. RC45-d open above the floor: the witness O = ceil(7N/11) is
   ramp-admissible at both depths and funds by the actual integer
   inequality at every N = 14..40 (full: 14..60); the constructive
   family w_m = 0 1 0 1 1 0 (1 1 1 1 0)^* truncated to m offsets
   is legal at M = 4 with exactly 3 + 4t + r ones (m = 6 + 5t + r)
   at every m = 6..59, giving O_max^M(N) >= (4N - 13)/5; and the
   boundary (4N - 13)/5 >= (7N + 11)/11 iff N >= 22 is two-sided
   (fails at N = 21, holds at N = 22).
7. RC45-e O-floor: every O = 1..6 fails funding at its minimal
   ramp-admissible N at both depths, and deadness is monotone
   upward in N -- O >= 7 forced.
8. RC45-f FR3 faces: (4, 5) funds pre-ramp
   (124^4 = 236421376 > 90424352 = 41^4 2^5) but O_max^4(5) =
   2 < 4; (5, 6) funds pre-ramp (124^5 = 29316250624 >
   7414796864 = 41^5 2^6) but O_max^5(6) = 3 < 5.
9. SAT-b eternal-floor falsifier: at M = 3 the statement is FALSE
   -- O_max^3(11) = 6 < 7, the floor there is (9, 14) (L300) --
   so the M >= 4 clause is load-bearing, not vacuous.
10. Falsifier controls: (8, 11) fails ramp admissibility at both
    depths; N = 12 claimed alive fails; at N = 24 the witness
    O - 1 fails funding; the legality predicate rejects an ungated
    length-4 run at k = 4 and a length-5 run under the M = 4 cap
    (while accepting the latter in the cone).

Runtime: --quick and full both ~0.1 s (full extends the witness
table from N <= 40 to N <= 60). Exit 0 iff all checks pass.
"""

import sys
from functools import lru_cache

from tools import Checker, evidence_parser

arguments = evidence_parser(
    'Verify L532 (corridor saturation at depth 4): the exact ramp '
    'DP validated against L299, the cone-equality and monotonicity '
    'sweeps, the kill table, the twice-tight floor (7, 11) with '
    'exact margins, the ladder with the coinciding dead margins, '
    'openness above the floor with the constructive witness '
    'family, the O-floor, the FR3 face deaths, and the M = 3 '
    'falsifier.'
).parse_args()
checker = Checker()

WITNESS_CAP = 40 if arguments.quick else 60


@lru_cache(None)
def omax(m, cap):
    """Max ones over legal depth-cap words on offsets 1..m (cap
    None = the uncapped cone). DP: at each boundary offset place a
    0, or place an entry-gated run followed by a mandatory 0."""
    @lru_cache(None)
    def best_from(i):
        if i > m:
            return 0
        best = best_from(i + 1)                     # place a 0
        length = 1
        while (cap is None or length <= cap) and i + length - 1 <= m:
            if 3 * length <= 2 * i:                 # entry gate
                best = max(best, length + best_from(i + length + 1))
            length += 1
        return best
    return best_from(2)                             # offset 1 is even


def omax_n(n_steps, cap):
    return omax(n_steps - 1, cap)


def funds(odds, n_steps):
    """FR1(b) cell arithmetic, exact."""
    return 41 ** odds * 2 ** n_steps <= 124 ** odds


def min_funded_odds(n_steps):
    odds = 0
    while not funds(odds, n_steps):
        odds += 1
    return odds


def ceil_div(a, b):
    return -(-a // b)


# ----------------------------------------------------------------------
# 1.-2. DP validation, cone equality, monotonicity
# ----------------------------------------------------------------------

def dp_block():
    closed = lambda n: 1 if n == 3 else (3 * n - 6) // 4
    checker.check(
        'DP validation: the M = 3 column equals L299\'s proved '
        'closed form floor((3N - 6)/4) with the exceptional cell '
        'N = 3, at every N = 2..60',
        all(omax_n(n, 3) == closed(n) for n in range(2, 61)))

    cone_equal = all(
        len({omax_n(n, m_cap) for m_cap in range(4, 13)}
            | {omax_n(n, None)}) == 1
        for n in range(2, 13))
    first_split = next(n for n in range(2, 41)
                       if omax_n(n, 4) != omax_n(n, 5))
    monotone = all(omax_n(n, m_cap) <= omax_n(n, m_cap + 1)
                   for n in range(2, 41) for m_cap in range(3, 12))
    checker.check(
        'SAT-a cone equality: O_max^M(N) identical across M = 4..12 '
        'and the cone at every N <= 12 (no length-5 run fits below '
        'offset 12: 3*5 <= 2k forces k >= 8, end >= 12); the M = 4 '
        'and 5 columns first differ at N = 17 (m = 16); the cap is '
        'monotone nondecreasing in M (N <= 40)',
        cone_equal and first_split == 17 and monotone)


# ----------------------------------------------------------------------
# 3.-5. kill table, floor, ladder
# ----------------------------------------------------------------------

def corridor_block():
    ok_kill = all(not funds(o, n)
                  for n in range(2, 11)
                  for o in range(0, omax_n(n, None) + 1))
    checker.check(
        'RC45-a kill table: every cell with N <= 10 and O up to the '
        'CONE cap (hence up to O_max^M for every M) fails funding '
        '(41^O 2^N > 124^O exact, O = 0 included)',
        ok_kill)

    margin = 124 ** 7 - 41 ** 7 * 2 ** 11
    caps_11 = (omax_n(11, 4), omax_n(11, 5), omax_n(11, None))
    min_n7 = [next(n for n in range(2, 30) if omax_n(n, m_cap) >= 7)
              for m_cap in (4, 5)]
    checker.check(
        'RC45-b floor (7, 11), twice tight: funds with exact margin '
        '124^7 - 41^7 2^11 = 51909916686336; O_max^4(11) = '
        'O_max^5(11) = O_max^inf(11) = 7; deficit displays '
        '5*7 = 4*11 - 9 and 6*7 = 5*11 - 13; minimal ramp-admissible '
        'N for O = 7 is 11 at both depths',
        funds(7, 11) and margin == 51909916686336
        and caps_11 == (7, 7, 7)
        and 5 * 7 == 4 * 11 - 9 and 6 * 7 == 5 * 11 - 13
        and min_n7 == [11, 11])

    alive = {m_cap: {n for n in range(11, 18)
                     if min_funded_odds(n) <= omax_n(n, m_cap)}
             for m_cap in (4, 5)}
    dead_12 = 41 ** 7 * 2 ** 12 - 124 ** 7
    dead_13 = 41 ** 8 * 2 ** 13 - 124 ** 8
    caps_coincide = (omax_n(12, 4) == omax_n(12, 5) == 7
                     and omax_n(13, 4) == omax_n(13, 5) == 8)
    cone_dead = (omax_n(12, None) == 7 and min_funded_odds(12) == 8
                 and omax_n(13, None) == 8 and min_funded_odds(13) == 9)
    checker.check(
        'RC45-c ladder N = 11..17 at both depths: alive exactly '
        '{11, 14, 15, 16, 17}, dead exactly {12, 13}; caps at '
        'N = 12, 13 coincide (O = 7, 8) with dead margins '
        '346946836221952 and 9517440447225856; N = 12, 13 dead '
        'against the CONE caps (7 < 8, 8 < 9) -- at EVERY depth',
        alive[4] == alive[5] == {11, 14, 15, 16, 17}
        and caps_coincide
        and dead_12 == 346946836221952
        and dead_13 == 9517440447225856
        and cone_dead)


# ----------------------------------------------------------------------
# 6. open above the floor
# ----------------------------------------------------------------------

def family_word(m):
    """The constructive family: 0 1 0 1 1 0 then (1 1 1 1 0)*,
    truncated to m offsets."""
    head = [0, 1, 0, 1, 1, 0]
    word = list(head)
    while len(word) < m:
        word.extend([1, 1, 1, 1, 0])
    return word[:m]


def legal(word, cap):
    """Direct legality check of an interior parity word (offsets
    1..m): offset-1 even, run cap, entry gates."""
    if word and word[0] != 0:
        return False
    runs = []
    start = None
    for index, bit in enumerate(word, start=1):
        if bit and start is None:
            start = index
        if not bit and start is not None:
            runs.append((start, index - start))
            start = None
    if start is not None:
        runs.append((start, len(word) - start + 1))
    return all((cap is None or length <= cap) and 3 * length <= 2 * k
               for k, length in runs)


def openness_block():
    ok_witness = all(
        ceil_div(7 * n, 11) <= omax_n(n, 4)
        and ceil_div(7 * n, 11) <= omax_n(n, 5)
        and funds(ceil_div(7 * n, 11), n)
        for n in range(14, WITNESS_CAP + 1))
    ok_family = True
    for m in range(6, 60):
        word = family_word(m)
        t, r = (m - 6) // 5, (m - 6) % 5
        ok_family &= legal(word, 4) and sum(word) == 3 + 4 * t + r
        ok_family &= 5 * sum(word) >= 4 * m - 9
    ok_boundary = all(
        (11 * (4 * n - 13) >= 5 * (7 * n + 11)) == (n >= 22)
        for n in range(14, 61))
    checker.check(
        f'RC45-d open above the floor: witness O = ceil(7N/11) is '
        f'ramp-admissible at both depths and funds at every '
        f'N = 14..{WITNESS_CAP}; the family 0 1 0 1 1 0 (1 1 1 1 0)^* '
        f'is legal at M = 4 with exactly 3 + 4t + r ones (>= '
        f'(4m - 9)/5) at every m = 6..59; the all-N boundary '
        f'(4N - 13)/5 >= (7N + 11)/11 iff N >= 22 is two-sided',
        ok_witness and ok_family and ok_boundary)


# ----------------------------------------------------------------------
# 7.-9. O-floor, FR3 faces, the M = 3 falsifier
# ----------------------------------------------------------------------

def floor_and_faces_block():
    ok_ofloor = all(
        not funds(o, next(n for n in range(2, 30)
                          if omax_n(n, m_cap) >= o))
        for m_cap in (4, 5) for o in range(1, 7))
    checker.check(
        'RC45-e O-floor: every O = 1..6 fails funding at its minimal '
        'ramp-admissible N at both depths; deadness is monotone '
        'upward in N -- O >= 7 forced',
        ok_ofloor)

    checker.check(
        'RC45-f FR3 faces: (4, 5) funds pre-ramp (124^4 = 236421376 '
        '> 90424352 = 41^4 2^5) but O_max^4(5) = 2 < 4; (5, 6) funds '
        'pre-ramp (124^5 = 29316250624 > 7414796864 = 41^5 2^6) but '
        'O_max^5(6) = 3 < 5',
        124 ** 4 == 236421376 and 41 ** 4 * 2 ** 5 == 90424352
        and 124 ** 4 > 41 ** 4 * 2 ** 5 and omax_n(5, 4) == 2
        and 124 ** 5 == 29316250624 and 41 ** 5 * 2 ** 6 == 7414796864
        and 124 ** 5 > 41 ** 5 * 2 ** 6 and omax_n(6, 5) == 3)

    checker.check(
        'SAT-b eternal-floor falsifier: at M = 3 the saturation '
        'statement is FALSE -- O_max^3(11) = 6 < 7, the M = 3 floor '
        'is (9, 14) (L300) -- the M >= 4 clause is load-bearing',
        omax_n(11, 3) == 6 and not funds(6, 11)
        and min_funded_odds(14) == 9 and omax_n(14, 3) == 9)


# ----------------------------------------------------------------------
# 10. falsifier controls (named inputs, same predicates)
# ----------------------------------------------------------------------

def falsifier_block():
    witness_24 = ceil_div(7 * 24, 11)
    ungated = [0, 1, 0, 1, 1, 1, 1] + [0] * 5      # length-4 run at k = 4
    too_deep = [0] * 7 + [1] * 5                   # length-5 run at M = 4
    checker.check(
        'falsifier controls: (8, 11) fails ramp admissibility at '
        'both depths; N = 12 claimed alive fails; at N = 24 the '
        'witness O - 1 fails funding; the legality predicate rejects '
        'an ungated length-4 run at k = 4 and a length-5 run under '
        'the M = 4 cap (while accepting the latter in the cone)',
        not 8 <= omax_n(11, 4) and not 8 <= omax_n(11, 5)
        and not min_funded_odds(12) <= omax_n(12, 4)
        and not funds(witness_24 - 1, 24)
        and not legal(ungated, 4)
        and not legal(too_deep, 4) and legal(too_deep, None))


dp_block()
corridor_block()
openness_block()
floor_and_faces_block()
falsifier_block()
sys.exit(checker.finish())
