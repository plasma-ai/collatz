"""Machine evidence for L321 (twin-strip finiteness).

Checks, in exact integer arithmetic throughout (floats nowhere):

  A  integer certificates: 84/53 < L3 < 485/306 (3^53 > 2^84,
     3^306 < 2^485), the horizon identity 3 * 485/306 = 485/102,
     L5 < 137/59 (5^59 < 2^137), L9 < 485/153 (9^153 < 2^485),
     drift certificates 3^2 > 2^3 and 3^7 > 2^11, and the same
     facts recomputed through the shared exact-log tool.
  B  Lambda ledger identity 2^k x_k = q^{O_k} x_0 + s c_k at every
     step of seeded random 40-bit orbits, q in {3, 5, 9}, both
     signs (full: 60 orbits per (q, s), 360 total; quick: 15 per).
  C  squeeze legs at every in-strip prefix time (q = 3, B in
     {1, 2}): the Lambda floor and cap in integer form
     O 3^(O-1) <= c 2^B <= O 3^(O-1) 4^B, and the certified lower
     edge 485 O >= 306 (k - B); on the plus sign over odd
     x_0 < 20000 (105,938 prefix times; quick x_0 < 4000) and on
     the twin over odd x_0 < 4001.
  D  twin caps, the exact rational cap test on EVERY scanned
     point: exhaustive odd x_0 < 4001 at B in {1, 2} (q = 3,
     minus) -- zero violations, maxima 15 @ x_0 = 1223 and
     119 @ x_0 = 67; window scans odd x_0 < 2^14 at (q, B) in
     {(3, 2), (5, 2), (9, 3)}, survival cap 3000, both signs --
     minus maxima 119 @ 67, 29 @ 5557, 31 @ 13129 under their
     caps, plus maxima 52 @ 11691, 275 @ 27, 30 @ 15719 uncapped
     (the q = 5 plus survivor 275 vs minus max 29 is the
     sign-split exhibit).
  E  twin-cycle compliance: the C5 word is (110)^inf from x = 5
     and both cycles exit every tested strip; x_0 = 67 exits
     STRIP(2) at exactly k = 119, and the violation at k = 120 is
     the strip test on the UPPER side with the value alive
     (word-exit, not value death).
  F  plus-side vacuity: the in-strip event Lambda_k > x_0 is
     realized on T_+ first at (x_0, k) = (1, 5) at B = 2, with
     more witnesses in the window; on the twin, zero such events
     across the exhaustive scan (positivity, as the cap consumes).
  G  width monotonicity: survival is nondecreasing in B on the
     scanned twin range.
  H  negative controls: the cap checker fires on a poisoned
     survival claim, and the ledger checker fires on a corrupted
     accumulator.

Runtime: --quick ~0.2 s; default (full) ~0.3 s. Exit 0 = all pass.
"""

import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.exactlog import sign_log2_form
from tools.core.maps import t_step

CAP_ENCLOSURES = {3: (485, 306), 5: (137, 59), 9: (485, 153)}


def survival(x0, q, s, b, cap):
    """Largest k <= cap with the T_{q,s}-word of x0 in STRIP(b) at
    every time <= k; exact test 2^(k-b) <= q^O_k <= 2^(k+b)."""
    x, pq = x0, 1
    for k in range(1, cap + 1):
        if x & 1:
            pq *= q
        x = t_step(x, m=q, b=s)
        if (k - b > 0 and pq < (1 << (k - b))) or pq > (1 << (k + b)):
            return k - 1
    return cap


def under_cap(k, q, b, x0):
    """Exact rational cap test k < q * Lq * 2^b * x0 + b via the
    certified enclosure Lq < num/den."""
    num, den = CAP_ENCLOSURES[q]
    return den * k < q * num * (1 << b) * x0 + den * b


def ledger_ok(x0, q, s, steps):
    """Verify 2^k x_k = q^O_k x_0 + s c_k at every step."""
    x, o_count, c, pq = x0, 0, 0, 1
    for k in range(steps):
        if x & 1:
            c = q * c + (1 << k)
            o_count += 1
            pq *= q
        x = t_step(x, m=q, b=s)
        if (x << (k + 1)) != pq * x0 + s * c:
            return False
    return True


def squeeze_prefix_times(x0, q, s, b, cap, checker_state):
    """At every in-strip prefix time of the T_{q,s}-orbit of x0,
    verify the integer squeeze legs; returns times checked and
    records any violation in checker_state."""
    x, o_count, c, pq = x0, 0, 0, 1
    checked = 0
    for k in range(1, cap + 1):
        if x & 1:
            c = q * c + (1 << (k - 1))
            o_count += 1
            pq *= q
        x = t_step(x, m=q, b=s)
        if (k - b > 0 and pq < (1 << (k - b))) or pq > (1 << (k + b)):
            return checked
        checked += 1
        if o_count >= 1:
            floor_lhs = o_count * (pq // q)  # O * q^(O-1)
            if not floor_lhs <= c * (1 << b) <= floor_lhs * (1 << (2 * b)):
                checker_state['floor'] = False
        if not 485 * o_count >= 306 * (k - b):
            checker_state['edge'] = False
    return checked


arguments = evidence_parser(
    'Verify L321, twin-strip finiteness and the +1-only pinch face.'
).parse_args()
checker = Checker()

# --- A: integer certificates --------------------------------------------------
checker.check('A L3 enclosure 84/53 < L3 < 485/306',
              3**53 > 2**84 and 3**306 < 2**485)
checker.check('A horizon identity 3 * 485/306 = 485/102',
              Fraction(3 * 485, 306) == Fraction(485, 102))
checker.check('A L5 < 137/59 and L9 < 485/153',
              5**59 < 2**137 and 9**153 < 2**485)
checker.check('A drift certificates 3^2 > 2^3, 3^7 > 2^11',
              3**2 > 2**3 and 3**7 > 2**11)
checker.check('A exact-log cross-checks (shared tool)',
              sign_log2_form(-Fraction(485, 306), 1) == -1   # L3 < 485/306
              and sign_log2_form(Fraction(84, 53), -1) == -1  # L3 > 84/53
              and sign_log2_form(-3, 2) == 1                  # 2 L3 > 3
              and sign_log2_form(-11, 7) == 1)                # 7 L3 > 11

# --- B: the Lambda ledger identity --------------------------------------------
orbits_per_leg = 15 if arguments.quick else 60
rng = random.Random(321)
ledger_all = True
for q in (3, 5, 9):
    for s in (+1, -1):
        for _ in range(orbits_per_leg):
            x0 = rng.randrange(1, 1 << 40) | 1
            if not ledger_ok(x0, q, s, 200):
                ledger_all = False
checker.check('B ledger identity on %d random 40-bit orbits, '
              'q in {3, 5, 9}, both signs' % (6 * orbits_per_leg), ledger_all)

# --- C: squeeze legs at every in-strip prefix time ----------------------------
plus_range = 4000 if arguments.quick else 20000
state = {'floor': True, 'edge': True}
total_plus = sum(squeeze_prefix_times(x0, 3, +1, b, 400, state)
                 for b in (1, 2) for x0 in range(1, plus_range, 2))
total_minus = sum(squeeze_prefix_times(x0, 3, -1, b, 3000, state)
                  for b in (1, 2) for x0 in range(1, 4001, 2))
checker.check('C Lambda floor + cap (integer form) at every prefix time',
              state['floor'])
checker.check('C certified lower edge 485 O >= 306 (k - B) at every '
              'prefix time', state['edge'])
checker.check('C nonvacuous: %d plus + %d twin prefix times'
              % (total_plus, total_minus),
              total_plus > (20000 if arguments.quick else 100000)
              and total_minus > 5000)
if not arguments.quick:
    checker.check('C plus prefix-time count matches the pinned '
                  'deterministic count (105,938)', total_plus == 105938)

# --- D: twin caps, exhaustive + windows ----------------------------------------
for b, want_k, want_x in ((1, 15, 1223), (2, 119, 67)):
    best, violations = (0, 0), 0
    for x0 in range(1, 4001, 2):
        k = survival(x0, 3, -1, b, 3000)
        if k > best[0]:
            best = (k, x0)
        if not under_cap(k, 3, b, x0):
            violations += 1
    checker.check('D exhaustive twin scan B = %d: max %d @ %d, zero cap '
                  'violations' % (b, want_k, want_x),
                  best == (want_k, want_x) and violations == 0)

window_expect = {(3, -1): (119, 67), (5, -1): (29, 5557), (9, -1): (31, 13129),
                 (3, +1): (52, 11691), (5, +1): (275, 27), (9, +1): (30, 15719)}
window_ok = True
for q in (3, 5, 9):
    b = 3 if q == 9 else 2
    for s in (+1, -1):
        best, violations = (0, 0), 0
        for x0 in range(1, 1 << 14, 2):
            k = survival(x0, q, s, b, 3000)
            if k > best[0]:
                best = (k, x0)
            if s == -1 and not under_cap(k, q, b, x0):
                violations += 1
        if best != window_expect[(q, s)] or violations:
            window_ok = False
checker.check('D window scans x_0 < 2^14, (q, B) in {(3,2), (5,2), (9,3)}, '
              'both signs: pinned maxima, zero minus violations', window_ok)
checker.check('D sign-split exhibit: q = 5 plus survivor 275 >> minus max 29',
              window_expect[(5, +1)][0] > 9 * window_expect[(5, -1)][0])

# --- E: twin-cycle compliance ---------------------------------------------------
x, word = 5, []
for _ in range(90):
    word.append(x & 1)
    x = t_step(x, m=3, b=-1)
checker.check('E C5 cycle word is (110)^inf from x = 5',
              word == [1, 1, 0] * 30 and x == 5)
checker.check('E C5 and 17-cycle exit every tested strip',
              all(survival(x0, 3, -1, b, 3000) < 3000
                  for x0 in (5, 17) for b in (2, 3)))
checker.check('E x_0 = 67 exits STRIP(2) at exactly k = 119',
              survival(67, 3, -1, 2, 3000) == 119)
x, pq = 67, 1
for k in range(1, 121):
    if x & 1:
        pq *= 3
    x = t_step(x, m=3, b=-1)
checker.check('E exit mechanism at k = 120: UPPER strip violation, value '
              'alive (word-exit, not value death)',
              pq > (1 << 122) and pq >= (1 << 118) and x >= 1)

# --- F: plus-side vacuity --------------------------------------------------------
witnesses = []
for x0 in range(1, 1 << 14, 2):
    x, c, pq = x0, 0, 1
    for k in range(1, 300):
        if x & 1:
            c = 3 * c + (1 << (k - 1))
            pq *= 3
        x = t_step(x, m=3, b=1)
        if (k - 2 > 0 and pq < (1 << (k - 2))) or pq > (1 << (k + 2)):
            break
        if c > x0 * pq:  # Lambda_k > x_0, exactly
            witnesses.append((x0, k))
            break
checker.check('F plus realizes in-strip Lambda_k > x_0, first witness '
              '(1, 5) at B = 2', len(witnesses) > 0 and witnesses[0] == (1, 5))
twin_events = 0
for x0 in range(1, 4001, 2):
    x, c, pq = x0, 0, 1
    for k in range(1, 3000):
        if x & 1:
            c = 3 * c + (1 << (k - 1))
            pq *= 3
        x = t_step(x, m=3, b=-1)
        if (k - 2 > 0 and pq < (1 << (k - 2))) or pq > (1 << (k + 2)):
            break
        if c >= x0 * pq:  # Lambda_k >= x_0: forbidden by positivity
            twin_events += 1
            break
checker.check('F zero in-strip Lambda_k >= x_0 events on the twin '
              '(exhaustive x_0 < 4001, B = 2)', twin_events == 0)

# --- G: width monotonicity --------------------------------------------------------
checker.check('G survival nondecreasing in B (twin, odd x_0 < 4001)',
              all(survival(x0, 3, -1, 1, 3000) <= survival(x0, 3, -1, 2, 3000)
                  for x0 in range(1, 4001, 2)))

# --- H: negative controls ----------------------------------------------------------
checker.check('H cap checker fires on a poisoned survival claim '
              '(k = 10^6 at x_0 = 67, B = 2)',
              not under_cap(10**6, 3, 2, 67))
x0 = 27
x = t_step(x0, m=3, b=1)
corrupted_c = 1 + 1  # true c after one odd step is 1
checker.check('H ledger checker fires on a corrupted accumulator',
              (x << 1) != 3 * x0 + corrupted_c)

sys.exit(checker.finish())
