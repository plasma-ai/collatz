#!/usr/bin/env python3
"""Evidence for L110 (deep-arrival dictionary).

What this checks
----------------
1. Depth-value lock (i) -- divisibility, 2^d <= |qn - r|, depth cap,
   value floor -- at every arrival event of depth >= 1 at the five
   phases of the -5 cycle along the full 27-orbit (exactly 294
   events), plus two pinned witnesses: value 94 arriving at -10 at
   depth 3, and n = 15099 (entry v_2(n + 5) = 8) whose offset-11
   value 57334 arrives at -10 at depth 13 with floor and cap exact.
2. Exact transport (ii) -- the identity 2^e n_{t'} = 3^a n_t + rho,
   the bounds 0 <= rho <= 2^e (3^a - 1)/2 with rho = 0 iff a = 0,
   and rho <= 3^a n_t whenever n_t >= 2^{e-1} -- at every prefix of
   the 27-orbit and of 15099's first 60 steps (171 prefixes) and on
   every consecutive-deep-arrival segment (depth >= 4) of the
   27-orbit (exactly 41 segments).
3. Ceilings (iii): (a) the segment certificate on all 41 deep
   segments; (b) the unconditional ceiling 2^{d+1} <=
   3^{a(t)+1} (q + |r|) n_0 at all 294 arrivals; the wedge-price
   integer certificates 3^8 = 6561 < 8192 = 2^13 and
   5^16 = 152587890625 > 34359738368 = 2^35; and the realized
   cousin contrast -- the 5x+1 C-orbit of 7 over 12000 odd steps
   keeps exact prefix odd-density inside [3/10, 9/25] at every
   2000-step checkpoint while its depth records at the germ -1 rise
   3 -> 16 in 4 strict records (the sequence 3, 9, 12, 16), every
   record inside the map-generic m = 5 ceiling.
4. Saturated increment (iii)(c) in exact integer form
   2^{d' + e} <= 2 (q' + |r'|) 3^a n_t on every deep segment with
   n_t >= 2^{e-1}, including 15099's 8 -> 13 jump (saturation
   s = 59); and the one-sidedness witness n = 2^50 + 1 with
   v_2(n + 5) = 1 (cap slack ~49 bits: value never forces depth).
5. Full mode only: the richer 5x+1 germ inventory (all realizable
   expanding cycle phases of period <= 6, including -1 and -1/3)
   sees exactly 6 strictly increasing depth records over the same
   12000 odd steps -- (1,7) (10,9) (36,12) (1724,13) (2653,14)
   (3149,16) -- to the same maximum depth 16.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s in --quick mode; ~0.3 s in full mode (the modes
differ only in check 5, the richer-inventory record sweep).
"""

import sys
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser, v2

# ------------------------------------------------------------- charter map


def c_int(n, m=3):
    """One charter step on an integer."""
    return n // 2 if n % 2 == 0 else m * n + 1


def c_rat(x, m=3):
    """One charter step on a rational with odd denominator."""
    if x.numerator % 2 == 0:
        return x / 2
    return m * x + 1


def v2x(x):
    """2-adic valuation of a nonzero int or Fraction (odd denom)."""
    if isinstance(x, Fraction):
        return v2(x.numerator)
    return v2(x)


def orbit_to_one(n, m=3):
    """Values, odd counts, even counts of the C-orbit of n down to 1."""
    vals, a, e = [n], [0], [0]
    while vals[-1] != 1:
        odd = vals[-1] % 2
        vals.append(c_int(vals[-1], m))
        a.append(a[-1] + odd)
        e.append(e[-1] + (1 - odd))
    return vals, a, e


def orbit_steps(n, steps, m=3):
    """Values, odd counts, even counts of the first `steps` C-steps."""
    vals, a, e = [n], [0], [0]
    for _ in range(steps):
        odd = vals[-1] % 2
        vals.append(c_int(vals[-1], m))
        a.append(a[-1] + odd)
        e.append(e[-1] + (1 - odd))
    return vals, a, e


def arrivals(vals, phases):
    """(t, z, d) events with d = v_2(vals[t] - z) >= 1, vals[t] > 0."""
    events = []
    for t, n in enumerate(vals):
        if n <= 0:
            continue
        for z in phases:
            if (n - z) % 2 == 0:
                events.append((t, z, v2(n - z)))
    return events


def transport(vals, a, e, t, tp):
    """(aa, ee, rho) of the segment t -> tp; identity holds by def."""
    aa, ee = a[tp] - a[t], e[tp] - e[t]
    rho = (1 << ee) * vals[tp] - 3 ** aa * vals[t]
    return aa, ee, rho


def transport_ok(vals, a, e, t, tp):
    aa, ee, rho = transport(vals, a, e, t, tp)
    if not 0 <= rho <= (1 << ee) * (3 ** aa - 1) // 2:
        return False
    if (rho == 0) != (aa == 0):
        return False
    if vals[t] >= (1 << ee) >> 1 and rho > 3 ** aa * vals[t]:
        return False
    return True


# ------------------------------------------------------ 5x+1 germ inventory


def word_data(bits, m):
    """(M, c) of the affine period map of a 01-tuple in word order."""
    M, c = Fraction(1), Fraction(0)
    for s in bits:
        if s == 1:
            M, c = m * M, m * c + 1
        else:
            M, c = M / 2, c / 2
    return M, c


def germ_inventory(m, max_p):
    """All phases of realizable expanding cycles of period <= max_p."""
    cycles = {}
    for p in range(2, max_p + 1):
        for bits in product((0, 1), repeat=p):
            if sum(bits) == 0:
                continue
            if any(bits[i] == 1 and bits[(i + 1) % p] == 1
                   for i in range(p)):
                continue
            M, c = word_data(bits, m)
            if M <= 1:
                continue
            x = c / (1 - M)
            if x.denominator % 2 == 0:
                continue
            z, ok = x, True
            for s in bits:
                if z.numerator % 2 != s:
                    ok = False
                    break
                z = c_rat(z, m)
            if not ok or z != x:
                continue
            pts, z = [], x
            for _ in range(p):
                pts.append(z)
                z = c_rat(z, m)
            cycles.setdefault(frozenset(pts), pts)
    return [pt for pts in cycles.values() for pt in pts]


# ------------------------------------------------------------------- main

arguments = evidence_parser(
    'Verify L110: depth-value lock, exact transport, depth ceilings '
    'with the wedge-price certificates, saturated increment with the '
    'one-sidedness witness, and the 5x+1 cousin contrast.').parse_args()
checker = Checker()

PHASES = [-5, -14, -7, -20, -10]  # the cycle of -5 under C

vals27, a27, e27 = orbit_to_one(27)
vals15099, a15099, e15099 = orbit_steps(15099, 60)

# 1. depth-value lock at every 27-orbit arrival + pinned witnesses
events = arrivals(vals27, PHASES)
ok = len(events) == 294
for t, z, d in events:
    n, P = vals27[t], -z
    ok = ok and (n - z) % (1 << d) == 0     # divisibility (q = 1)
    ok = ok and (1 << d) <= abs(n - z)      # lock 2^d <= |qn - r|
    ok = ok and (1 << d) <= n + P           # cap (q + |r|) n form, q = 1
    ok = ok and n >= (1 << d) - P           # floor n >= (2^d - P)/q
checker.check('(i) lock + cap + floor at all 294 arrival events of the '
              '27-orbit at the five -5-cycle phases', ok)

checker.check('(i) witness: value 94 arrives at -10 at depth 3, floor '
              'and cap exact', 94 in vals27 and v2(94 + 10) == 3
              and 94 >= (1 << 3) - 10 and (1 << 3) <= 94 + 10)
checker.check('(i) witness 15099: entry depth v_2(n + 5) = 8; offset-11 '
              'value 57334 arrives at -10 at depth 13, floor and cap',
              v2(15099 + 5) == 8 and vals15099[11] == 57334
              and v2(57334 + 10) == 13
              and 57334 >= (1 << 13) - 10 and (1 << 13) <= 57334 + 10)

# 2. exact transport on prefixes and deep segments
prefixes = ([(vals27, a27, e27, 0, t) for t in range(1, len(vals27))]
            + [(vals15099, a15099, e15099, 0, t) for t in range(1, 61)])
ok = len(prefixes) == 171
ok = ok and all(transport_ok(*p) for p in prefixes)
deep = [ev for ev in events if ev[2] >= 4]
segs = [(deep[i], deep[i + 1]) for i in range(len(deep) - 1)
        if deep[i][0] < deep[i + 1][0]]
ok = ok and len(segs) == 41
ok = ok and all(transport_ok(vals27, a27, e27, s[0], sp[0])
                for s, sp in segs)
checker.check('(ii) transport identity, rho bounds, and the saturated '
              'rho form on 171 prefixes and 41 deep segments', ok)

# 3a. segment certificate on the deep segments
ok = True
for (t, _z, _d), (tp, zp, dp) in segs:
    aa, ee, _ = transport(vals27, a27, e27, t, tp)
    bound = (1 + abs(zp)) * (3 ** aa * vals27[t]
                             + (1 << ee) * (3 ** aa - 1) // 2)
    ok = ok and (1 << (dp + ee)) <= bound
checker.check('(iii)(a) segment certificate on all 41 deep segments', ok)

# 3b. unconditional ceiling at every arrival
ok = all((1 << (d + 1)) <= 3 ** (a27[t] + 1) * (1 + abs(z)) * 27
         for t, z, d in events)
checker.check('(iii)(b) unconditional ceiling at all 294 arrivals', ok)

# 3c. wedge-price integer certificates
checker.check('(iii)(d) certificates: 3^8 = 6561 < 8192 = 2^13 and '
              '5^16 = 152587890625 > 34359738368 = 2^35',
              3 ** 8 == 6561 and 6561 < 8192 and 8192 == 2 ** 13
              and 5 ** 16 == 152587890625
              and 152587890625 > 34359738368 and 34359738368 == 2 ** 35)

# 3d. cousin contrast: 5x+1 orbit of 7, density band + depth records
x, t, a = 7, 0, 0
best, increases = v2(7 + 1), 0
ok = (1 << (best + 1)) <= 5 * 2 * 7      # (iii)(b), m = 5, at t = 0
while a < 12000:
    odd = x % 2
    x = c_int(x, m=5)
    a += odd
    t += 1
    if x % 2 == 1 and x > 0:
        d = v2(x + 1)
        if d > best:
            best = d
            increases += 1
            if (1 << (d + 1)) > 5 ** (a + 1) * 2 * 7:
                ok = False
    if t % 2000 == 0 and t >= 2000:
        if not (3 * t <= 10 * a and 25 * a <= 9 * t):
            ok = False
checker.check('(iii)(d) cousin contrast: 5x+1 orbit of 7 holds density '
              'in [3/10, 9/25] at every 2000-step checkpoint while depth '
              'records at -1 rise 3 -> 16 in 4 strict records '
              '(3, 9, 12, 16), every record inside the m = 5 ceiling',
              ok and best == 16 and increases == 3)

# 4a. saturated increment certificates
ok = True
for (t, _z, d), (tp, zp, dp) in segs:
    aa, ee, _ = transport(vals27, a27, e27, t, tp)
    if vals27[t] >= (1 << ee) >> 1:
        ok = ok and (1 << (dp + ee)) <= 2 * (1 + abs(zp)) * 3 ** aa \
            * vals27[t]
aa11, ee11 = a15099[11], e15099[11]
checker.check('(iii)(c) saturated increment on all deep segments; the '
              '15099 jump 8 -> 13 over (a, e) = (5, 6) at saturation '
              's = 59', ok and (aa11, ee11) == (5, 6)
              and (15099 + 5) // (1 << 8) == 59
              and (1 << (13 + ee11)) <= 2 * 11 * 3 ** aa11 * 15099)

# 4b. one-sidedness witness
n_huge = (1 << 50) + 1
checker.check('(iii)(c) one-sidedness witness: v_2(n + 5) = 1 at '
              'n = 2^50 + 1 -- value never forces depth',
              v2(n_huge + 5) == 1 and n_huge > (1 << 49))

# 5. full mode: richer 5x+1 inventory sees exactly 6 records to 16
if not arguments.quick:
    germs = germ_inventory(5, 6)
    ok = Fraction(-1) in germs and Fraction(-1, 3) in germs
    records, best = [], -1
    x, k_odd = 7, 0
    while k_odd < 12000:
        if x % 2 == 1:
            k_odd += 1
            d = max(v2x(x - g) for g in germs if x != g)
            if d > best:
                best = d
                records.append((k_odd, d))
        x = c_int(x, m=5)
    checker.check('cousin richer inventory (all expanding cycle phases '
                  'of period <= 6): exactly 6 strict records '
                  '(1,7) (10,9) (36,12) (1724,13) (2653,14) (3149,16)',
                  ok and records == [(1, 7), (10, 9), (36, 12),
                                     (1724, 13), (2653, 14), (3149, 16)])

sys.exit(checker.finish())
