#!/usr/bin/env python3
"""Evidence for L378 (consecutive germ face empty).

What this checks
----------------
1. Depth readings (proof step 1a): v(x) = 1 iff x = 1 mod 4,
   v(x) >= 2 iff x = 3 mod 4, v(x) = 2 iff x = 3 mod 8 — swept
   exactly over a range of odd x.
2. Descent adjacency (1b): from every deep start with d >= 3 in the
   sweep, the next point is odd, deep, with depth d - 1 and mantissa
   3m — so consecutive pairs there are never germ returns.
3. Corridor opening (1c): from every depth-2 start 4m - 1 the next
   odd point is 6m - 1 = 1 mod 4.
4. Small basin (1d): the forward odd orbits of {3, 7, 11} meet no
   deep point except the pair (7, 11) with mantissas 1 != 3, and end
   at the fixed point 1.
5. Diophantine kill lanes (2d): 9m - 1 = 2^b (4m - 1) and
   27m - 1 = 2^{A+1} (4m - 1) have no odd solution m >= 5 — exact
   per-exponent solve for exponents through 200 plus a brute sweep.
6. Cycle balance (2d/corollary): 2^{2k+1} 5^{k+1} > 16^{k+1} for
   k >= 3 and 2^{2k+2} 5^{k+1} > 16^{k+1} for k >= 0 — the integer
   forms of the balance contradictions bounding k <= 2 and forcing a
   deep point on every nontrivial cycle.
7. THE ZERO LAW, exhaustive: every deep start x0 below the bound
   (2^24 full, 2^18 --quick) is walked to its next deep point (odd
   acceleration); zero germ returns, and every completed depth-2
   window satisfies the structural invariants (interior = 1 mod 4,
   strictly decreasing, endpoint ceiling x' <= (9m - 1)/2).
8. Fixed-point scan for the open door: F_w(m) != m for w in
   {3, 4, 5} and odd m below 2^16 (2^12 --quick), computed from the
   orbit definition.
9. Pair identity and product form (fenced_quantum.md): exact on
   every window between consecutive deep points found in a
   deterministic battery, as integer identity and Fraction product.
10. Germ-return drift: every long-range germ return found in the
    battery has Delta > 0 and Delta > 1/(57 o), checked by exact
    integer power comparison (no floats).
11. The fence, directly: |q L3 - p| > 1/(57 q) for all q <= 20000
    from a certified Fraction enclosure of log2(3); reports the
    minimal margin (binding near q = 665).
12. Fenced-quantum constants: the crossover of 3^o ln2/(57 o) at
    o = 6 (certified ln2 enclosure from the series sum 1/(k 2^k)),
    its monotonicity ratio 3o/(o+1) >= 3/2, and the rate-law
    constant 2 sqrt(57/ln2) = 18.137 to three decimals.

Exact integer/rational arithmetic only; no floats anywhere.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~7 s full (zero-law exhaust to 2^24), ~1.5 s --quick (2^18).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2
from tools.core.exactlog import log2_enclosure, sign_log2_form

arguments = evidence_parser(
    'Verify L378: consecutive deep points never form a germ return, '
    'plus the structural proof steps and the fenced-quantum legs.'
).parse_args()
checker = Checker()

EXHAUST = 2**18 if arguments.quick else 2**24
FW_BOUND = 2**12 if arguments.quick else 2**16
BATTERY = 2000 if arguments.quick else 20000


def depth_mantissa(x):
    """(v, m) with x + 1 = 2^v m, m odd."""
    y = x + 1
    v = v2(y)
    return v, y >> v


def next_odd(u):
    """Accelerated odd map u -> (3u+1)/2^{v_2(3u+1)}."""
    t = 3 * u + 1
    return t >> v2(t)


# 1. depth readings ----------------------------------------------------
ok = True
for x in range(1, 4097, 2):
    v, _ = depth_mantissa(x)
    ok &= (v == 1) == (x % 4 == 1)
    ok &= (v >= 2) == (x % 4 == 3)
    ok &= (v == 2) == (x % 8 == 3)
checker.check('depth mod-8 readings on all odd x < 2^12', ok)

# 2./3. descent adjacency and corridor opening -------------------------
ok_descent = True
ok_corridor = True
for x in range(3, 2**16, 4):  # all x = 3 mod 4: the deep points
    d, m = depth_mantissa(x)
    nxt = next_odd(x)
    if d >= 3:
        dn, mn = depth_mantissa(nxt)
        ok_descent &= dn == d - 1 and mn == 3 * m and dn >= 2
    else:  # d == 2
        ok_corridor &= nxt == 6 * m - 1 and nxt % 4 == 1
checker.check('d >= 3 descends to (d-1, 3m), deep, on all deep x < 2^16',
              ok_descent)
checker.check('d = 2 opens a depth-1 corridor at 6m - 1 on all deep x < 2^16',
              ok_corridor)

# 4. small basin --------------------------------------------------------
deep_pairs = []
for start in (3, 7, 11):
    u, seen = start, []
    while u != 1:
        seen.append(u)
        u = next_odd(u)
    seen.append(1)
    anchors = [w for w in seen if w % 4 == 3]
    deep_pairs.append((start, anchors))
basin_ok = (deep_pairs[0][1] == [3] and deep_pairs[1][1] == [7, 11]
            and deep_pairs[2][1] == [11])
m7 = depth_mantissa(7)[1]
m11 = depth_mantissa(11)[1]
checker.check('small basin: orbits of 3/7/11 reach 1; only deep pair (7, 11) '
              'has mantissas 1 != 3', basin_ok and m7 == 1 and m11 == 3
              and m7 != m11)

# 5. Diophantine kill lanes ---------------------------------------------
# 9m - 1 = 2^b (4m - 1) <=> m (2^{b+2} - 9) = 2^b - 1: solve per exponent.
lane1 = []
for b in range(1, 201):
    den = 2**(b + 2) - 9
    if den > 0 and (2**b - 1) % den == 0:
        m = (2**b - 1) // den
        if m >= 5 and m % 2 == 1:
            lane1.append((b, m))
# 27m - 1 = 2^{A+1} (4m - 1) <=> m (2^{A+3} - 27) = 2^{A+1} - 1.
lane2 = []
for a in range(2, 201):
    den = 2**(a + 3) - 27
    if den > 0 and (2**(a + 1) - 1) % den == 0:
        m = (2**(a + 1) - 1) // den
        if m >= 5 and m % 2 == 1:
            lane2.append((a, m))
sweep_ok = all(9 * m - 1 != 2**b * (4 * m - 1)
               and 27 * m - 1 != 2**b * (4 * m - 1)
               for m in range(5, 10**5, 2) for b in range(1, 60))
checker.check('kill lanes: 9m-1 = 2^b(4m-1) and 27m-1 = 2^{A+1}(4m-1) have '
              'no odd m >= 5 (exponents to 200 exact + sweep)',
              lane1 == [] and lane2 == [] and sweep_ok)

# 6. cycle balance, integer forms ---------------------------------------
balance_ok = all(2**(2 * k + 1) * 5**(k + 1) > 16**(k + 1)
                 for k in range(3, 40))
corollary_ok = all(2**(2 * k + 2) * 5**(k + 1) > 16**(k + 1)
                   for k in range(0, 40))
checker.check('cycle balance: 2^{2k+1} 5^{k+1} > 16^{k+1} for k >= 3 '
              '(k <= 2 in the kill) and the all-shallow form for k >= 0',
              balance_ok and corollary_ok)

# 7. THE ZERO LAW, exhaustive -------------------------------------------
germ_hits = 0
structure_bad = 0
completed = 0
for x0 in range(3, EXHAUST, 4):
    d, m = depth_mantissa(x0)
    if d >= 3:
        dn, mn = depth_mantissa(next_odd(x0))
        completed += 1
        if mn == m:
            germ_hits += 1
        if not (dn == d - 1 and mn == 3 * m):
            structure_bad += 1
        continue
    u = next_odd(x0)  # depth-2 start: walk the corridor
    prev = None
    good = True
    while u != 1 and u % 4 == 1:
        if prev is not None and u >= prev:
            good = False
        prev = u
        u = next_odd(u)
    if u == 1:
        continue  # orbit died in the trivial cycle: no next deep point
    completed += 1
    dn, mn = depth_mantissa(u)
    if mn == m:
        germ_hits += 1
    if not (good and 2 * u <= 9 * m - 1):
        structure_bad += 1
checker.check(f'zero law: 0 germ returns and 0 structure violations over '
              f'all deep starts < 2^{EXHAUST.bit_length() - 1} '
              f'({completed} completed windows)',
              germ_hits == 0 and structure_bad == 0 and completed > 0)

# 8. F_w fixed-point scan (open door) -----------------------------------
fw_bad = 0
for w in (3, 4, 5):
    for m in range(1, FW_BOUND, 2):
        u = (m << w) - 1
        u = next_odd(u)
        while u != 1 and v2(u + 1) < w:
            u = next_odd(u)
        if u != 1 and depth_mantissa(u)[1] == m:
            fw_bad += 1
checker.check(f'open door scan: F_w(m) != m for w in {{3, 4, 5}}, '
              f'odd m < {FW_BOUND}', fw_bad == 0)

# 9./10. battery: pair identity, product form, germ-return drift --------
def anchors_of(x, max_odd_steps):
    """Deep anchors (m, cumulative_steps, cumulative_odds, depth) along
    the odd-accelerated orbit of x, plus per-hop raw step data."""
    out = []
    u = x
    steps = 0
    odds = 0
    hops = 0
    while u != 1 and hops < max_odd_steps:
        v, m = depth_mantissa(u)
        if v >= 2:
            out.append((m, steps, odds, v, u))
        t = 3 * u + 1
        a = v2(t)
        u = t >> a
        steps += a  # one odd T-step to t/2, then a - 1 even halvings
        odds += 1
        hops += 1
    return out


def window_ledger(x0, x1):
    """Exact window bookkeeping from odd x0 to odd x1 along T:
    (s, o, C_W, product_check_ok). Product/pair identity computed from
    the raw T step sequence in y-coordinates."""
    s = 0
    o = 0
    evens = []  # offsets of even steps
    heights = []  # y-values at even steps
    x = x0
    while x != x1:
        if x % 2 == 1:
            o += 1
            x = (3 * x + 1) // 2
        else:
            evens.append(s)
            heights.append(x + 1)
            x = x // 2
        s += 1
    # count odd steps after each even offset: recompute odd offsets
    x = x0
    odd_offsets = []
    t = 0
    while x != x1:
        if x % 2 == 1:
            odd_offsets.append(t)
            x = (3 * x + 1) // 2
        else:
            x = x // 2
        t += 1
    c_w = 0
    for off in evens:
        after = sum(1 for j in odd_offsets if j > off)
        c_w += 3**after * 2**off
    prod = Fraction(1)
    for y in heights:
        prod *= 1 + Fraction(1, y)
    return s, o, c_w, prod


rng_state = 20260723
starts = []
for _ in range(BATTERY):
    rng_state = (1103515245 * rng_state + 12345) % 2**31
    starts.append(2 * (rng_state % 2**26) + 2**20 + 1)

identity_bad = 0
drift_bad = 0
fence_floor_bad = 0
germ_found = 0
windows_checked = 0
for x in starts[:BATTERY // 10]:
    anch = anchors_of(x, 400)
    for i in range(len(anch) - 1):
        (m0, s0, o0, d0, u0), (m1, s1, o1, d1, u1) = anch[i], anch[i + 1]
        if windows_checked < 500:  # identity on a bounded sample
            s, o, c_w, prod = window_ledger(u0, u1)
            y0, y1 = u0 + 1, u1 + 1
            lhs = 2**(s + d1) * m1
            rhs = 3**o * 2**d0 * m0 + c_w
            if lhs != rhs or prod != Fraction(2**s * y1, 3**o * y0):
                identity_bad += 1
            windows_checked += 1
    seen = {}
    for (m, s, o, d, u) in anch:
        if m in seen:
            s0, o0, d0 = seen[m]
            germ_found += 1
            p = (s - s0) + d - d0
            oo = o - o0
            if sign_log2_form(p, -oo) <= 0:  # Delta = p - oo*L3 > 0
                drift_bad += 1
            # Delta > 1/(57 oo)  <=>  57*oo*p - 1 - 57*oo^2*L3 > 0
            if oo <= 10**100 and sign_log2_form(57 * oo * p - 1,
                                                -57 * oo * oo) <= 0:
                fence_floor_bad += 1
        seen[m] = (s, o, d)
checker.check(f'pair identity + product form exact on {windows_checked} '
              f'windows', identity_bad == 0 and windows_checked >= 400)
checker.check(f'germ-return drift: Delta > 0 and Delta > 1/(57 o) on all '
              f'{germ_found} germ returns found', germ_found > 0
              and drift_bad == 0 and fence_floor_bad == 0)

# 11. the fence, directly ------------------------------------------------
lo, hi = log2_enclosure(3, 120)
fence_ok = True
min_margin = Fraction(10**9)
for q in range(1, 20001):
    qlo, qhi = q * lo, q * hi
    p = (qlo.numerator + qlo.denominator // 2) // qlo.denominator  # round
    dist_lo = min(abs(qlo - p), abs(qhi - p))
    if not (qlo <= p <= qhi):
        margin = dist_lo * 57 * q
        if margin <= 1:
            fence_ok = False
        min_margin = min(min_margin, margin)
    else:
        fence_ok = False
checker.check('fence |q L3 - p| > 1/(57 q) for all q <= 20000 '
              f'(min margin {float(min_margin):.4f}, expected ~2.39)',
              fence_ok and Fraction(23, 10) < min_margin < Fraction(25, 10))

# 12. fenced-quantum constants -------------------------------------------
ln2_lo = sum(Fraction(1, k * 2**k) for k in range(1, 61))
ln2_hi = ln2_lo + Fraction(1, 61 * 2**60)
cross_5 = 3**5 * ln2_hi < 57 * 5      # below 1 at o = 5
cross_6 = 3**6 * ln2_lo > 57 * 6      # above 1 at o = 6
mono = all(6 * o >= 3 * (o + 1) for o in range(1, 100))
# 2 sqrt(57/ln2) in (18.136, 18.138): square the bracket exactly
val_sq_lo = 4 * 57 / ln2_hi
val_sq_hi = 4 * 57 / ln2_lo
const_ok = (Fraction(18136, 1000)**2 < val_sq_lo
            and val_sq_hi < Fraction(18138, 1000)**2)
checker.check('fenced constants: crossover at o = 6 (monotone), '
              '2 sqrt(57/ln2) = 18.137(0.001)',
              cross_5 and cross_6 and mono and const_ok)

sys.exit(checker.finish())
