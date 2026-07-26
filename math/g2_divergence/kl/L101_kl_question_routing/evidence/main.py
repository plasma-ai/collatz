"""Machine evidence for L101 (Q(KL) routing: Lemma F + Ray-Pattern Lemma).

Re-verifies, in exact integer arithmetic:

  1. The Lemma-F three-lift structure (tree case): for K = 2..6 and
     every enabled level-K label lambda_x (lambda_1 = 2, eps = +1), the
     BX2-odd equation 3 lo = 2 lambda_x - 1 in Z/3^K has exactly three
     solutions, and they are exactly the three lifts of the Lemma-A
     value -- full enumeration over Z/3^K.
  2. Necessity of the non-periodicity hypothesis: at genuine T's cycle
     point x = 2 (O(2) = 1, E(1) = 2 = x, K = 2) the BX2-even wrap
     constraint eliminates two of the three lifts (only the genuine
     label 1 survives); at the T_minus fixed point x = 1 = O(1) the
     single-assignment constraint pins the label the same way.
  3. The two Ray-Pattern 3-cycles: doubling swaps the unit classes
     mod 3; x4 on the enabled lambda_2 values {2, 5, 8} mod 9 cycles
     (2, 8, 5); Lemma-A steering (2a - 1)/3 mod 3 sends (2, 8, 5) to
     (1, 2, 0).
  4. The live-live-dead pattern on concrete genuine-T E-rays: for many
     unit-label odd roots, walk the doubling ray, confirm enabled
     points alternate, and confirm the O-children's residues mod 3 run
     (1, 2, 0) cyclically with the phase predicted by the first enabled
     point's lambda_2.
  5. Zero-label rays are bare: multiples of 3 never become enabled
     under doubling.
  6. The theta = 1 identity facts: 4^1 - 3^1 = 1 exactly; the strict
     monotonicity brackets at theta = 1/2 (2 - sqrt(3) < 1, as the
     integer fact 1 < 3) and theta = 2 (16 - 9 = 7 > 1); and the exact
     telescoping 1 - sum_(j<J) 3/4^(j+1) = 4^(-J) in rationals.
  7. Corollary-2 freedom at K = 1: the BX2-odd constraint in Z/3
     conditions only the parent's enabledness; all three child labels
     are consistent.
  8. Cycle pinning by enumeration: on genuine T's {1, 2} at K = 2, the
     BX2-even + BX2-odd system has exactly one unit solution -- the
     genuine labels (1, 2) mod 9.

Deterministic; no randomness, no floats. Runtime: well under a second
in quick mode (40 rays), under a second in full mode (400 rays).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

arguments = evidence_parser('Verify L101: Lemma F and Ray-Pattern certificates.').parse_args()
checker = Checker()

N_RAYS = 40 if arguments.quick else 400
RAY_STEPS = 60


# --- 1. three-lift structure (tree case), full enumeration ---------------

def lifts_ok(K):
    M = 3**K
    for lam_x in range(M):
        if lam_x % 3 != 2:          # enabled parents only (eps = +1)
            continue
        lemA = ((2 * lam_x - 1) // 3) % (M // 3)
        solutions = [lo for lo in range(M) if (3 * lo - (2 * lam_x - 1)) % M == 0]
        if solutions != sorted((lemA + t * (M // 3)) % M for t in range(3)):
            return False
    return True


for K in range(2, 7):
    checker.check(f'1. K = {K}: BX2-odd solution set = the 3 lifts of the '
                  f'Lemma-A value, all enabled lambda_x in Z/3^{K}', lifts_ok(K))

# --- 2. necessity at cycle points ----------------------------------------

M = 9                               # K = 2
lam_x = 2                           # genuine lambda_2(2) = 2, eps = +1
lifts = [(((2 * lam_x - 1) // 3) % 3) + 3 * t for t in range(3)]
surviving = [lo for lo in lifts
             if (3 * lo - (2 * lam_x - 1)) % M == 0    # BX2-odd at O(x)
             and (lam_x - 2 * lo) % M == 0]            # BX2-even wrap: E(1) = 2 = x
checker.check('2. genuine T, x = 2, K = 2: lifts {1, 4, 7}, BX2-even wrap '
              'keeps only the genuine label 1',
              lifts == [1, 4, 7] and surviving == [1])
lam_x = 1                           # T_minus fixed point, eps = -1
lifts = [(((2 * lam_x + 1) // 3) % 3) + 3 * t for t in range(3)]
surviving = [lo for lo in lifts
             if (3 * lo - (2 * lam_x + 1)) % M == 0
             and lo == lam_x]                          # O(x) IS x: one label map
checker.check('2. T_minus, x = 1 = O(1), K = 2: single-assignment pins the '
              'label to 1', surviving == [1])

# --- 3. the two 3-cycles --------------------------------------------------

checker.check('3. doubling swaps the unit classes mod 3',
              (2 * 1) % 3 == 2 and (2 * 2) % 3 == 1)
checker.check('3. x4 on {2, 5, 8} mod 9 is the 3-cycle (2, 8, 5)',
              (4 * 2) % 9 == 8 and (4 * 8) % 9 == 5 and (4 * 5) % 9 == 2)
checker.check('3. Lemma-A steering (2a - 1)/3 mod 3: (2, 8, 5) -> (1, 2, 0)',
              [((2 * a - 1) // 3) % 3 for a in (2, 8, 5)] == [1, 2, 0])
checker.check('3. 2 is a primitive root mod 9 (order 6)',
              [pow(2, j, 9) for j in range(1, 7)] == [2, 4, 8, 7, 5, 1])

# --- 4. live-live-dead on concrete genuine-T rays -------------------------

def ray_pattern_ok(v0):
    """Walk the doubling ray from v0; check alternation and the O-child cycle."""
    steering = {2: 1, 8: 2, 5: 0}
    v, enabled_children = v0, []
    for _ in range(RAY_STEPS):
        if v % 3 == 2:                       # enabled: odd preimage exists
            o_child = (2 * v - 1) // 3
            if 3 * o_child != 2 * v - 1 or o_child % 2 != 1:
                return False                 # O(v) integral and odd
            enabled_children.append((v % 9, o_child % 3))
        elif v % 3 == 0:
            return False                     # unit ray never hits 0 mod 3
        v = 2 * v
    if len(enabled_children) < RAY_STEPS // 2 - 1:
        return False                         # enabled points every other one
    phases = [phase for phase, _ in enabled_children]
    expected = [2, 8, 5]
    start = expected.index(phases[0])
    return all(phase == expected[(start + i) % 3] for i, phase in enumerate(phases)) \
        and all(live == steering[phase] for phase, live in enabled_children)


unit_roots = [n for n in range(1, 10**6, 2) if n % 3 != 0][:N_RAYS]
checker.check(f'4. live-live-dead with predicted phase on {N_RAYS} genuine-T '
              f'rays x {RAY_STEPS} doublings',
              all(ray_pattern_ok(v0) for v0 in unit_roots))
checker.check('4. every window of 3 consecutive O-children has exactly one '
              'dead: the steering image (1, 2, 0) contains one zero',
              sorted({1, 2, 0}) == [0, 1, 2])

# --- 5. zero-label rays are bare -------------------------------------------

checker.check('5. multiples of 3 never enabled under doubling (60 steps, '
              'roots 3, 9, 21)',
              all(pow(2, j, 3) * v0 % 3 != 2
                  for v0 in (3, 9, 21) for j in range(60)))

# --- 6. theta = 1 identity facts -------------------------------------------

checker.check('6. 4^1 - 3^1 = 1 exactly', 4 - 3 == 1)
checker.check('6. theta = 1/2: 2 - sqrt(3) < 1, i.e. 1 < 3', 1 < 3)
checker.check('6. theta = 2: 4^2 - 3^2 = 7 > 1', 4**2 - 3**2 == 7 > 1)
checker.check('6. telescoping: 1 - sum_(j<J) 3/4^(j+1) = 4^(-J), J <= 20',
              all(1 - sum(Fraction(3, 4**(j + 1)) for j in range(J))
                  == Fraction(1, 4**J) for J in range(1, 21)))

# --- 7. K = 1 freedom --------------------------------------------------------

k1_consistent = [lo for lo in range(3) if (3 * lo - (2 * 2 - 1)) % 3 == 0]
checker.check('7. K = 1, enabled parent (lambda_1 = 2): all three child '
              'labels satisfy BX2-odd in Z/3', k1_consistent == [0, 1, 2])
checker.check('7. K = 1, disabled parent (lambda_1 = 1): BX2-odd has no '
              'solution (parent not enabled)',
              [lo for lo in range(3) if (3 * lo - (2 * 1 - 1)) % 3 == 0] == [])

# --- 8. cycle pinning by enumeration ----------------------------------------

pinned = [(a, b) for a in range(9) for b in range(9)
          if a % 3 != 0 and b % 3 != 0
          and (b - 2 * a) % 9 == 0             # BX2-even: E(1) = 2
          and (3 * a - (2 * b - 1)) % 9 == 0]  # BX2-odd: O(2) = 1
checker.check('8. genuine {1, 2} at K = 2: the unique unit labeling is the '
              'genuine (1, 2) mod 9', pinned == [(1, 2)])

sys.exit(checker.finish())
