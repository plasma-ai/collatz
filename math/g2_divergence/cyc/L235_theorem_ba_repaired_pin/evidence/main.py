#!/usr/bin/env python3
"""Evidence for L235 (Theorem BA repaired pin).

What this checks
----------------
1. Certified continued fraction of delta = log2 3, fresh: ln 2 and
   ln 3 are enclosed by the exact alternating-free atanh series
   (ln 2 = 2 atanh(1/3), ln 3 = 2 atanh(1/2)) with proved geometric
   tail bounds, delta = ln 3 / ln 2 by interval division, and the
   partial quotients are read off the enclosure (a quotient is
   certified only while both interval endpoints agree on it). The
   head [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, ...] and the degenerate
   q_0 = q_1 = 1 are asserted, the anchor convergents
   q_37 = 4640282259296926456 and q_39 = 27444133206411171953 are
   reproduced, a_39 = 1 settles the ladder-integer provenance
   (q_39 = q_37 + q_38 = s_37, a convergent AND a pair sum), and the
   independent enclosure is cross-checked against
   tools.log2_enclosure(3, .).
2. Lemma CF1 instance battery: 1/s_n < |q_n delta - p_n| < 1/q_{n+1}
   and side alternation (p_n - q_n delta > 0 iff n odd) at every
   certified index up to the battery depth.
3. Theorem BA batteries: EXACT on sqrt(2) (every 1 <= q < q_{n+1},
   best p, decided by integer-square comparison -- no enclosures),
   and enclosure-certified on delta itself (best p at every
   1 <= q < q_{n+1} for the battery range of n).
4. s_n strictly increasing over the certified range, and
   n*(X_0, 92) = 37 at X_0 = 2^71 - 1: s_36 below the threshold
   X_0 ln 2 / 92, s_37 above it, decided by interval comparison
   (undecided comparisons raise, they never round).
5. The headline instance: 92 q_37 = 426905967855317233952 exceeds
   K_ceil(92) = 1.4784 * 92 * delta^92, whose certified enclosure is
   inside [3.4302597e20, 3.4302598e20]; firing ratio inside
   [1.2444, 1.2446]. Non-firing at m = 93:
   93 q_37 = 431546250114614160408 < K_ceil(93), ratio inside
   [0.7851, 0.7853].
6. Fire set on the band head: Fire(X_0, m) iff q_{n*(X_0, m)} >=
   1.4784 delta^m, evaluated for m = 91..140 (full) / 91..99
   (--quick); the fire set is exactly {91, 92} -- so among rows not
   already excluded by Hercher's m <= 91 theorem, exactly m = 92.
7. Twin kill-test: the three realized 3n-1 cycles (minima 1, 5, 17)
   are walked exactly under the (3, -1) Syracuse map; each has
   3^K > 2^A (integer comparison, so Lambda < 0: the C4 anchor side
   is unavailable), block count m in {1, 2} (outside the C7 band),
   the 17-cycle's blocks are (k, l) = (4, 1), (3, 3) with signs
   (-, +) (sign-mixed) by integer power comparison, and the mirrored
   vacuity holds: at trivial floor X = 1, n* = 0, rung q_0 = 1, and
   K >= m on all three cycles -- the floor and band hypotheses are
   load-bearing.

Exact integer/Fraction arithmetic in every decided comparison; floats
never enter any decision. Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick, enclosure width ~1e-60, BA battery to n = 6,
fire sweep 91..99), ~1 s (default = full: width ~1e-150, >= 100
certified partial quotients, BA battery to n = 8, fire sweep 91..140).
"""

import sys
from fractions import Fraction
from math import isqrt

from tools import Checker, evidence_parser, log2_enclosure

X0 = 2 ** 71 - 1
Q37 = 4640282259296926456
Q39 = 27444133206411171953
BAND_CONST = Fraction(14784, 10 ** 4)  # SdW 2005 Thm 3(d) band constant
DELTA_HEAD = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23]


# ------------------------------------------------- interval primitives

class Undecided(Exception):
    """An interval comparison that cannot be decided at this width."""


def iv_lt(a, b):
    """Decide a < b for intervals/exact values (exact = (x, x))."""
    alo, ahi = a if isinstance(a, tuple) else (a, a)
    blo, bhi = b if isinstance(b, tuple) else (b, b)
    if ahi < blo:
        return True
    if alo > bhi:
        return False
    raise Undecided(f"iv_lt undecided: {float(ahi)} vs {float(blo)}")


def iv_mul(a, b):
    """Product of positive intervals."""
    return (a[0] * b[0], a[1] * b[1])


def iv_div(a, b):
    """Quotient of positive intervals."""
    return (a[0] / b[1], a[1] / b[0])


def iv_pow(a, k):
    """k-th power of a positive interval."""
    return (a[0] ** k, a[1] ** k)


def iv_abs(a):
    """Absolute value of an interval with decided sign."""
    if a[0] > 0:
        return a
    if a[1] < 0:
        return (-a[1], -a[0])
    raise Undecided("iv_abs: interval contains 0")


# ------------------------------------------ certified log enclosures

def atanh_enclosure(inv, terms):
    """Certified (lo, hi) for atanh(1/inv), inv >= 2: exact partial
    sum of sum z^(2k+1)/(2k+1) plus the geometric tail bound
    z^(2T+1) / ((2T+1)(1 - z^2))."""
    z = Fraction(1, inv)
    z2 = z * z
    total, zpow = Fraction(0), z
    for k in range(terms):
        total += zpow / (2 * k + 1)
        zpow *= z2
    tail = zpow / ((2 * terms + 1) * (1 - z2))
    return (total, total + tail)


def log_enclosures(digits):
    """(ln2, delta) interval pair certified to ~1e-digits."""
    # z = 1/3: width ~ 3^-(2T+1); z = 1/2: width ~ 2^-(2T+1)
    ln2 = tuple(2 * x for x in atanh_enclosure(3, digits * 11 // 10))
    ln3 = tuple(2 * x for x in atanh_enclosure(2, digits * 17 // 10))
    return ln2, iv_div(ln3, ln2)


# ------------------------------------------- certified CF expansion

def certified_cf(lo, hi):
    """Partial quotients certified by the enclosure: emit while both
    endpoints share the same integer part."""
    quotients = []
    while True:
        fl, fh = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if fl != fh:
            return quotients
        quotients.append(fl)
        lo, hi = 1 / (hi - fh), 1 / (lo - fl)


def convergents(quotients):
    """(p_n, q_n) lists from the quotient list."""
    ps, qs = [], []
    p_prev, q_prev, p_cur, q_cur = 1, 0, quotients[0], 1
    ps.append(p_cur)
    qs.append(q_cur)
    for a in quotients[1:]:
        p_prev, p_cur = p_cur, a * p_cur + p_prev
        q_prev, q_cur = q_cur, a * q_cur + q_prev
        ps.append(p_cur)
        qs.append(q_cur)
    return ps, qs


# --------------------------------------------- Theorem BA batteries

def sqrt2_abs_cmp(a, b, c, d):
    """Exact sign of |a sqrt2 - b| - |c sqrt2 - d| via squares:
    compares (2a^2 + b^2) - 2ab sqrt2 with (2c^2 + d^2) - 2cd sqrt2."""
    u = (2 * a * a + b * b) - (2 * c * c + d * d)
    v = 2 * a * b - 2 * c * d  # coefficient of sqrt2, subtracted
    # sign of u - v sqrt2
    if v == 0:
        return (u > 0) - (u < 0)
    if u <= 0 < v:
        return -1
    if v < 0 <= u:
        return 1
    # u, v same strict sign: compare u^2 with 2 v^2
    if u > 0:
        return (u * u > 2 * v * v) - (u * u < 2 * v * v)
    return (2 * v * v > u * u) - (2 * v * v < u * u)


def check_ba_sqrt2(checker, depth):
    """Theorem BA exactly on sqrt(2): for n = 1..depth, every
    1 <= q < q_{n+1} with its best p has |q sqrt2 - p| >=
    |q_n sqrt2 - p_n| (equality only at (p_n, q_n))."""
    quotients = [1] + [2] * (depth + 2)
    ps, qs = convergents(quotients)
    violations = 0
    for n in range(1, depth + 1):
        for q in range(1, qs[n + 1]):
            fl = isqrt(2 * q * q)  # floor(q sqrt2)
            p = fl if sqrt2_abs_cmp(q, fl, q, fl + 1) <= 0 else fl + 1
            if (p, q) == (ps[n], qs[n]):
                continue
            if sqrt2_abs_cmp(q, p, qs[n], ps[n]) < 0:
                violations += 1
    checker.check(
        f"Theorem BA exact on sqrt(2), n = 1..{depth}: no violations",
        violations == 0)


def check_ba_delta(checker, delta, ps, qs, depth):
    """Theorem BA on delta by enclosure: for n = 1..depth, every
    1 <= q < q_{n+1} with its best p has |q delta - p| >
    |q_n delta - p_n| unless (p, q) = (p_n, q_n)."""
    violations = 0
    for n in range(1, depth + 1):
        rn = iv_abs((qs[n] * delta[0] - ps[n], qs[n] * delta[1] - ps[n]))
        for q in range(1, qs[n + 1]):
            mid = q * (delta[0] + delta[1]) / 2
            p = int(mid) if mid - int(mid) < Fraction(1, 2) else int(mid) + 1
            if (p, q) == (ps[n], qs[n]):
                continue
            err = iv_abs((q * delta[0] - p, q * delta[1] - p))
            if iv_lt(err, rn):
                violations += 1
    checker.check(
        f"Theorem BA on delta by enclosure, n = 1..{depth}: no violations",
        violations == 0)


# ------------------------------------------------ firing machinery

def n_star(x_floor, m, ln2, qs):
    """Least n with s_n = q_n + q_{n+1} > X ln2 / m, decided by
    interval comparison against the integer pair sums."""
    threshold = iv_div(iv_mul((Fraction(x_floor), Fraction(x_floor)), ln2),
                       (Fraction(m), Fraction(m)))
    for n in range(len(qs) - 1):
        s_n = qs[n] + qs[n + 1]
        if iv_lt(threshold, (Fraction(s_n), Fraction(s_n))):
            return n
    raise RuntimeError("n_star: certified CF range exhausted")


def fires(x_floor, m, ln2, delta, qs):
    """Fire(X, m): q_{n*(X, m)} >= 1.4784 delta^m, decided."""
    rung = qs[n_star(x_floor, m, ln2, qs)]
    ceil_per_m = iv_mul((BAND_CONST, BAND_CONST), iv_pow(delta, m))
    return not iv_lt((Fraction(rung), Fraction(rung)), ceil_per_m)


# ------------------------------------------------------- twin walk

def twin_cycle(seed):
    """Walk the (3, -1) Syracuse cycle from an odd seed: returns
    (odds, valuations) with odds[i+1] = (3 odds[i] - 1) / 2^vs[i]."""
    odds, vs = [seed], []
    n = seed
    while True:
        m = 3 * n - 1
        v = 0
        while m % 2 == 0:
            m //= 2
            v += 1
        vs.append(v)
        if m == seed:
            return odds, vs
        odds.append(m)
        n = m


def twin_blocks(vs):
    """Min-to-min blocks: boundaries fall after each odd step with
    valuation >= 2 (the descent steps); returns [(k_b, l_b)] with
    l_b = v_last - 1. A cycle with no descent step is one block."""
    blocks, k = [], 0
    for v in vs:
        k += 1
        if v >= 2:
            blocks.append((k, v - 1))
            k = 0
    if k or not blocks:
        # wrap the trailing ascent run onto the first block
        if blocks:
            k0, l0 = blocks[0]
            blocks[0] = (k + k0, l0)
        else:
            blocks = [(k, vs[-1] - 1)]
    return blocks


def check_twin(checker, ln2, qs):
    """Leg 7: the twin kill-test."""
    stats = {}
    for seed in (1, 5, 17):
        odds, vs = twin_cycle(seed)
        checker.check(
            f"twin {seed}-cycle walked exactly: {len(odds)} odd values, "
            f"closure in integers", odds[0] == seed)
        big_k, big_a = len(vs), sum(vs)
        blocks = twin_blocks(vs)
        stats[seed] = (big_k, big_a, blocks)
        checker.check(
            f"twin {seed}-cycle: 3^K > 2^A exactly (K={big_k}, A={big_a})",
            3 ** big_k > 2 ** big_a)
        checker.check(
            f"twin {seed}-cycle: m = {len(blocks)} outside the band [91, 515619]",
            not 91 <= len(blocks) <= 515619)
        checker.check(
            f"twin {seed}-cycle: mirrored bound K >= m at trivial floor",
            big_k >= len(blocks))
    checker.check("twin 1-cycle: K = 1, single block",
                  stats[1][0] == 1 and len(stats[1][2]) == 1)
    checker.check("twin 5-cycle: blocks [(2, 1)] (all-lower single block)",
                  stats[5][2] == [(2, 1)])
    checker.check("twin 17-cycle: blocks [(4, 1), (3, 3)]",
                  stats[17][2] == [(4, 1), (3, 3)])
    sign41 = 2 ** (4 + 1) - 3 ** 4  # Lambda sign of block (4, 1)
    sign33 = 2 ** (3 + 3) - 3 ** 3  # Lambda sign of block (3, 3)
    checker.check("twin 17-cycle: block signs (-, +) -- sign-mixed",
                  sign41 < 0 < sign33)
    # mirrored vacuity: trivial floor gives n* = 0, rung q_0 = 1
    checker.check("mirrored vacuity: n*(1, m) = 0 and q_0 = 1 for m = 1, 2",
                  all(n_star(1, m, ln2, qs) == 0 for m in (1, 2))
                  and qs[0] == 1)


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        "Verify L235: certified CF of delta, Theorem BA batteries, the "
        "headline firing comparison at (92, 2^71 - 1), non-firing at "
        "m = 93, the band-head fire set, and the twin kill-test."
    ).parse_args()
    quick = arguments.quick
    digits = 60 if quick else 150
    ba_depth = 6 if quick else 8
    cf_battery_depth = 25 if quick else 40
    band_head_top = 99 if quick else 140

    checker = Checker()

    # --- leg 1: certified enclosures and the CF ladder
    ln2, delta = log_enclosures(digits)
    t_lo, t_hi = log2_enclosure(3, digits * 3)
    checker.check(
        "delta enclosure overlaps tools.log2_enclosure(3) (independent path)",
        not (delta[1] < t_lo or t_hi < delta[0]))
    quotients = certified_cf(*delta)
    ps, qs = convergents(quotients)
    checker.check(
        f"certified quotient count {len(quotients)} sufficient",
        len(quotients) >= (45 if quick else 100))
    checker.check(f"CF head is {DELTA_HEAD}",
                  quotients[:len(DELTA_HEAD)] == DELTA_HEAD)
    checker.check("degenerate head: q_0 = q_1 = 1", qs[0] == 1 and qs[1] == 1)
    checker.check("anchor q_37 = 4640282259296926456", qs[37] == Q37)
    checker.check("anchor q_39 = 27444133206411171953", qs[39] == Q39)
    checker.check("a_39 = 1: the ladder integer is convergent AND pair sum "
                  "(q_39 = q_37 + q_38 = s_37)",
                  quotients[39] == 1 and qs[39] == qs[37] + qs[38])

    # --- leg 2: Lemma CF1 instances
    cf1_ok = True
    for n in range(cf_battery_depth):
        residue = (qs[n] * delta[0] - ps[n], qs[n] * delta[1] - ps[n])
        side_ok = (residue[1] < 0) if n % 2 else (residue[0] > 0)
        r_abs = iv_abs(residue)
        s_n = qs[n] + qs[n + 1]
        cf1_ok &= side_ok
        cf1_ok &= iv_lt((Fraction(1, s_n), Fraction(1, s_n)), r_abs)
        cf1_ok &= iv_lt(r_abs, (Fraction(1, qs[n + 1]), Fraction(1, qs[n + 1])))
    checker.check(
        f"Lemma CF1 instances (sides + 1/s_n < |r_n| < 1/q_n+1), "
        f"n = 0..{cf_battery_depth - 1}", cf1_ok)

    # --- leg 3: Theorem BA batteries
    check_ba_sqrt2(checker, ba_depth)
    check_ba_delta(checker, delta, ps, qs, ba_depth)

    # --- leg 4: s_n strictly increasing; n*(X_0, 92) = 37
    checker.check(
        "s_n strictly increasing over the certified range",
        all(qs[n] + qs[n + 1] < qs[n + 1] + qs[n + 2]
            for n in range(len(qs) - 2)))
    checker.check("n*(X_0, 92) = 37", n_star(X0, 92, ln2, qs) == 37)

    # --- leg 5: headline comparison and the m = 93 non-firing
    k_ceil_92 = iv_mul((Fraction(92) * BAND_CONST,) * 2, iv_pow(delta, 92))
    headline = 92 * Q37
    checker.check("92 q_37 = 426905967855317233952",
                  headline == 426905967855317233952)
    checker.check("headline fires: 92 q_37 > K_ceil(92)",
                  iv_lt(k_ceil_92, Fraction(headline)))
    checker.check(
        "K_ceil(92) inside [3.4302597e20, 3.4302598e20]",
        34302597 * 10 ** 13 < k_ceil_92[0]
        and k_ceil_92[1] < 34302598 * 10 ** 13)
    ratio_92 = iv_div((Fraction(headline),) * 2, k_ceil_92)
    checker.check("firing ratio inside [1.2444, 1.2446]",
                  Fraction(12444, 10 ** 4) < ratio_92[0]
                  and ratio_92[1] < Fraction(12446, 10 ** 4))
    k_ceil_93 = iv_mul((Fraction(93) * BAND_CONST,) * 2, iv_pow(delta, 93))
    non_headline = 93 * Q37
    checker.check("93 q_37 = 431546250114614160408",
                  non_headline == 431546250114614160408)
    checker.check("m = 93 does NOT fire: 93 q_37 < K_ceil(93)",
                  iv_lt(Fraction(non_headline), k_ceil_93))
    ratio_93 = iv_div((Fraction(non_headline),) * 2, k_ceil_93)
    checker.check("non-firing ratio inside [0.7851, 0.7853]",
                  Fraction(7851, 10 ** 4) < ratio_93[0]
                  and ratio_93[1] < Fraction(7853, 10 ** 4))

    # --- leg 6: fire set on the band head
    fire_set = {m for m in range(91, band_head_top + 1)
                if fires(X0, m, ln2, delta, qs)}
    checker.check(
        f"fire set at X_0 within m = 91..{band_head_top} is exactly "
        f"{{91, 92}}", fire_set == {91, 92})

    # --- leg 7: twin kill-test
    check_twin(checker, ln2, qs)

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
