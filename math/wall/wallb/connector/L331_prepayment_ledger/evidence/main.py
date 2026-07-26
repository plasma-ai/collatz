#!/usr/bin/env python3
"""Evidence for L331 (the pre-payment ledger).

What this checks
----------------
1. Cell constants and certificates: b = 3^19 - 2^30 = 88519643 > 0,
   gcd(a, b) = 1, v_2(a) = 2, the s = 7 identity 28b - a =
   -2^31 * 9, the door null pin v_2(a - 4b) = 3, the pre-payment
   horizon (3N - 6)/2 = 42 at N = 30, the LCD anatomy
   816 = lcm(24, 272) with weights 170 and 15, and the ceiling
   certificate 3^3 < 2^5 (also the growth-domination compare).
2. The certified shift-s evaluator (fresh implementation of the
   V1 stopping rule, shift-generic) against a horizon-capped
   evaluator on a ladder-heavy battery; the executed falsifier —
   the wrong stopping exponent 2 returns 6 < 7 on x = 133.
3. The ladder from (a, b) alone: rungs r_m = (-a b^{-1}) mod
   2^{30m+1}; r_1 == 2^31 - 28 (the entry price); every rung is an
   entry (== -28 mod 2^31); cores by two T-halvings equal r_m/4;
   the r_2 orbit has 19 odd steps in its first 30 and returns to
   the entry class at index 30 (the double-entry witness).
4. Lemma CP1: witness core pins v_2(x_2 + 7) == 29 and
   v_2(x_32 + 7) == 30 EXACT, D3_7 == 87 and 90 EXACT; the ramp
   floor toward both cores; the FULL slope-1 interior failure set
   == range(9, 29) (i = 9..28); doubling-ray ramp with equality at
   g = 0..11; the shift-5 control (no ramp on the same ray).
5. Lemma CP2: the ceiling 2^{D3_7} <= (x + 7)^3 on the ladder
   population and an odd sweep; tightness D3_7(2^v - 7) == 3v at
   v = 5..40; the exponent-2 control fails at v = 29; the funnel
   boundary — all 510 minimal preimage classes at g = 1..8, with
   transport verified by direct T-iteration and the floor
   (x + 7)^3 >= 2^{87 - 2g}.
6. Theorem FS: v_2(core_m + s) == v_2(4sb - a) - 2 for odd
   s <= 15 at m = 1..4 (where the constant sits below 30m - 1);
   the table (1, 2, 1, 29, 1, 2, 1, 3) at s = 1..15 odd; the
   spectrum sweep s <= 10^4 (full; 2000 quick): deep constants
   (> 3) exactly at s == 7 mod 16, and only s = 7 reads 29.
7. Corollary TG: countdown reads v_2(4b x_{2+30i} + a) at every
   core of the r_m orbits, m = 2..4 — exact values 61/31,
   92/62/32, 121/91/61/31, each >= 30(m - i) + 1; the
   perturbed-shift control (a + 4b reads < 91 at the m = 3 first
   core).
8. Theorem CC(iv): the cycle ledger at the r_2 witness — value
   bracket x_32^72 > x_2^72 2^8 and x_32^8 < x_2^8 2^1
   (Delta log2 x in (1/9, 1/8)); Delta D3 == 0, Delta D3_7 == +3;
   ledger shift == +45 LCD units; the s5 response at
   beta_7 = 5/272 POSITIVE at exponent 816, double-routed through
   an independent exact-rational evaluation.
9. Addendum PV: the CF spine of L3 (7 sign compares + the
   recurrence landing on (19, 12), (65, 41) with semiconvergents
   (27, 17), (46, 29)); the crossing bracket 3^17 < 2^27 and
   3^19 > 2^30; the absorption identity 13/8 - 5/136 == 27/17; the
   pair identity as a linear identity in c; the c-side certificate
   124^17 > 41^17 2^27; the bracket 30/19 < L3 < 27/17 < c; the
   controls (wrong side fails; 19/12 separates nothing); 46/29 and
   65/41 also separate; the minimality sweep q < 17.

Exact integer arithmetic only; every verdict is an integer (or
exact-rational) comparison. Deterministic. Exit 0 iff all checks
pass.

Runtime: ~0.1 s (--quick), ~0.3 s (default = full; full extends
the odd ceiling sweep to 10^5 and the FS spectrum sweep to 10^4).
"""

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# ------------------------------------------------------------ cell

A = 21805902836                    # (19, 30) cycle core x_per = -A/B
B = 3 ** 19 - 2 ** 30              # = 88519643, odd and positive
N = 30

# ------------------------------------------------------------- maps


def v2(n):
    return (n & -n).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit(x, n):
    xs = [x]
    for _ in range(n):
        xs.append(T(xs[-1]))
    return xs


def rung(m):
    """r_m = the residue of x_per = -A/B mod 2^{30m+1}: the unique
    positive representative of the cycle core's 2-adic class at
    ladder depth m."""
    mod = 1 << (N * m + 1)
    return (-A * pow(B, -1, mod)) % mod


# ------------------------------- certified shift-s order evaluator


def d3s(x, s, exp=3):
    """D3_s(x) = max_{k>=0}(3 v_2(T^k x + s) - 2k), exact sup.

    Stopping rule (Lemma V1's, shift-generic; re-proved as Lemma
    CP2 on this row): every future term sits under the ceiling
    3 log2(cur + s) - 2k, which decreases every step (even steps
    via (y + 2s)/2 <= y + s for y >= 0; odd steps via
    (3y + 1)/2 + s <= 3(y + s)/2 for s >= 1 and 3^19 < 2^31), so
    once 2^(best + 2k) >= (cur + s)^exp with exp = 3 no later term
    can win.  exp != 3 exists ONLY for the falsifier control.
    Raises on cap exhaustion (never returns a cap artifact)."""
    cap = 40 * (3 * x.bit_length() + 40)
    cur, k = x, 0
    best = 3 * v2(cur + s) - 2 * k
    for _ in range(cap):
        e = best + 2 * k
        if e >= 0 and (1 << e) >= (cur + s) ** exp:
            return best
        cur = T(cur)
        k += 1
        best = max(best, 3 * v2(cur + s) - 2 * k)
    raise RuntimeError('d3s cap exhausted (x ~ 2^%d, s = %d)'
                       % (x.bit_length(), s))


def d37(x, exp=3):
    return d3s(x, 7, exp=exp)


def d3(x):
    return d3s(x, 1)


def d37_capped(x, horizon):
    """Horizon-capped evaluator (no stopping rule) — the agreement
    control only."""
    best = 3 * v2(x + 7)
    cur = x
    for k in range(1, horizon + 1):
        cur = T(cur)
        best = max(best, 3 * v2(cur + 7) - 2 * k)
    return best


def word_affine(w):
    """T^g along parity word w as x -> (3^k x + c)/2^g: returns
    (k, c) with k = ones(w), composed step by step."""
    k, c = 0, 0
    for j, bit in enumerate(w):
        if bit:
            k += 1
            c = 3 * c + (1 << j)
    return k, c


def s5_sign_816(x0, xK, dd3, dd37):
    """Sign of 816 Delta log2 x + 170 Delta D3 + 15 Delta D3_7
    (the s5 response at beta_7 = 5/272 at denominator 816): one
    integer power comparison."""
    g = 170 * dd3 + 15 * dd37
    lhs, rhs = xK ** 816, x0 ** 816
    if g >= 0:
        lhs <<= g
    else:
        rhs <<= -g
    return (lhs > rhs) - (lhs < rhs)


def s5_sign_fraction(x0, xK, dd3, dd37):
    """The same sign through an independent exact-rational route."""
    q = Fraction(xK, x0) ** 816 * Fraction(2) ** (170 * dd3 + 15 * dd37)
    return (q > 1) - (q < 1)


# ------------------------------------------------------------- legs


def leg_constants(c):
    c.check('cell: b == 3^19 - 2^30 == 88519643 > 0 (odd) and '
            'gcd(a, b) == 1', B == 88519643 and B > 0 and B % 2 == 1
            and math.gcd(A, B) == 1)
    c.check('cell: v_2(a) == 2 (the core class 4 || x_per matches '
            'the -28 entry class, v_2(-28) = 2)', v2(A) == 2)
    c.check('cell: 28b - a == -2^31 * 9 (the s = 7 constant is '
            '31 - 2 == 29 == N - 1)', 28 * B - A == -(1 << 31) * 9
            and v2(4 * 7 * B - A) - 2 == 29)
    c.check('cell: door null pin v_2(a - 4b) == 3 (the '
            's6_residency_reader anchor-family null)',
            v2(A - 4 * B) == 3)
    c.check('horizon: (3N - 6)/2 == 42 at N == 30 (the ramp floor '
            '3(N-1) - 2g clears the odd floor 3 iff g <= 42)',
            (3 * N - 6) // 2 == 42
            and 3 * (N - 1) - 2 * 42 >= 3 > 3 * (N - 1) - 2 * 43)
    c.check('LCD: 816 == lcm(24, 272), 170 == 816 * 5/24, '
            '15 == 816 * 5/272', math.lcm(24, 272) == 816
            and 816 * 5 == 170 * 24 and 816 * 5 == 15 * 272)
    c.check('certs: 3^3 < 2^5 (the CP2 ceiling; also the '
            'growth-domination compare 3(L3 - 1) < 2) and '
            '3^19 < 2^31 (the stopping-rule decay)',
            3 ** 3 < 2 ** 5 and 3 ** 19 < 2 ** 31)


def leg_evaluator(c, quick):
    battery = [rung(1), rung(2), (1 << 29) - 7, 133, 27, 703,
               (1 << 25) * 11]
    if not quick:
        battery += [rung(3), (1 << 40) * 9 - 1]
    ok = all(d37(x) == d37_capped(x, 40 * (3 * x.bit_length() + 40))
             for x in battery)
    c.check('evaluator: certified d3s(., 7) == horizon-capped '
            'evaluator at the certified cap on a %d-member battery '
            '(rungs, floors, small odds, deep-v2 evens)'
            % len(battery), ok)
    ok5 = all(d3s(x, 5) == max(3 * v2(T_k + 5) - 2 * k
                               for k, T_k in enumerate(orbit(x, 400)))
              for x in (133, 703, 2 ** 20 + 1))
    c.check('evaluator: shift-generic rule agrees with a long '
            'horizon at s = 5 on a control battery (the rule is not '
            'shift-7-specific)', ok5)
    c.check('evaluator falsifier executed: the WRONG stopping '
            'exponent 2 returns 6 < 7 on x = 133 (the exponent is '
            'load-bearing)', d37(133, exp=2) == 6 and d37(133) == 7)


def leg_ladder(c):
    rungs = {m: rung(m) for m in (1, 2, 3, 4)}
    c.check('ladder: r_1 == 2^31 - 28 (the entry price '
            '2^{N+1} - 28)', rungs[1] == (1 << 31) - 28)
    c.check('ladder: every rung is an entry: r_m == -28 mod 2^31, '
            'm = 1..4', all(rungs[m] % (1 << 31) == (1 << 31) - 28
                            for m in (1, 2, 3, 4)))
    ok = all(T(T(rungs[m])) == rungs[m] // 4 for m in (1, 2, 3, 4))
    c.check('ladder: two T-halvings reach the odd core r_m / 4 at '
            'every rung (the entry class forces v_2 == 2)', ok
            and all((rungs[m] // 4) % 2 == 1 for m in (1, 2, 3, 4)))
    xs = orbit(rungs[2], 61)
    odd_steps = sum(x % 2 for x in xs[:30])
    c.check('witness: the r_2 orbit runs O == 19 odd steps in its '
            'first N == 30 and returns to the entry class at index '
            '30 (the double-entry cycle)', odd_steps == 19
            and xs[30] % (1 << 31) == (1 << 31) - 28)


def leg_ramp(c):
    xs = orbit(rung(2), 61)
    p2, p32 = v2(xs[2] + 7), v2(xs[32] + 7)
    c.check('CP1 witness pins: v_2(x_2 + 7) == 29 EXACT (the class '
            'pin N - 1) and v_2(x_32 + 7) == 30 EXACT (deeper than '
            'the class pin >= 29: witness data)',
            p2 == 29 and p32 == 30)
    d2, d32 = d37(xs[2]), d37(xs[32])
    c.check('CP1 witness order reads: D3_7(x_2) == 87 == 3(N - 1) '
            'and D3_7(x_32) == 90 == 3 * 30 EXACT (certified sups); '
            'germ(-1) contrast: D3 == 3 at both cores',
            d2 == 87 and d32 == 90
            and d3(xs[2]) == 3 and d3(xs[32]) == 3)
    c.check('CP1 ramp toward core 1 (i = 0..2): D3_7(x_i) >= '
            '87 - 2(2 - i)',
            all(d37(xs[i]) >= 87 - 2 * (2 - i) for i in range(3)))
    c.check('CP1 ramp toward core 2 (i = 0..32): D3_7(x_i) >= '
            '87 - 2(32 - i)',
            all(d37(xs[i]) >= 87 - 2 * (32 - i) for i in range(33)))
    slope1_fails = [i for i in range(33)
                    if d37(xs[i]) < 87 - (32 - i)]
    c.check('CP1 sharpness: the FULL slope-1 interior failure set '
            '== range(9, 29) (i = 9..28; the true decay rate is 2 '
            'per step, and slope-2 violations are NONE)',
            slope1_fails == list(range(9, 29)))
    r1 = rung(1)
    ray_ok, eq = True, []
    for g in range(41):
        val = d37((1 << g) * r1)
        target = 87 - 2 * (g + 2)
        if val < target:
            ray_ok = False
        if val == target:
            eq.append(g)
    c.check('CP1 doubling-ray ramp (g = 0..40): D3_7(2^g r_1) >= '
            '87 - 2(g + 2), with EQUALITY at g = 0..11 (the ramp '
            'is attained)', ray_ok
            and all(g in eq for g in range(12)))
    c.check('CP1 shift-5 control: no ramp at g = 10 on the same '
            'ray (the pre-payment is the second germ\'s, not '
            'shift-generic)',
            d3s((1 << 10) * r1, 5) < 87 - 2 * 12)


def leg_ceiling(c, quick):
    pop = [rung(m) for m in (1, 2, 3, 4)] + orbit(rung(2), 61)
    ok = all((1 << max(d37(x), 0)) <= (x + 7) ** 3 for x in pop)
    c.check('CP2 ceiling 2^{D3_7} <= (x + 7)^3 on the ladder '
            'population (%d members: rungs m = 1..4 + the r_2 '
            'orbit)' % len(pop), ok)
    top = 20001 if quick else 100000
    c.check('CP2 ceiling on the odd sweep x < %d' % top,
            all((1 << d37(x)) <= (x + 7) ** 3
                for x in range(1, top, 2)))
    c.check('CP2 tightness: D3_7(2^v - 7) == 3v EXACT, v = 5..40 '
            '(the k = 0 read meets the ceiling)',
            all(d37((1 << v) - 7) == 3 * v for v in range(5, 41)))
    c.check('CP2 control: the exponent-2 ceiling fails at v = 29 '
            '(2^{3v} > (2^v)^2: the cube is load-bearing)',
            (1 << d37((1 << 29) - 7)) > ((1 << 29)) ** 2)
    n_classes, transport_ok, floor_ok = 0, True, True
    for g in range(1, 9):
        mod = 1 << (29 + g)
        for bits in range(1 << g):
            w = [(bits >> j) & 1 for j in range(g)]
            k, cw = word_affine(w)
            x = (pow(3, -k, mod) * (-7 * (1 << g) - cw)) % mod
            if x == 0:
                x = mod
            y = x
            for j in range(g):
                if (y % 2) != w[j]:
                    transport_ok = False
                y = T(y)
            if v2(y + 7) < 29:
                transport_ok = False
            if (x + 7) ** 3 < (1 << (87 - 2 * g)):
                floor_ok = False
            n_classes += 1
    c.check('CP2 funnel transport: every one of the %d minimal '
            'preimage classes (g = 1..8) realizes its parity word '
            'and reads depth >= 29 at step g (direct T-iteration)'
            % n_classes, transport_ok and n_classes == 510)
    c.check('CP2 funnel floor: (x + 7)^3 >= 2^{87 - 2g} at the '
            'minimal member of every boundary class', floor_ok)


def leg_constancy(c, quick):
    cores = {m: rung(m) // 4 for m in (1, 2, 3, 4)}
    table, ok = [], True
    for s in (1, 3, 5, 7, 9, 11, 13, 15):
        pred = v2(4 * s * B - A) - 2
        table.append((s, pred))
        for m in (1, 2, 3, 4):
            read = v2(cores[m] + s)
            if pred < 30 * m - 1:
                ok = ok and read == pred
            else:
                ok = ok and read >= min(pred, 30 * m - 1)
    c.check('FS: v_2(core_m + s) == v_2(4sb - a) - 2, constant '
            'over m = 1..4 at every odd s <= 15 (where the '
            'constant sits below 30m - 1)', ok)
    c.check('FS table: s = 1, 3, 5, 7, 9, 11, 13, 15 read '
            '1, 2, 1, 29, 1, 2, 1, 3 (s = 7 alone is deep, == '
            'N - 1 == the entry read)',
            table == [(1, 1), (3, 2), (5, 1), (7, 29), (9, 1),
                      (11, 2), (13, 1), (15, 3)])
    top = 2000 if quick else 10000
    a4 = A // 4
    deep = [s for s in range(1, top + 1)
            if v2(s * B - a4) > 3]
    c.check('FS spectrum sweep s <= %d: constants > 3 exactly at '
            's == 7 mod 16 (the 2-adic approximants of a/(4b)), '
            'and only s = 7 reads 29 (all other deep constants '
            '< 29)' % top,
            deep == [s for s in range(1, top + 1) if s % 16 == 7]
            and [s for s in deep if v2(s * B - a4) >= 29] == [7]
            and max(v2(s * B - a4) for s in deep if s != 7) < 29)


def leg_countdown(c):
    vals, ok = [], True
    for m in (2, 3, 4):
        xs = orbit(rung(m), 30 * m)
        for i in range(m):
            read = v2(4 * B * xs[2 + 30 * i] + A)
            vals.append(read)
            ok = ok and read >= 30 * (m - i) + 1
    c.check('TG countdown: v_2(4b x + a) at every core of the r_m '
            'orbits (m = 2..4, computed orbit points) reads >= '
            '30(m - i) + 1', ok)
    c.check('TG exact reads: 61/31 (m = 2), 92/62/32 (m = 3), '
            '121/91/61/31 (m = 4) — a near-exact countdown in '
            'steps of 30',
            vals == [61, 31, 92, 62, 32, 121, 91, 61, 31])
    x = orbit(rung(3), 2)[2]
    c.check('TG perturbed-shift control: the wrong-core shift '
            'a + 4b reads < 91 at the m = 3 first core (the '
            'countdown is core-specific)',
            v2(4 * B * x + A + 4 * B) < 91)


def leg_ledger(c):
    xs = orbit(rung(2), 61)
    x2, x32 = xs[2], xs[32]
    c.check('CC(iv) value bracket: x_32^72 > x_2^72 2^8 and '
            'x_32^8 < x_2^8 2^1 (Delta log2 x in (1/9, 1/8), one '
            'tight period 19 L3 - 30)',
            x32 ** 72 > x2 ** 72 * 2 ** 8
            and x32 ** 8 < x2 ** 8 * 2)
    dd3 = d3(x32) - d3(x2)
    dd37 = d37(x32) - d37(x2)
    e = 170 * dd3 + 15 * dd37
    c.check('CC(iv) order ledger: Delta D3 == 0 and Delta D3_7 == '
            '+3 (87 -> 90); ledger shift 170 dD3 + 15 dD3_7 == +45 '
            'LCD-816 units', dd3 == 0 and dd37 == 3 and e == 45)
    s_int = s5_sign_816(x2, x32, dd3, dd37)
    s_frac = s5_sign_fraction(x2, x32, dd3, dd37)
    c.check('CC(iv) s5 cycle response POSITIVE at beta_7 = 5/272 '
            '(816-LCD integer compare): the double-entry cycle '
            'moves s5 UP — no residency tax', s_int > 0)
    c.check('CC(iv) double route: the integer-shift comparison and '
            'the exact-rational route agree', s_int == s_frac)


def leg_pivot(c):
    c.check('PV CF signs: the 7 convergent-side compares of L3 '
            '(1, 2, 3/2, 8/5, 19/12, 65/41, 84/53 alternate)',
            3 > 2 and 3 < 4 and 3 ** 2 > 2 ** 3 and 3 ** 5 < 2 ** 8
            and 3 ** 12 > 2 ** 19 and 3 ** 41 < 2 ** 65
            and 3 ** 53 > 2 ** 84)
    terms = [1, 1, 1, 2, 2, 3]
    ps, qs = [0, 1], [1, 0]
    for a_k in terms:
        ps.append(a_k * ps[-1] + ps[-2])
        qs.append(a_k * qs[-1] + qs[-2])
    conv = list(zip(ps[2:], qs[2:]))
    semi = [(j * ps[-2] + ps[-3], j * qs[-2] + qs[-3])
            for j in (1, 2)]
    c.check('PV spine: the recurrence on the certified terms lands '
            'the convergents at (19, 12) and (65, 41) and the '
            'semiconvergents between them at (27, 17) and (46, 29) '
            '— 27/17 is the first upper semiconvergent past 8/5',
            conv[4] == (19, 12) and conv[5] == (65, 41)
            and semi == [(27, 17), (46, 29)])
    c.check('PV crossing bracket: (17, 27) subcritical (3^17 < '
            '2^27) and (19, 30) supercritical (3^19 > 2^30)',
            3 ** 17 < 2 ** 27 and 3 ** 19 > 2 ** 30)
    c.check('PV absorption identity 13/8 - 5/136 == 27/17 EXACT',
            Fraction(13, 8) - Fraction(5, 136) == Fraction(27, 17))
    c.check('PV pair identity: 27(2c - 3) - 3c == 3(17c - 27) as a '
            'linear identity in c (both sides 51c - 81)',
            (27 * 2 - 3, 27 * (-3)) == (3 * 17, 3 * (-27)))
    c.check('PV c-side certificate: 124^17 > 41^17 2^27 (27/17 < '
            'c, pure integer arithmetic, no realizer needed)',
            124 ** 17 > 41 ** 17 * 2 ** 27)
    c.check('PV bracket 30/19 < L3 < 27/17 < c by three integer '
            'power compares', 3 ** 19 > 2 ** 30 and 3 ** 17 < 2 ** 27
            and 124 ** 17 > 41 ** 17 * 2 ** 27)
    c.check('PV controls: the wrong side 3^17 > 2^27 fails; c > '
            '19/12 too (124^12 > 41^12 2^19: 19/12 sits below both '
            'and separates nothing)',
            not (3 ** 17 > 2 ** 27)
            and 124 ** 12 > 41 ** 12 * 2 ** 19)
    c.check('PV 46/29 and 65/41 also separate L3 from c (3^29 < '
            '2^46 with 124^29 > 41^29 2^46; 3^41 < 2^65 with '
            '124^41 > 41^41 2^65): 27/17 is canonical by '
            'MINIMALITY, not uniqueness',
            3 ** 29 < 2 ** 46 and 124 ** 29 > 41 ** 29 * 2 ** 46
            and 3 ** 41 < 2 ** 65
            and 124 ** 41 > 41 ** 41 * 2 ** 65)
    ok = True
    for q in range(1, 17):
        p = 1
        while 2 ** p <= 3 ** q:
            p += 1
        if 41 ** q * 2 ** p < 124 ** q:
            ok = False
    c.check('PV minimality sweep: for every q < 17 the least p '
            'with p/q > L3 fails p/q < c — no rational with '
            'denominator < 17 lies in (L3, c)', ok)


def main():
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    quick = args.quick
    c = Checker()
    leg_constants(c)
    leg_evaluator(c, quick)
    leg_ladder(c)
    leg_ramp(c)
    leg_ceiling(c, quick)
    leg_constancy(c, quick)
    leg_countdown(c)
    leg_ledger(c)
    leg_pivot(c)
    return c.finish()


if __name__ == '__main__':
    sys.exit(main())
