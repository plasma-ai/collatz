#!/usr/bin/env python3
"""Evidence for L190 (B-floor at theta_3 = 149/256).

What this checks
----------------
The claim is conditional on B nonempty, so its B-side inequality
N_B(x) >= P_{m'}(x) rests on a hypothetical witness and is NOT
machine-checkable; the consumed counting rung's certificate lives
with its own claim (L148). Everything this claim adds is checked
here, exactly:

1. The constant c_3: the exact rational is pinned
   (numerator/denominator), its decimal parenthetical is certified
   as an enclosure by integer cross-multiplication
   (3.0869e-5 < c_3 < 3.0870e-5), and the ladder price is real:
   c_3 < c_* < 1/4 (constants drop as the exponent rises).
2. Provenance: the identity (c_3 c_max)^256 2^3576 <= 3^149 with
   c_max = 336019966/87743291 (L148's Step F data), i.e. the
   hardcoded c_3 really is the rung's certified lower-bound
   rational -- the same integer-power cross-check L148's own
   evidence runs.
3. Exponent ordering 9/40 < 27/64 < 149/256 by integer
   cross-multiplication.
4. The crossover brackets vs the lower rungs, exact comparisons of
   c_i t^(th_i) at common exponent denominator 1280 (pure integer
   powers): t*(27/64 -> 149/256) in (1.0e13, 1.1e13) and
   t*(9/40 -> 149/256) in (8e10, 9e10); plus the pointwise-max
   ladder at sample scales (9/40 to 1e9; 27/64 at 1e10-1e12;
   149/256 from 2e13).
5. Bridge hygiene (shared with L81/L104, re-checked so this claim's
   chain is green standalone): odd m gives 3m + 1 == 1 (mod 3) and
   even (exhaustively for m <= N); the forward C-orbit of 1 is the
   cycle 1 -> 4 -> 2 -> 1.
6. The theorem's inequality (iii), right half, end-to-end at real-x
   resolution: for a battery of odd m, with m' = 3m + 1, enumerate
   Pred(m') cap [1, X] by forward sweep and check
   P_{m'}(x) >= c_3 (x/m')^(149/256) for ALL real x in [m', X] via
   the arrival-point reduction (on [q_i, q_{i+1}) the count is
   constant and the floor increasing, so the pure-integer check at
   each consecutive arrival, plus the tail at X, covers every real
   x). Membership uses bounded forward orbits, so an undercount
   only makes the check harder -- passing is a-fortiori valid. The
   battery exercises the even-root coverage (every m' is even).
7. Sterile control (the 3-does-not-divide hypothesis is
   load-bearing at this exponent): for the sterile root m = 3,
   Pred(3) is exactly the halving ray {3 * 2^k} (no member is
   == 4 mod 6, so the odd branch never opens), giving the exact
   count P_3(3 * 2^60) = 61 -- which VIOLATES the claimed floor at
   x = 3 * 2^60 as a pure integer comparison.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.5 s (--quick, sweep to X = 2^12), ~25 s (default =
full; the cost is the forward-sweep enumeration of Pred(m') up to
X = 2^16 per root and the 256th-power floor comparisons at every
arrival).
"""

import sys
from fractions import Fraction

from tools import Checker, c_step, evidence_parser

# the ladder constants (L81, L104, and this claim's c_3)
C1, TH1 = Fraction(1, 4), Fraction(9, 40)
CS = Fraction(8095023335726428583502783,
              2166063406385685928716795904)          # c_* (L104)
THS = Fraction(27, 64)
C3 = Fraction(1441224530791897, 46687012164942079588)  # c_3 (L148)
TH3 = Fraction(149, 256)
CMAX3 = Fraction(336019966, 87743291)  # L148 Step F class maximum

D = 1280  # common denominator of the ladder exponents


def floor_cmp(ci, thi, cj, thj, t):
    """Sign of c_i t^th_i - c_j t^th_j at integer t >= 1, exact:
    both sides raised to the D-th power (th * D integral)."""
    lhs = ci ** D * t ** int(thi * D)
    rhs = cj ** D * t ** int(thj * D)
    return (lhs > rhs) - (lhs < rhs)


def check_constants(checker):
    """Legs 1-3: pins, provenance, exponent ordering."""
    checker.check('c_3 enclosure 3.0869e-5 < c_3 < 3.0870e-5',
                  Fraction(30869, 10 ** 9) < C3 < Fraction(30870, 10 ** 9))
    checker.check('ladder price: c_3 < c_* < 1/4', C3 < CS < Fraction(1, 4))
    checker.check('c_3 provenance: (c_3 c_max)^256 2^3576 <= 3^149 '
                  "(ties c_3 to L148's Step F certificate)",
                  (C3 * CMAX3) ** 256 * 2 ** 3576 <= 3 ** 149)
    checker.check('exponent ordering 9/40 < 27/64 < 149/256 '
                  '(integer cross-multiplication)',
                  9 * 64 < 40 * 27 and 27 * 256 < 64 * 149)


def check_crossovers(checker):
    """Leg 4: crossover brackets and the pointwise-max ladder."""
    checker.check('t*(27/64 -> 149/256) bracket (1.0e13, 1.1e13)',
                  floor_cmp(CS, THS, C3, TH3, 10 ** 13) > 0
                  and floor_cmp(CS, THS, C3, TH3, 11 * 10 ** 12) < 0)
    checker.check('t*(9/40 -> 149/256) bracket (8e10, 9e10)',
                  floor_cmp(C1, TH1, C3, TH3, 8 * 10 ** 10) > 0
                  and floor_cmp(C1, TH1, C3, TH3, 9 * 10 ** 10) < 0)
    ladder = ((C1, TH1, '9/40'), (CS, THS, '27/64'), (C3, TH3, '149/256'))

    def dominant(t):
        best = ladder[0]
        for cand in ladder[1:]:
            if floor_cmp(cand[0], cand[1], best[0], best[1], t) > 0:
                best = cand
        return best[2]

    samples = ((10 ** 6, '9/40'), (10 ** 9, '9/40'), (10 ** 10, '27/64'),
               (10 ** 12, '27/64'), (2 * 10 ** 13, '149/256'),
               (10 ** 20, '149/256'))
    checker.check('pointwise-max ladder at six sample scales',
                  all(dominant(t) == expect for t, expect in samples))


def check_bridge(checker, n_max):
    """Leg 5: the mod-3 bridge hygiene."""
    ok = all((3 * m + 1) % 3 == 1 and (3 * m + 1) % 2 == 0
             for m in range(1, n_max, 2))
    checker.check(f'bridge: odd m has 3m+1 == 1 (mod 3), even '
                  f'(m < {n_max})', ok)
    orbit = [1]
    for _ in range(3):
        orbit.append(c_step(orbit[-1]))
    checker.check('bridge: forward C-orbit of 1 is the cycle '
                  '1 -> 4 -> 2 -> 1', orbit == [1, 4, 2, 1])


def predecessors_by_sweep(root, x_max, max_steps=10_000):
    """Members of Pred(root) cap [1, x_max] by bounded forward
    orbits (an undercount is a-fortiori safe for the floor check)."""
    members = []
    for n in range(1, x_max + 1):
        value = n
        for _ in range(max_steps):
            if value == root:
                members.append(n)
                break
            if value == 1:
                break
            value = c_step(value)
    return members


def check_floor_battery(checker, witnesses, x_max):
    """Leg 6: (iii) right half at real-x resolution, arrival-point
    reduction. c_3 = a/b; the check on [q_i, q_{i+1}) is
    count^256 b^256 m'^149 >= a^256 q_{i+1}^149."""
    a, b = C3.numerator, C3.denominator
    for m in witnesses:
        mp = 3 * m + 1
        members = predecessors_by_sweep(mp, x_max)
        checker.check(f'root m\' = {mp}: even, in its own Pred set',
                      mp % 2 == 0 and mp in members)
        arrivals = [q for q in members if q > mp] + [x_max]
        count = sum(1 for q in members if q <= mp)
        ok = count >= 1
        for q in arrivals:
            # floor must hold for all real x < q where count is flat
            ok = (ok and count ** 256 * b ** 256 * mp ** 149
                  >= a ** 256 * q ** 149)
            count += 1  # q itself arrives (overshoots at the tail x_max
            #             sentinel, harmlessly: the loop ends)
        checker.check(f'floor (iii): all real x in [{mp}, {x_max}], '
                      f'{len(members)} predecessors',
                      ok, f'P_{{{mp}}}({x_max}) = {len(members)}')


def check_sterile_control(checker):
    """Leg 7: the sterile root m = 3 violates the floor."""
    # Pred(3) is the pure halving ray: every element is 3 * 2^k == 0
    # (mod 3), never == 4 (mod 6), so the odd branch never opens.
    # Verify the ray closure for small k, then use the exact count.
    ray_ok = all((3 * 2 ** k) % 6 != 4 for k in range(200))
    checker.check('sterile root 3: ray elements never == 4 (mod 6) '
                  '(no odd-branch predecessor anywhere on the ray)',
                  ray_ok)
    # P_3(3 * 2^60) = 61 exactly (the ray members 3 * 2^k, k <= 60);
    # the floor would demand 61 >= c_3 (2^60)^(149/256):
    #   61^256 b^256 >= a^256 2^(60*149)  -- FALSE, the floor is
    # violated at the sterile root (3 divides it).
    a, b = C3.numerator, C3.denominator
    checker.check('sterile control: floor VIOLATED at x = 3 * 2^60 '
                  '(P = 61; the 3-does-not-divide hypothesis is '
                  'load-bearing)',
                  61 ** 256 * b ** 256 < a ** 256 * 2 ** (60 * 149))


def main():
    arguments = evidence_parser(
        'Verify the machine-checkable legs of L190: the c_3 pin and '
        'provenance identity, exponent ordering, crossover brackets, '
        'pointwise-max ladder, bridge hygiene, the end-to-end floor '
        'battery at even roots, and the sterile control.').parse_args()
    quick = arguments.quick
    checker = Checker()
    check_constants(checker)
    check_crossovers(checker)
    check_bridge(checker, 10_000 if quick else 200_000)
    check_floor_battery(checker, (1, 5) if quick else (1, 5, 7, 11),
                        2 ** 12 if quick else 2 ** 16)
    check_sterile_control(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
