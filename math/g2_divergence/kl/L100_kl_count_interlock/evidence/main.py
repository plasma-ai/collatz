"""Machine evidence for L100 (KL-Count interlock).

Re-verifies, in exact integer arithmetic:

  1. Exactness facts behind Lemma GT: 2^4 = 16 (so 16^(1/4) = 2, the
     window-1 constant (1/4) 16^(1/4) = 1/2 < 1 and window-2 constant
     (1/2)(1/16)^(1/4) = 1/4 are exact), and the self-witness bound
     2 C1 <= 15 s at C1 = 4, s = 1.
  2. Cycle-witness ratio certificates: F-track 15m + 13 <= 80m (all
     m in range); G-track m = 1 instance (s~(g(4)) = 12 <= 16) and,
     for m >= 2, both the exact form g(3m + 1) + 8 <= 16 g(m) and
     the displacement bracket 15m + 41 <= 16(5m - 4).
  3. Witness facts on both known cycles of S_W: w = 20 above {5, 10}
     and w = 4 above {1, 2} -- off-cycle, unit-label, one T-step
     above the cycle; cycle minima are odd; 3m + 1 = 1 mod 3.
  4. Theorem' certificates: 3m + eps + 2 <= 16m, both signs, all m
     in range.
  5. KL-Count floors against BFS ancestry counts of S_W at roots 4,
     20 (off-cycle) and 1, 5 (on-cycle, one per track): the
     (1/4, 1/4) floor in the cleared form (4 cnt)^4 s(u) >= x and
     the subsumed (9/40, 1/4) floor as (4 cnt)^40 s(u)^9 >= x^9.

Deterministic; no randomness, no floats. Runtime: well under a second
in quick mode (m-range and BFS cap 10^3), about a second in full mode
(m-range 10^4, BFS cap 10^5).
"""

import sys

from tools import Checker, evidence_parser

arguments = evidence_parser('Verify L100: KL-Count interlock certificates.').parse_args()
checker = Checker()

M_RANGE = 10**3 if arguments.quick else 10**4
X_FLOOR = 10**3 if arguments.quick else 10**5


# --- the witness S_W (as on L99) ---------------------------------------

def t0(n):
    """Genuine shortcut map on Z+."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def g(n):
    """Order isomorphism Z+ -> G: n = 4q + r (r in 1..4) -> 5q + r."""
    q, r0 = divmod(n - 1, 4)
    return 5 * q + r0 + 1


def g_inv(x):
    """Inverse of g on G."""
    q, r0 = divmod(x - 1, 5)
    return 4 * q + r0 + 1


def index_of(x):
    if x % 5 == 0:
        return 'F', x // 5
    return 'G', g_inv(x)


def t_w(x):
    track, n = index_of(x)
    return 5 * t0(n) if track == 'F' else g(t0(n))


def label1(x):
    return index_of(x)[1] % 3


def e_w(x):
    track, n = index_of(x)
    return 10 * n if track == 'F' else g(2 * n)


def o_enabled(x):
    return index_of(x)[1] % 3 == 2


def o_w(x):
    track, n = index_of(x)
    m = (2 * n - 1) // 3
    return 5 * m if track == 'F' else g(m)


# --- 1. exactness facts -------------------------------------------------

checker.check('1. 2^4 = 16: window constants (1/4)*16^(1/4) = 1/2 and '
              '(1/2)*(1/16)^(1/4) = 1/4 are exact', 2**4 == 16)
checker.check('1. self-witness bound 2 C1 <= 15 s at C1 = 4, s = 1', 2 * 4 <= 15)

# --- 2. cycle-witness ratio certificates --------------------------------

checker.check(f'2. F-track: 15m + 13 <= 80m for all m in [1, {M_RANGE}]',
              all(15 * m + 13 <= 80 * m for m in range(1, M_RANGE + 1)))
checker.check('2. G-track m = 1: s~(g(4)) = g(4) + 8 = 12 <= 16 * g(1) = 16',
              g(4) + 8 == 12 and 12 <= 16 * g(1))
checker.check(f'2. G-track exact: g(3m + 1) + 8 <= 16 g(m) for m in [2, {M_RANGE}]',
              all(g(3 * m + 1) + 8 <= 16 * g(m) for m in range(2, M_RANGE + 1)))
checker.check(f'2. G-track bracket: 15m + 41 <= 16(5m - 4) for m in [2, {M_RANGE}]',
              all(15 * m + 41 <= 16 * (5 * m - 4) for m in range(2, M_RANGE + 1)))

# --- 3. witness facts on the known cycles -------------------------------

checker.check('3. F-cycle {5, 10}: minimum index m = 1 odd; witness 5(3m+1) = 20 '
              'off-cycle, unit label, T(20) = 10 on cycle',
              t_w(5) == 10 and t_w(10) == 5 and 20 not in (5, 10)
              and label1(20) == 1 and t_w(20) == 10)
checker.check('3. G-cycle {1, 2}: minimum index m = 1 odd; witness g(4) = 4 '
              'off-cycle, unit label, T(4) = 2 on cycle',
              t_w(1) == 2 and t_w(2) == 1 and 4 not in (1, 2)
              and label1(4) == 1 and t_w(4) == 2)
checker.check(f'3. 3m + 1 = 1 mod 3 for all m in [1, {M_RANGE}] (unit index)',
              all((3 * m + 1) % 3 == 1 for m in range(1, M_RANGE + 1)))

# --- 4. Theorem\' certificates ------------------------------------------

checker.check(f'4. genuine T: 3m + 1 + 2 <= 16m for m in [1, {M_RANGE}]',
              all(3 * m + 3 <= 16 * m for m in range(1, M_RANGE + 1)))
checker.check(f'4. T_minus: 3m - 1 + 2 <= 16m for m in [1, {M_RANGE}]',
              all(3 * m + 1 <= 16 * m for m in range(1, M_RANGE + 1)))

# --- 5. KL-Count floors against BFS ancestry counts ---------------------

def ancestry_count(root, x_max, explore_cap):
    """#(Anc(root) below x_max), backward BFS via E/O up to explore_cap."""
    seen = {root}
    frontier = [root]
    while frontier:
        nxt = []
        for x in frontier:
            children = [e_w(x)] + ([o_w(x)] if o_enabled(x) else [])
            for child in children:
                if child <= explore_cap and child not in seen:
                    seen.add(child)
                    nxt.append(child)
        frontier = nxt
    return sum(1 for z in seen if z <= x_max)


for root in (4, 20, 1, 5):
    cnt = ancestry_count(root, X_FLOOR, 4 * X_FLOOR)
    checker.check(f'5. root {root}: KL-Count(1/4, 1/4) at x = {X_FLOOR}: '
                  f'(4*{cnt})^4 * {root} >= {X_FLOOR}',
                  (4 * cnt)**4 * root >= X_FLOOR)
    checker.check(f'5. root {root}: KL-Count(9/40, 1/4) at x = {X_FLOOR}: '
                  f'(4*{cnt})^40 * {root}^9 >= {X_FLOOR}^9',
                  (4 * cnt)**40 * root**9 >= X_FLOOR**9)

sys.exit(checker.finish())
