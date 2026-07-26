#!/usr/bin/env python3
"""Evidence for L28 (excursion obstruction at 105).

What this checks
----------------
1. Itinerary, symbolic: the determined (B1) window of the class
   105 mod 128 has valuations (2, 1, 1, 1) with (B2) affine data
   rho = 103, s = 5, so Syr^4(n) = (81 n + 103)/32 on the class;
   verified exactly on many lifts, with 32 | 81 n + 103 at each.
2. First-return uniformity: the exact t-profile along the window is
   (1, 4, 3, 2, 1) -- t(n) = 1, intermediates t >= 2 (in fact
   exactly 4, 3, 2), endpoint t = 1 -- by the class algebra
   (intermediate classes 15 mod 32, 7 mod 16, 3 mod 8 are all
   3 mod 4) and pointwise on many lifts.
3. Early-return scan, zero hits expected: no lift returns to t = 1
   before block 4. Mutation half: the same scanner pointed at the
   sibling class 41 mod 128 reports a deviating first return
   (n = 41 returns at block 5), so the scanner can see one.
4. Growth: Syr^4(n) > 2n on the class -- symbolically
   (81 n + 103)/32 > 2n iff 17 n + 103 > 0 -- and exactly on lifts.
5. Gauge cancellation and Phi increase: with t = 1 at both
   endpoints, Phi(Syr^4(n))/Phi(n) = (Syr^4(n)/n)^alpha for every
   gauge g; checked by cross-multiplied integer powers at rational
   alphas including alpha < 1, with bribed gauges g(1) from 10^-9
   to 10^9 canceling exactly.
6. Straddle: from the point 105 the five-block window has
   valuations (2, 1, 1, 1, 3) and lands at Syr^5(105) = 101 < 105;
   the fifth valuation VARIES across lifts (it is not
   class-determined at depth 7), so the give-back is per-point,
   exactly as the claim confines it.
7. Depth minimality: at depth 6 the class 105 mod 64 still forces
   valuations (2, 1, 1, 1) but its endpoint lives at depth 1, too
   shallow to pin t; on the sibling branch 41 mod 128 the first
   return is t(Syr(n))-dependent (block 5 for n = 41, block 7 for
   n = 169), hence not class-constant at that depth.
8. Deep-partition escape probe: EVERY subclass of 105 mod 128 at
   depths 8 through 12 (10 in --quick) inherits valuations
   (2, 1, 1, 1) and the t = 1 endpoint -- no refinement escapes.

Exact integer/rational arithmetic only. Deterministic. Exit 0 iff
all checks pass.

Runtime: ~0.4 s full (10^5 lifts, probe depth 12), ~0.1 s --quick
(10^3 lifts, probe depth 10).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, syr_step, v2

CLASS_RESIDUE, CLASS_DEPTH = 105, 7
VALUATIONS = [2, 1, 1, 1]
T_PROFILE = [1, 4, 3, 2, 1]


def trailing_ones(n):
    """Number of trailing 1-bits of a positive integer."""
    t = 0
    while n & 1:
        n >>= 1
        t += 1
    return t


def determined_window(r, d):
    """Greedy (B1) window from the class (r mod 2^d).

    Returns the list of determined block valuations: while the
    current residue depth exceeds the block valuation, the valuation
    is class-determined and the window extends.
    """
    valuations = []
    while True:
        v = v2(3 * r + 1)
        if v >= d:
            return valuations
        valuations.append(v)
        r = ((3 * r + 1) >> v) % (2 ** (d - v))
        d -= v


def window_affine(valuations):
    """(B2) affine data (rho, s) for determined valuations."""
    rho, s = 0, 0
    for v in valuations:
        rho = 3 * rho + 2**s
        s += v
    return rho, s


def first_return(n):
    """(block index j >= 1 of the first return to t = 1, iterate there)."""
    m = n
    for j in range(1, 64):
        m, _ = syr_step(m)
        if trailing_ones(m) == 1:
            return j, m
    raise AssertionError('no return within 64 blocks')


arguments = evidence_parser('Verify L28 (excursion obstruction at 105).').parse_args()
checker = Checker()

LIFTS = 10**3 if arguments.quick else 10**5
PROBE_DEPTH = 10 if arguments.quick else 12

# leg 1: itinerary -- (B1) valuations and (B2) affine form, symbolic + lifts
valuations = determined_window(CLASS_RESIDUE, CLASS_DEPTH)
rho, s = window_affine(valuations)
checker.check('(B1) window of 105 mod 128 is (2, 1, 1, 1)', valuations == VALUATIONS)
checker.check('(B2) affine data rho = 103, s = 5', (rho, s) == (103, 5))
ok = True
for u in range(LIFTS):
    n = CLASS_RESIDUE + 2**CLASS_DEPTH * u
    if (81 * n + 103) % 32:
        ok = False
        break
    m, profile = n, []
    for _ in range(4):
        m, v = syr_step(m)
        profile.append(v)
    if profile != VALUATIONS or m != (81 * n + 103) // 32:
        ok = False
        break
checker.check(f'Syr^4(n) = (81 n + 103)/32 exactly on {LIFTS} lifts, 32 | 81 n + 103', ok)

# leg 2: first-return uniformity -- exact t-profile, class algebra + lifts
itinerary = []
r, d = CLASS_RESIDUE, CLASS_DEPTH
for v in valuations:
    itinerary.append((r, d))
    r = ((3 * r + 1) >> v) % (2 ** (d - v))
    d -= v
itinerary.append((r, d))
checker.check(
    'class algebra: start 105 mod 128 and end 1 mod 4 are 1 mod 4 (t = 1); '
    'intermediates 15 mod 32, 7 mod 16, 3 mod 8 are 3 mod 4 (t >= 2)',
    itinerary == [(105, 7), (15, 5), (7, 4), (3, 3), (1, 2)]
    and itinerary[0][0] % 4 == 1
    and itinerary[-1][0] % 4 == 1
    and all(pair[0] % 4 == 3 for pair in itinerary[1:-1]),
)
ok = True
for u in range(LIFTS):
    n = CLASS_RESIDUE + 2**CLASS_DEPTH * u
    profile = [trailing_ones(n)]
    m = n
    for _ in range(4):
        m, _ = syr_step(m)
        profile.append(trailing_ones(m))
    if profile != T_PROFILE:
        ok = False
        break
checker.check(f'exact t-profile (1, 4, 3, 2, 1) on {LIFTS} lifts', ok)

# leg 3: early-return scan (zero hits expected) + mutation half
ok = True
for u in range(LIFTS):
    n = CLASS_RESIDUE + 2**CLASS_DEPTH * u
    if first_return(n) != (4, (81 * n + 103) // 32):
        ok = False
        break
checker.check(f'no early return to t = 1 on {LIFTS} lifts', ok)
checker.check(
    'mutation: the scanner sees the sibling class deviate (41 returns at block 5)',
    first_return(41)[0] == 5,
)

# leg 4: growth -- symbolic and on lifts
checker.check(
    'growth symbolic: (81 n + 103)/32 > 2n iff 17 n + 103 > 0, true on n >= 1',
    81 - 2 * 32 == 17 and all(17 * n + 103 > 0 for n in (1, 105)),
)
checker.check(
    f'growth on {LIFTS} lifts: Syr^4(n) > 2n exactly',
    all(
        81 * (CLASS_RESIDUE + 2**CLASS_DEPTH * u) + 103 > 64 * (CLASS_RESIDUE + 2**CLASS_DEPTH * u)
        for u in range(LIFTS)
    ),
)

# leg 5: gauge cancellation -- Phi increase for every alpha and every gauge
ALPHAS = [Fraction(1, 3), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)]
BRIBES = [Fraction(1, 10**9), Fraction(1), Fraction(10**9)]
ok = True
for u in (0, 1, 7, 1000):
    n = CLASS_RESIDUE + 2**CLASS_DEPTH * u
    end = (81 * n + 103) // 32
    if trailing_ones(n) != 1 or trailing_ones(end) != 1:
        ok = False
    for g_one in BRIBES:  # gauge factor g(1) at both endpoints -- cancels
        for alpha in ALPHAS:
            p, q = alpha.numerator, alpha.denominator
            # Phi(end) > Phi(n) iff end^p (g(1))^q > n^p (g(1))^q iff end^p > n^p
            if end**p * g_one.numerator**q * g_one.denominator**q <= (
                n**p * g_one.numerator**q * g_one.denominator**q
            ):
                ok = False
checker.check('Phi(Syr^4 n) > Phi(n): endpoints t = 1, gauge cancels, 5 alphas, 3 bribes', ok)

# leg 6: straddle -- 5-block window from the point 105 gives back
m, straddle = 105, []
for _ in range(5):
    m, v = syr_step(m)
    straddle.append(v)
checker.check('straddle: valuations (2, 1, 1, 1, 3) from 105, Syr^5(105) = 101 < 105', straddle == [2, 1, 1, 1, 3] and m == 101)
fifth = set()
for u in range(min(LIFTS, 10**3)):
    n = CLASS_RESIDUE + 2**CLASS_DEPTH * u
    m = (81 * n + 103) // 32
    _, v = syr_step(m)
    fifth.add(v)
checker.check('straddle is per-point: the fifth valuation varies across lifts', len(fifth) >= 3)

# leg 7: depth minimality -- depth 6 too shallow; sibling branch not class-constant
checker.check(
    'depth 6: 105 mod 64 forces (2, 1, 1, 1) but endpoint depth 1 cannot pin t',
    determined_window(105 % 64, 6) == VALUATIONS,
)
checker.check(
    'sibling 41 mod 128: first return at block 5 for n = 41, block 7 for n = 169',
    first_return(41)[0] == 5 and first_return(169)[0] == 7 and trailing_ones(syr_step(169)[0]) == 7,
)

# leg 8: deep-partition escape probe -- every refinement inherits the window
ok = True
for depth in range(8, PROBE_DEPTH + 1):
    for r in range(CLASS_RESIDUE, 2**depth, 2**CLASS_DEPTH):
        window = determined_window(r, depth)
        if window[:4] != VALUATIONS:
            ok = False
            break
        end, d = r, depth
        for v in window[:4]:
            end = ((3 * end + 1) >> v) % (2 ** (d - v))
            d -= v
        # endpoint class at depth >= 3 pins t = 1 iff end = 1 mod 4
        if d < 2 or end % 4 != 1:
            ok = False
            break
checker.check(f'escape probe: all subclasses at depths 8..{PROBE_DEPTH} inherit (2, 1, 1, 1) and t = 1 endpoint', ok)

sys.exit(checker.finish())
