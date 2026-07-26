#!/usr/bin/env python3
"""Evidence for L297 (the excursion ledger).

What this checks
----------------
1.  Predecessor/forward round-trip and entry parity classes at both
    signs (preds(1, +1) letters all even; preds(1, -1) all odd).
2.  The census: every excursion of length l <= 12 and letter sum
    E <= 26 at both signs, by backward DFS from 1 with proper first
    edge. Counts are statement numerics and are asserted: 1,186 at
    c = +1, 1,033 at c = -1, all lengths 1..12 realized.
3.  EX0 regression: decomposition minimum == direct BFS minimum
    == 2r (c = +1) and == r (c = -1) for r <= 8.
4.  Corruption controls on the decomposition, BOTH directions of
    the lesson: corrupting X_+(3) to 5 (an undercut below the
    ride's 6) MUST break the equality -- and corrupting 9 -> 7
    (still above 2l) must NOT break it, because at c = +1 the pure
    ride dominates the decomposition min. THE LESSON KEPT LOUD:
    the first shallow corruption of this control HELD on its first
    run -- ride-domination IS all-ones optimality; only a
    corruption undercutting 2l can bind. Both facts are checks.
5.  Surplus floors: X_+(l) >= 2l with the exact surplus table
    {1:2, 2:1, 3:3, 4:2, 5:1, 6:1, 7:2, 8:2, 9:2, 10:2, 11:1,
    12:2} asserted; X_-(l) >= l + 2 (EX1) with surpluses
    X_-(l) - l = 2,5,7,8,9,10,11,11,11,13,13,13 asserted (the
    grow-vs-flat sign contrast of the statement).
6.  VF1 trivial-range boundary exact at l = 7 (4^l < 6*3^l iff
    l <= 6) and B_cert(1..12) = 1,3,5,7,9,11,14,16,18,20,22,24
    with B_cert(l) >= 2l - 1 everywhere.
7.  VF2 window dichotomy at the committed census: every
    B_cert(l) <= 26 (the windows are inside the census) and ALL
    TWELVE windows are branch-(i) EMPTY. Inflated-threshold
    control: t(7) scaled x32 must produce violations against
    m_obs(7) = 25 -- the window reader consumes real records.
    Branch (ii) is DEAD CODE at these bytes (all windows empty);
    a planted in-window violator control for branch (ii) lives on
    the window-extension row's driver, where branch (ii) first
    executes live.
8.  The consumed-premise legs: the all-ones margin recursion
    equals 3^r - 2^r for r <= 12; the letter-1 backward step from
    1 at c = -1 is the loop only; the -1 diagonal cell (E = r)
    holds EXACTLY ONE chain for r <= 8 while the +1 diagonal cell
    is EMPTY (same census code, the sensitivity pair); planted
    duplicate control on the uniqueness reader.
9.  Value-floor margin table: m_obs(1..12) = 5,3,17,11,7,9,25,33,
    43,57,39,105 asserted, with the exactness flags computed from
    the budget argument: exact for l <= 11, UPPER BOUND at l = 12
    (the flag the statement keeps deliberately).
10. [probe] The -1 tower mirror x_j = 2^j 3^(L-j) t + 1 replayed
    exactly (L <= 8, t in {2, 4, 6}) with the run-maximality
    boundary (continues iff 3 | t) and an off-tower control. DATA
    ONLY: the mirror stays unclaimed (L288's sign fence).

Exact integer and Fraction arithmetic only; no floats in any
verdict. Deterministic; exit 0 iff all checks pass.

Runtime: ~0.5 s. --quick and default full mode run the same checks
(the committed census is already fast); --quick is accepted for
harness uniformity.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2

arguments = evidence_parser('Verify L297: excursion census, EX0/EX1 '
                            'floors, VF2 window dichotomy, consumed '
                            'premise legs.').parse_args()
checker = Checker()

LMAX, BUDGET = 12, 26


# ---------------------------------------------------------- steps

def fwd(u, c):
    """One forward U_c step from odd u: (next_state, letter)."""
    x = 3 * u + c
    e = v2(x)
    return x >> e, e


def preds(x, c, emax):
    """Predecessors u of x under U_c with letter e <= emax.
    Valid letters sit in one parity class mod 2 (2^e x == c mod 3);
    multiples of 3 have no predecessors."""
    out = []
    if x % 3 == 0:
        return out
    e0 = None
    for e in (1, 2):
        if (pow(2, e, 3) * x - c) % 3 == 0:
            e0 = e
            break
    if e0 is None:
        return out
    e = e0
    while e <= emax:
        u = ((1 << e) * x - c) // 3
        if u >= 1:
            out.append((u, e))
        e += 2
    return out


# ------------------------------------------------- 1. round trip

ok = True
for c in (+1, -1):
    for x in range(1, 400, 2):
        for u, e in preds(x, c, 20):
            xx, ee = fwd(u, c)
            ok &= xx == x and ee == e
ok &= all(e % 2 == 0 for _, e in preds(1, +1, 12))
ok &= all(e % 2 == 1 for _, e in preds(1, -1, 12))
checker.check('round-trip + entry parity classes (both signs, x < 400)',
              ok)


# ---------------------------------------------------- 2. census

def excursion_census(c):
    """All excursions with length <= LMAX, letter sum <= BUDGET:
    (length, E, deep_state, word shallow-to-deep). Proper first
    edge (the loop edge 1 -> 1 excluded)."""
    recs = []

    def dfs(x, length, spent, word):
        if length >= LMAX:
            return
        for u, e in preds(x, c, BUDGET - spent):
            if x == 1 and u == 1:
                continue
            recs.append((length + 1, spent + e, u, word + (e,)))
            dfs(u, length + 1, spent + e, word + (e,))

    dfs(1, 0, 0, ())
    return recs


def per_length(recs):
    """X(l) = min E, m_obs(l) = min deep end, per realized length."""
    X, M = {}, {}
    for length, E, deep, _ in recs:
        if length not in X or E < X[length]:
            X[length] = E
        if length not in M or deep < M[length]:
            M[length] = deep
    return X, M


recs_plus = excursion_census(+1)
recs_minus = excursion_census(-1)
X_plus, m_plus = per_length(recs_plus)
X_minus, m_minus = per_length(recs_minus)

checker.check('census counts are the statement numerics '
              '(1,186 at +1; 1,033 at -1), all lengths 1..12 realized',
              len(recs_plus) == 1186 and len(recs_minus) == 1033
              and sorted(X_plus) == list(range(1, 13))
              and sorted(X_minus) == list(range(1, 13)))


# ------------------------------------------- 3. EX0 regression

def direct_B1(c, rmax, budget):
    """Direct backward BFS INCLUDING loop edges: per-depth min E."""
    best = {0: 0}
    frontier = [(1, 0, 0)]
    for _ in range(rmax):
        nxt = []
        for x, d, sp in frontier:
            for u, e in preds(x, c, budget - sp):
                nd, nsp = d + 1, sp + e
                if nd not in best or nsp < best[nd]:
                    best[nd] = nsp
                nxt.append((u, nd, nsp))
        frontier = nxt
    return best


def decomposition_B1(X, s, rmax):
    out = {}
    for r in range(0, rmax + 1):
        best = s * r
        for length, xe in X.items():
            if length <= r:
                best = min(best, xe + s * (r - length))
        out[r] = best
    return out


RMAX = 8
direct_plus = direct_B1(+1, RMAX, 2 * RMAX)
decomp_plus = decomposition_B1(X_plus, 2, RMAX)
checker.check('EX0 regression c = +1: direct == decomposition == 2r, '
              'r <= 8',
              all(direct_plus[r] == decomp_plus[r] == 2 * r
                  for r in range(0, RMAX + 1)))

direct_minus = direct_B1(-1, RMAX, RMAX + 4)
decomp_minus = decomposition_B1(X_minus, 1, RMAX)
checker.check('EX0 regression c = -1: direct == decomposition == r, '
              'r <= 8',
              all(direct_minus[r] == decomp_minus[r] == r
                  for r in range(0, RMAX + 1)))


# ------------------------------------- 4. corruption controls

X_undercut = dict(X_plus)
X_undercut[3] = 5  # below the ride's 6: must bind
decomp_bad = decomposition_B1(X_undercut, 2, RMAX)
checker.check('control: X_+(3) corrupted to 5 (undercut) BREAKS the '
              'decomposition equality at every r >= 3',
              decomp_bad[3] == 5 != direct_plus[3]
              and all(decomp_bad[r] < direct_plus[r]
                      for r in range(3, RMAX + 1)))

X_shallow = dict(X_plus)
X_shallow[3] = 7  # still above 2l = 6: must NOT bind
decomp_shallow = decomposition_B1(X_shallow, 2, RMAX)
checker.check('control lesson: the shallow corruption 9 -> 7 (above '
              '2l) does NOT bind -- ride-domination is the optimality',
              all(decomp_shallow[r] == direct_plus[r]
                  for r in range(0, RMAX + 1)))


# --------------------------------------------- 5. surplus floors

checker.check('X_+(l) >= 2l at every realized l, exact surpluses '
              '2,1,3,2,1,1,2,2,2,2,1,2',
              [X_plus[l] - 2 * l for l in range(1, 13)]
              == [2, 1, 3, 2, 1, 1, 2, 2, 2, 2, 1, 2])
checker.check('EX1: X_-(l) >= l + 2 at every realized l, surpluses '
              'X_-(l) - l = 2,5,7,8,9,10,11,11,11,13,13,13 (growing)',
              [X_minus[l] - l for l in range(1, 13)]
              == [2, 5, 7, 8, 9, 10, 11, 11, 11, 13, 13, 13])


# ------------------------------- 6. VF1 boundary + B_cert table

checker.check('VF1 trivial range boundary exact: 4^l < 6*3^l iff '
              'l <= 6',
              all((4 ** l < 6 * 3 ** l) == (l <= 6)
                  for l in range(1, 13)))


def b_cert(l):
    E = 0
    while (1 << (E + 2)) * 9 ** l < 40 ** l:
        E += 1
    return E  # max E with 2^(E+1) * 9^l < 40^l


B_CERT = [b_cert(l) for l in range(1, LMAX + 1)]
checker.check('B_cert(1..12) = 1,3,5,7,9,11,14,16,18,20,22,24 and '
              'B_cert(l) >= 2l - 1 everywhere',
              B_CERT == [1, 3, 5, 7, 9, 11, 14, 16, 18, 20, 22, 24]
              and all(B_CERT[l - 1] >= 2 * l - 1
                      for l in range(1, LMAX + 1)))


# ------------------------------------- 7. VF2 window dichotomy

def t_num_den(l):
    return 4 ** l, 2 * 3 ** l  # t(l) = 4^l / (2*3^l)


windows_ok = True
all_empty = True
for l in range(1, LMAX + 1):
    B = B_CERT[l - 1]
    windows_ok &= B <= BUDGET  # window inside the census
    window = [(E, deep) for (length, E, deep, _) in recs_plus
              if length == l and E <= B]
    if window:
        all_empty = False
checker.check('VF2 at the committed census: every window inside the '
              'budget and ALL TWELVE windows branch-(i) EMPTY',
              windows_ok and all_empty)

tn, td = t_num_den(7)
violations = [(E, deep) for (length, E, deep, _) in recs_plus
              if length == 7 and deep * td < 32 * tn]
checker.check('control: threshold inflated x32 at l = 7 produces '
              'violations against m_obs(7) = 25 (the reader consumes '
              'real records)',
              len(violations) > 0 and m_plus[7] == 25)


# ------------------------------------ 8. consumed-premise legs

def rho_of_word(word_deep_to_shallow):
    """Margin numerator: rho <- 3 rho + 2^(letters so far, deep side)."""
    rho, eacc = 0, 0
    for e in word_deep_to_shallow:
        rho = 3 * rho + (1 << eacc)
        eacc += e
    return rho


checker.check('all-ones margin recursion == 3^r - 2^r for r <= 12, '
              'and the letter-1 backward step from 1 at c = -1 is the '
              'loop only',
              all(rho_of_word((1,) * r) == 3 ** r - 2 ** r
                  for r in range(1, 13))
              and preds(1, -1, 1) == [(1, 1)])


def diagonal_cell_count(c, r):
    """Depth-r INTO-1 chains (rides allowed) with E == r."""
    count = 0
    stack = [(1, 0, 0)]
    while stack:
        x, d, sp = stack.pop()
        if d == r:
            count += sp == r
            continue
        for u, e in preds(x, c, r - sp):
            stack.append((u, d + 1, sp + e))
    return count


checker.check('the -1 diagonal cell holds EXACTLY ONE chain for '
              'r <= 8; the +1 diagonal cell is EMPTY (same code -- '
              'the sensitivity pair)',
              all(diagonal_cell_count(-1, r) == 1 for r in range(1, 9))
              and all(diagonal_cell_count(+1, r) == 0
                      for r in range(1, 9)))

cells = {r: ['1' * r] for r in range(1, 9)}
cells[5].append('2111')  # planted junk word
checker.check('control: a planted second diagonal word is flagged by '
              'the uniqueness reader',
              [r for r, ws in cells.items() if len(ws) != 1] == [5])


# --------------------------------------- 9. margin table + flags

M_OBS = [5, 3, 17, 11, 7, 9, 25, 33, 43, 57, 39, 105]
flags_expected = [True] * 11 + [False]  # exact for l <= 11, (<=) at 12
table_ok = True
margins = []
for l in range(1, 13):
    m = m_plus[l]
    table_ok &= m == M_OBS[l - 1]
    # exactness: a deep end u <= m - 2 forces
    # 2^E <= u (10/3)^l <= (m - 2) 10^l / 3^l; exact iff that
    # maximal E is <= BUDGET (the census would have seen it)
    e_max = 0
    while 2 ** (e_max + 1) * 3 ** l <= (m - 2) * 10 ** l:
        e_max += 1
    table_ok &= (e_max <= BUDGET) == flags_expected[l - 1]
    tn, td = t_num_den(l)
    margins.append(Fraction(m * td, tn))
# exact extremes: min at l = 6 (6561/2048 ~ 3.20), max at l = 3
# (459/32 ~ 14.34) -- the exact fractions of the statement
table_ok &= min(margins) == Fraction(6561, 2048)
table_ok &= max(margins) == Fraction(459, 32)
checker.check('m_obs(1..12) = 5,3,17,11,7,9,25,33,43,57,39,105; '
              'exact in-window for l <= 11, UPPER BOUND at l = 12 '
              '(the deliberate flag); margin extremes exactly '
              '6561/2048 (l = 6) and 459/32 (l = 3)',
              table_ok)


# --------------------------------------- 10. [probe] -1 mirror

probe_ok = True
for L in range(1, 9):
    for t in (2, 4, 6):
        xs = [2 ** j * 3 ** (L - j) * t + 1 for j in range(L + 1)]
        for j in range(L):
            nxt, e = fwd(xs[j + 1], -1)
            probe_ok &= nxt == xs[j] and e == 1
        deep = xs[L]
        # run continues below the deep end iff 3 | t
        probe_ok &= ((2 * deep + 1) % 3 == 0) == (t % 3 == 0)
x = 13  # off-tower: 13 == 1 mod 3 but 13 == 4 mod 9
u1 = (2 * x + 1) // 3
probe_ok &= (2 * x + 1) % 3 == 0 and (2 * u1 + 1) % 3 != 0
checker.check('[probe] -1 tower mirror x_j = 2^j 3^(L-j) t + 1 exact '
              '(L <= 8) + maximality boundary + off-tower control -- '
              'DATA ONLY, the mirror stays unclaimed', probe_ok)

sys.exit(checker.finish())
