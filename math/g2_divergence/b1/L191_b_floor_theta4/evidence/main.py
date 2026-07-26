#!/usr/bin/env python3
"""Evidence for L191 (B-floor at theta_4 = 41/64).

What this checks
----------------
The claim is conditional on B nonempty, so its B-side inequality
N_B(x) >= P_{m'}(x) rests on a hypothetical witness and is NOT
machine-checkable; the consumed counting rung's certificate lives
with its own claim (L149). Everything this claim adds is checked
here, exactly:

1. The constant c_4: the exact rational is pinned
   (numerator/denominator), its decimal parenthetical is certified
   as an enclosure by integer cross-multiplication
   (1.0614e-12 < c_4 < 1.0615e-12), and the ladder price is real:
   c_4 < c_3 < c_* < 1/4.
2. Provenance: the identity (c_4 c_max)^64 2^2460 <= 3^41 with
   c_max = 403527065/78874533 (the k = 4 rung's certified Step-F
   data), i.e. the hardcoded c_4 really is the rung's certified
   lower-bound rational.
3. The full exponent ordering 9/40 < 27/64 < 149/256 < 41/64 by
   integer cross-multiplication.
4. The crossover brackets, exact comparisons at common exponent
   denominator 1280 (pure integer powers):
   t*(149/256 -> 41/64) in (10^127, 10^128) and
   t*(9/40 -> 41/64) in (2e27, 3e27); plus the four-floor
   pointwise-max ladder at nine sample scales (9/40 to 1e9; 27/64
   at 1e10-1e12; 149/256 from 2e13 through 1e100; 41/64 from
   1e128).
5. Bridge hygiene (shared with L81/L104, re-checked so this claim's
   chain is green standalone): odd m gives 3m + 1 == 1 (mod 3) and
   even (exhaustively for m <= N); the forward C-orbit of 1 is the
   cycle 1 -> 4 -> 2 -> 1.
6. The theorem's inequality (iii), right half, end-to-end at real-x
   resolution: for a battery of odd m, with m' = 3m + 1, enumerate
   Pred(m') cap [1, X] by forward sweep and check
   P_{m'}(x) >= c_4 (x/m')^(41/64) for ALL real x in [m', X] via
   the arrival-point reduction. Membership uses bounded forward
   orbits, so an undercount only makes the check harder -- passing
   is a-fortiori valid. The battery exercises the even-root
   coverage (every m' is even).
7. Sterile control (the 3-does-not-divide hypothesis is
   load-bearing): for the sterile root m = 3, Pred(3) is exactly
   the halving ray {3 * 2^k}, giving the exact count
   P_3(3 * 2^100) = 101 -- which VIOLATES the claimed floor at
   x = 3 * 2^100 as a pure integer comparison. (At this rung the
   tiny c_4 needs the deeper exhibit: at x = 3 * 2^60 the ray count
   61 still SATISFIES the 41/64 floor -- checked as a
   depth-calibration control -- while the teeth engage by 2^100.)

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~1 s (--quick, sweep to X = 2^12), ~5 s (default = full;
the cost is the forward-sweep enumeration of Pred(m') up to
X = 2^16 per root).
"""

import sys
from fractions import Fraction

from tools import Checker, c_step, evidence_parser

# the ladder constants (L81, L104, L190, and this claim's c_4)
C1, TH1 = Fraction(1, 4), Fraction(9, 40)
CS = Fraction(8095023335726428583502783,
              2166063406385685928716795904)          # c_* (L104)
THS = Fraction(27, 64)
C3 = Fraction(1441224530791897, 46687012164942079588)  # c_3 (L190/L148)
TH3 = Fraction(149, 256)
C4 = Fraction(236623599, 222935164968095780060)        # c_4 (L149)
TH4 = Fraction(41, 64)
CMAX4 = Fraction(403527065, 78874533)  # the k = 4 rung's Step-F maximum

D = 1280  # common denominator of the ladder exponents


def floor_cmp(ci, thi, cj, thj, t):
    """Sign of c_i t^th_i - c_j t^th_j at integer t >= 1, exact:
    both sides raised to the D-th power (th * D integral)."""
    lhs = ci ** D * t ** int(thi * D)
    rhs = cj ** D * t ** int(thj * D)
    return (lhs > rhs) - (lhs < rhs)


def check_constants(checker):
    """Legs 1-3: pins, provenance, exponent ordering."""
    checker.check('c_4 enclosure 1.0614e-12 < c_4 < 1.0615e-12',
                  Fraction(10614, 10 ** 16) < C4 < Fraction(10615, 10 ** 16))
    checker.check('ladder price: c_4 < c_3 < c_* < 1/4',
                  C4 < C3 < CS < Fraction(1, 4))
    checker.check('c_4 provenance: (c_4 c_max)^64 2^2460 <= 3^41 '
                  "(ties c_4 to the k = 4 rung's Step-F certificate)",
                  (C4 * CMAX4) ** 64 * 2 ** 2460 <= 3 ** 41)
    checker.check('exponent ordering 9/40 < 27/64 < 149/256 < 41/64 '
                  '(integer cross-multiplication)',
                  9 * 64 < 40 * 27 and 27 * 256 < 64 * 149
                  and 149 * 64 < 256 * 41)


def check_crossovers(checker):
    """Leg 4: crossover brackets and the four-floor ladder."""
    checker.check('t*(149/256 -> 41/64) bracket (1e127, 1e128)',
                  floor_cmp(C3, TH3, C4, TH4, 10 ** 127) > 0
                  and floor_cmp(C3, TH3, C4, TH4, 10 ** 128) < 0)
    checker.check('t*(9/40 -> 41/64) bracket (2e27, 3e27)',
                  floor_cmp(C1, TH1, C4, TH4, 2 * 10 ** 27) > 0
                  and floor_cmp(C1, TH1, C4, TH4, 3 * 10 ** 27) < 0)
    ladder = ((C1, TH1, '9/40'), (CS, THS, '27/64'),
              (C3, TH3, '149/256'), (C4, TH4, '41/64'))

    def dominant(t):
        best = ladder[0]
        for cand in ladder[1:]:
            if floor_cmp(cand[0], cand[1], best[0], best[1], t) > 0:
                best = cand
        return best[2]

    samples = ((10 ** 6, '9/40'), (10 ** 9, '9/40'), (10 ** 10, '27/64'),
               (10 ** 12, '27/64'), (2 * 10 ** 13, '149/256'),
               (10 ** 20, '149/256'), (10 ** 100, '149/256'),
               (10 ** 128, '41/64'), (10 ** 200, '41/64'))
    checker.check('pointwise-max ladder at nine sample scales',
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
    reduction. c_4 = a/b; the check on [q_i, q_{i+1}) is
    count^64 b^64 m'^41 >= a^64 q_{i+1}^41."""
    a, b = C4.numerator, C4.denominator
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
            ok = (ok and count ** 64 * b ** 64 * mp ** 41
                  >= a ** 64 * q ** 41)
            count += 1  # q itself arrives (overshoots at the tail x_max
            #             sentinel, harmlessly: the loop ends)
        checker.check(f'floor (iii): all real x in [{mp}, {x_max}], '
                      f'{len(members)} predecessors',
                      ok, f'P_{{{mp}}}({x_max}) = {len(members)}')


def check_sterile_control(checker):
    """Leg 7: the sterile root m = 3 violates the floor at depth."""
    ray_ok = all((3 * 2 ** k) % 6 != 4 for k in range(200))
    checker.check('sterile root 3: ray elements never == 4 (mod 6) '
                  '(no odd-branch predecessor anywhere on the ray)',
                  ray_ok)
    a, b = C4.numerator, C4.denominator
    # depth calibration: at x = 3 * 2^60 the ray count 61 still
    # satisfies this rung's floor (c_4 is tiny) ...
    checker.check('depth calibration: at x = 3 * 2^60 the ray count '
                  '61 still SATISFIES the 41/64 floor (tiny c_4)',
                  61 ** 64 * b ** 64 >= a ** 64 * 2 ** (60 * 41))
    # ... but by x = 3 * 2^100 the floor demands more than the exact
    # ray count P_3(3 * 2^100) = 101: violation, as a pure integer
    # comparison -- the 3-does-not-divide hypothesis is load-bearing.
    checker.check('sterile control: floor VIOLATED at x = 3 * 2^100 '
                  '(P = 101; the 3-does-not-divide hypothesis is '
                  'load-bearing)',
                  101 ** 64 * b ** 64 < a ** 64 * 2 ** (100 * 41))


def main():
    arguments = evidence_parser(
        'Verify the machine-checkable legs of L191: the c_4 pin and '
        'provenance identity, the full exponent ordering, crossover '
        'brackets, the four-floor pointwise-max ladder, bridge '
        'hygiene, the end-to-end floor battery at even roots, and '
        'the sterile control at depth.').parse_args()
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
