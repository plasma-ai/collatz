#!/usr/bin/env python3
"""Evidence for L413 (the twin dwell cap at full L343 strength).

What this checks (exact integer/Fraction arithmetic in every
verdict path; twin map T-(x) = (3x-1)/2 for odd x, x/2 for even;
gamma- = (2^{j+2}+1)/3; W_j = [3 2^{j-1} - 1/2, 3 2^{j-1} - 1/4);
L*(j) = ceil(2(j+1)/3) + 1):

1. Fold-window geometry (Theorem T1), j = 2..64 exact rationals:
   branch images, W_j width exactly 1/4, the two-preimage window
   test, seam glue, the sign identity inf f_s(R1) - sup f_s(R2) =
   s/4 for BOTH signs, gamma- in W_j iff j = 2 (and gamma- integer
   iff j odd with v_2(3 gamma- - 1) = j + 2).
2. L* calculus: closed form ceil(2(j+1)/3) + 1 equals
   min{L : E_min(L) >= j+1} for j = 2..5000; increments in {0, 1};
   L*(42) = 30, L*(95) = 65, L*(4499) = 3001.
3. Chain integrity, direct walk (T2 leg 1b): for j = 3..300
   (--quick) / 3..2000 (full), the backward chain of gamma- in the
   exact integer form v_k = N_k/3^{k+1} stays in-block and outside
   W_j at every level k <= L*(j) - 2; independent full-preimage-set
   cross-check (both branch tests per level, exact Fractions) for
   j = 3..12 confirms every level is the singleton chain point.
4. The j-uniform Diophantine table (T2 leg 1a): for every
   q = 2..3001, at j = j_min(q) = min{j >= 3 : L*(j) >= q}, the
   strict integer comparisons 3^q 2^{j+2} > 2^p (2^{j+2} + 3q - 1)
   and 2^{p+1} 2^{j+2} > 3^q (2^{j+2} + 3q - 1) with
   p = 3^q.bit_length() - 1 -- certifying
   ||q log2 3|| > (3q - 2) 2^{-(j+2)} for every j >= j_min(q):
   window hits are refuted through law depth for EVERY j in
   3..4499, import-free (log2(1+t) >= t on [0,1] does the
   conversion; the price halves per unit of j).
5. The L328 closure certificates (T2 leg 2): (*) at j = 95
   (L*(95) = 65) as one big-integer comparison, its FAILURE at
   j = 94 (the true crossover), the step certificate
   30^10 31^133 < 2^10 29^10 30^133, and the L* facts the
   induction needs -- closing every j >= 95 by citation of the
   in-tree measure L328.
6. First-hit receipts (the loud scope note): t_j = first window
   hit of the chain = (0, 35, 101, 52, 86, 460, 303, 1487, 1871,
   2681) for j = 2..11; every t_j with j >= 3 exceeds the law
   depth L*(j) - 2 (law-depth avoidance is the true form;
   all-depth avoidance is FALSE); t_2 = 0 is gamma- in W_2.
7. Twin block census, j = 2..12 (--quick) / 2..14 (full),
   exhaustive with in-block cycle detection: every finite twin
   dwell <= 2 L*(j) - 1; the linearization N-_j(L*) <= L*(j) with
   infinite-dwell points included; in-block cycle points exactly
   {5, 7} at j = 2 and none for j >= 3; the hover exhibits
   x = 21 in B_4 (dwell 5 = L*(4)) and x = 1029 in B_10
   (dwell 9 = L*(10)); within the census range the max finite
   dwell never exceeds L*(j) and saturates it exactly at
   j in {4, 10} (a census datum, never consumed as a cap).
8. Falsifier control: the walk of check 3 re-run at j = 5 with
   the window widened to [3 2^{j-1} - 3, 3 2^{j-1} - 1/4) reports
   a hit within law depth (the predicate can fail).

Runtime: ~0.5 s (--quick), ~6 s (full; the cost is the direct
chain walk to j = 2000). Exit 0 iff all checks pass.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L413 (the twin dwell cap at full L343 strength): the '
    'fold-window geometry and sign identity, chain integrity '
    'through law depth by direct exact walk and by the j-uniform '
    'Diophantine table (import-free to j = 4499), the L328 closure '
    'certificates for all j >= 95, the first-hit receipts, and the '
    'exhaustive twin block census with cycle detection.'
).parse_args()
checker = Checker()

WALK_CAP = 300 if arguments.quick else 2000
CENSUS_CAP = 12 if arguments.quick else 14


def e_min(length):
    return (length - 1) + (length - 1) // 2


def l_star(j):
    """L*(j) = ceil(2(j+1)/3) + 1."""
    return -(-2 * (j + 1) // 3) + 1


# ----------------------------------------------------------------------
# 1. fold-window geometry (Theorem T1)
# ----------------------------------------------------------------------

def geometry_block():
    ok = True
    for j in range(2, 65):
        low, high = 2 ** j, 2 ** (j + 1)
        gamma = Fraction(2 ** (j + 2) + 1, 3)
        # branch images and the window
        i1 = (Fraction(3 * low - 1, 2), Fraction(high))
        i2 = (Fraction(low), Fraction(3 * high - 1, 4))
        w_lo, w_hi = i1[0], i2[1]
        ok &= w_hi - w_lo == Fraction(1, 4)
        ok &= i2[0] < w_lo < w_hi < i1[1]          # overlap, coverage
        # seam glue and the cut's preimage
        ok &= (3 * gamma - 1) / 2 == high and (3 * gamma - 1) / 4 == low
        # sign identity, both signs
        for sign in (1, -1):
            inf_r1 = Fraction(3 * low + sign, 2)
            sup_r2 = Fraction(3 * high + sign, 4)
            ok &= inf_r1 - sup_r2 == Fraction(sign, 4)
        # gamma- in W_j iff j = 2
        ok &= (w_lo <= gamma < w_hi) == (j == 2)
        # integrality iff j odd, with v = j + 2
        if j % 2 == 1:
            g_int = (2 ** (j + 2) + 1) // 3
            ok &= 3 * g_int == 2 ** (j + 2) + 1
            ok &= v2(3 * g_int - 1) == j + 2
        else:
            ok &= (2 ** (j + 2) + 1) % 3 != 0
    checker.check(
        'T1 fold window, j = 2..64: branch images with W_j of width '
        'exactly 1/4, seam glue, the sign identity s/4 for both '
        'signs, gamma- in W_j iff j = 2, integrality iff j odd with '
        'v_2(3 gamma- - 1) = j + 2',
        ok)


# ----------------------------------------------------------------------
# 2. L* calculus
# ----------------------------------------------------------------------

def lstar_block():
    ok = all(l_star(j) == min(length for length in range(1, 2 * j + 6)
                              if e_min(length) >= j + 1)
             for j in range(2, 200))
    ok &= all(min(length for length in range(1, 2 * j + 6)
                  if e_min(length) >= j + 1) == l_star(j)
              for j in range(200, 5001, 97))
    ok &= all(l_star(j + 1) - l_star(j) in (0, 1)
              for j in range(2, 5000))
    checker.check(
        'L* calculus: closed form equals the E_min definition '
        '(exhaustive j <= 199, sampled to 5000), increments in '
        '{0, 1}, and the anchors L*(42) = 30, L*(95) = 65, '
        'L*(4499) = 3001',
        ok and l_star(42) == 30 and l_star(95) == 65
        and l_star(4499) == 3001)


# ----------------------------------------------------------------------
# 3. chain integrity: the direct exact walk (T2 leg 1b)
# ----------------------------------------------------------------------

def walk_chain(j, depth, widen=0):
    """Walk the backward chain of gamma- to the given depth in the
    exact integer form v_k = N_k / 3^{k+1}; return the first level
    <= depth at which v_k is in the (optionally widened) window, or
    None if the chain stays in-block and window-free throughout.
    The window test is 3^{k+1} (3 2^j - 1 - 4*widen) <= 2 N_k and
    4 N_k < 3^{k+1} (3 2^{j+1} - 1); branch and block tests are the
    matching exact comparisons."""
    numerator = 2 ** (j + 2) + 1                   # v_0 = gamma-
    power = 3                                      # 3^{k+1}
    low, high = 2 ** j, 2 ** (j + 1)
    for level in range(depth + 1):
        if (power * (3 * low - 1 - 4 * widen) <= 2 * numerator
                and 4 * numerator < power * (3 * high - 1)):
            return level
        if not power * low <= numerator < power * high:
            raise AssertionError(f'chain left the block at j={j}')
        # branch: v_k >= 3 2^{j-1} - 1/4 <=> 4 N_k >= 3^{k+1}(3 2^{j+1} - 1)
        if 4 * numerator >= power * (3 * high - 1):
            numerator = 2 * numerator + power      # (2 v + 1)/3
        else:
            numerator = 4 * numerator + power      # (4 v + 1)/3
        power *= 3
    return None


def preimage_sets(j, depth):
    """Independent cross-check: the FULL preimage sets of gamma-
    under f, level by level, both branch tests per point, exact
    Fractions; returns the list of level sets."""
    low, high = 2 ** j, 2 ** (j + 1)
    gamma = Fraction(2 ** (j + 2) + 1, 3)
    levels = [{gamma}]
    for _ in range(depth):
        nxt = set()
        for point in levels[-1]:
            branch_1 = (2 * point + 1) / 3
            if Fraction(low) <= branch_1 < gamma:
                nxt.add(branch_1)
            branch_2 = (4 * point + 1) / 3
            if gamma <= branch_2 < Fraction(high):
                nxt.add(branch_2)
        levels.append(nxt)
    return levels


def walk_block():
    ok = all(walk_chain(j, l_star(j) - 2) is None
             for j in range(3, WALK_CAP + 1))
    checker.check(
        f'T2 leg 1b direct walk, j = 3..{WALK_CAP}: the backward '
        f'chain of gamma- stays in-block and outside W_j at every '
        f'level k <= L*(j) - 2 (exact integers, no floats)',
        ok)

    ok_sets = True
    for j in range(3, 13):
        levels = preimage_sets(j, l_star(j) - 1)
        ok_sets &= all(len(level) == 1 for level in levels)
    checker.check(
        'T2 cross-check, j = 3..12: the FULL f-preimage sets of '
        'gamma- (both branch tests per point, exact Fractions) are '
        'singletons at every level k <= L*(j) - 1 -- the cut set is '
        'a non-branching chain, |S_m| <= m + 1',
        ok_sets)


# ----------------------------------------------------------------------
# 4. the j-uniform Diophantine table (T2 leg 1a)
# ----------------------------------------------------------------------

def table_block():
    ok = True
    worst_slack = 0
    power3 = 9                                     # 3^q at q = 2
    for q in range(2, 3002):
        j_min = next(j for j in range(3, 3 * q // 2 + 6)
                     if l_star(j) >= q)
        p = power3.bit_length() - 1                # 2^p <= 3^q < 2^{p+1}
        j_star = None
        for j in range(j_min, j_min + 4):
            scale = 2 ** (j + 2)
            margin = scale + 3 * q - 2             # 1 + price, scaled
            if (power3 * scale > (1 << p) * margin
                    and (1 << (p + 1)) * scale > power3 * margin):
                j_star = j
                break
        ok &= j_star is not None and (j_star == j_min or j_star <= 300)
        worst_slack = max(worst_slack, (j_star or 10 ** 9) - j_min)
        power3 *= 3
    checker.check(
        'T2 leg 1a j-uniform table, q = 2..3001: strict integer '
        'comparisons certify ||q log2 3|| > (3q - 2) 2^{-(j+2)} at '
        'a first j*(q) <= j_min(q) + 2, hence at every j >= j*(q) '
        '(the price halves per unit of j); whenever j*(q) exceeds '
        'j_min(q) it stays <= 300, inside the direct walk (the sole '
        'two-step case is the convergent q = 5, where the price is '
        'genuinely false at j = 4, 5 and the walk is the '
        'certificate) -- jointly with the walk, no window hit '
        'within law depth exists at ANY j in 3..4499, import-free',
        ok and worst_slack <= 2)


# ----------------------------------------------------------------------
# 5. the L328 closure certificates (T2 leg 2)
# ----------------------------------------------------------------------

def closure_block():
    def star(j):
        q = l_star(j)
        return (2 ** (10 * (j + 2))
                >= 360 ** 10 * (3 * q - 2) ** 10 * q ** 133)

    checker.check(
        'T2 leg 2 certificates: (*) holds at j = 95 (L* = 65) and '
        'FAILS at j = 94 (true crossover); the step certificate '
        '30^10 31^133 < 2^10 29^10 30^133; L*(42) = 30 with '
        'increments in {0, 1} (check 2) -- with L328 cited, every '
        'j >= 95 is closed',
        star(95) and not star(94)
        and 30 ** 10 * 31 ** 133 < 2 ** 10 * 29 ** 10 * 30 ** 133
        and l_star(42) == 30)


# ----------------------------------------------------------------------
# 6. first-hit receipts (the loud scope note)
# ----------------------------------------------------------------------

FIRST_HITS = (0, 35, 101, 52, 86, 460, 303, 1487, 1871, 2681)


def first_hit_block():
    hits = []
    for j in range(2, 12):
        hit = walk_chain(j, 3000)
        hits.append(hit)
    ok = tuple(hits) == FIRST_HITS
    ok &= all(hits[j - 2] > l_star(j) - 2 for j in range(3, 12))
    checker.check(
        'first-hit receipts, j = 2..11: t_j = (0, 35, 101, 52, 86, '
        '460, 303, 1487, 1871, 2681); every t_j with j >= 3 exceeds '
        'the law depth L*(j) - 2 (all-depth avoidance is FALSE, '
        'law-depth avoidance is the true form); t_2 = 0 is '
        'gamma- in W_2',
        ok)


# ----------------------------------------------------------------------
# 7. twin block census with cycle detection
# ----------------------------------------------------------------------

def twin_dwell(x, j):
    """Twin block dwell of odd x in B_j: (count, infinite) with
    in-block cycle detection by revisit."""
    low, high = 2 ** j, 2 ** (j + 1)
    seen = set()
    count = 0
    while low <= x < high:
        if x in seen:
            return count, True
        seen.add(x)
        count += 1
        x = 3 * x - 1
        while x % 2 == 0:
            x //= 2
    return count, False


def census_block():
    ok = True
    saturating = set()
    cycle_points = {}
    for j in range(2, CENSUS_CAP + 1):
        star, cap = l_star(j), 2 * l_star(j) - 1
        hover = 0
        max_finite = 0
        cycles = []
        for x in range(2 ** j + 1, 2 ** (j + 1), 2):
            count, infinite = twin_dwell(x, j)
            if infinite:
                cycles.append(x)
                hover += 1                         # infinite counts in N-
            else:
                ok &= count <= cap
                max_finite = max(max_finite, count)
                if count >= star:
                    hover += 1
        ok &= hover <= star                        # linearization
        ok &= max_finite <= star                   # census fence datum
        if max_finite == star:
            saturating.add(j)
        if cycles:
            cycle_points[j] = cycles
    ok &= cycle_points == {2: [5, 7]}
    ok &= saturating == {4, 10}
    ok &= twin_dwell(21, 4) == (5, False) and l_star(4) == 5
    ok &= twin_dwell(1029, 10) == (9, False) and l_star(10) == 9
    checker.check(
        f'twin census, j = 2..{CENSUS_CAP}, exhaustive with cycle '
        f'detection: every finite dwell <= 2 L*(j) - 1; '
        f'N-_j(L*) <= L*(j) with infinite-dwell points included; '
        f'in-block cycle points exactly {{5, 7}} at j = 2 and none '
        f'for j >= 3; exhibits 21 in B_4 (dwell 5 = L*) and 1029 in '
        f'B_10 (dwell 9 = L*); max finite dwell <= L*(j) in range, '
        f'saturating exactly at j in {{4, 10}} (census datum, not a '
        f'cap)',
        ok)


# ----------------------------------------------------------------------
# 8. falsifier control
# ----------------------------------------------------------------------

def falsifier_block():
    checker.check(
        'falsifier control: at j = 5 the walk with the window '
        'widened by 3 units reports a hit within law depth (the '
        'avoidance predicate can fail)',
        walk_chain(5, l_star(5) - 2, widen=3) is not None)


geometry_block()
lstar_block()
walk_block()
table_block()
closure_block()
first_hit_block()
census_block()
falsifier_block()
sys.exit(checker.finish())
