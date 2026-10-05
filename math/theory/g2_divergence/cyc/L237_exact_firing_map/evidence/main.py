#!/usr/bin/env python3
"""Evidence for L237 (exact firing map).

What this checks
----------------
1. Certified continued fraction of delta = log2 3, fresh: ln 2 and
   ln 3 enclosed by the exact atanh series with proved geometric tail
   bounds, delta by interval division, partial quotients read off the
   enclosure (emitted only while both endpoints agree). Anchors: the
   head [1; 1, 1, 2, 2, 3, 1, 5, 2, 23], the degenerate q_0 = q_1 = 1,
   q_36 = 4242721909926539673, q_37 = 4640282259296926456, and the two
   rung coincidences a_37 = 1 (so s_35 = q_37) and a_39 = 1 (so
   s_37 = q_39 = 27444133206411171953 -- the ladder integer IS a
   convergent). The plateau pair sum s_43 = q_43 + q_44 =
   7941964418702608664581 is certified NOT a convergent denominator
   (semiconvergent). Independent cross-check of the delta enclosure
   against tools.log2_enclosure(3, .).
2. Structure preconditions: s_n strictly increasing over the certified
   range; n_req(m) >= 2 for every swept m (the closed form's index
   n_req - 1 is in range).
3. Closed-form table: X_fire(m) = ceil(m s_{n_req(m)-1} / ln 2)
   recomputed per swept row from the fresh CF (the ceil decided by
   interval agreement -- a disagreement raises, it never rounds) and
   checked against the pinned table integers (n_req and X_fire, all
   50 rows pinned); X_fire strictly increasing across the sweep.
4. Both-sides battery, DIRECT code path: Fire(X_fire(m), m) TRUE and
   Fire(X_fire(m) - 1, m) FALSE for every swept m, where Fire is the
   mechanism evaluation (n* by pair-sum threshold, rung q_{n*} against
   1.4784 delta^m) -- independent of the closed form used in leg 3.
5. Endpoints at X_0 = 2^71 - 1: X_fire(92) <= X_0 < X_fire(93); the
   direct fire set over the sweep is exactly {91, 92}.
6. Cascade at X* = 17233559145553948757361: the direct fire set over
   the sweep is exactly {91, ..., 97}, matching
   {m : X_fire(m) <= X*} (closed-form consistency); the stop ratio
   X*/X_fire(98) inside [0.9526, 0.9528] and the first-rung ratio
   X_fire(93)/X_0 inside [1.5594, 1.5596] (exact rationals).

Exact integer/Fraction arithmetic in every decided comparison; floats
never enter any decision. Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.25 s (--quick: enclosure width ~1e-60, sweep m = 91..105
plus spot rows 108, 121, 140), ~2.5 s (default = full: width ~1e-150,
sweep m = 91..140, the whole table).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, log2_enclosure

X0 = 2 ** 71 - 1
XSTAR = 17233559145553948757361
Q36 = 4242721909926539673
Q37 = 4640282259296926456
Q39 = 27444133206411171953
SEMI_S43 = 7941964418702608664581
BAND_CONST = Fraction(14784, 10 ** 4)  # SdW 2005 Thm 3(d) band constant
DELTA_HEAD = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23]

# The certified table of _proof.md sec 4: m -> (n_req(m), X_fire(m)).
TABLE = {
    91: (36, 609200610546956684043),
    92: (36, 615895122750769394857),
    93: (38, 3682196883689853745429),
    94: (38, 3721790398568239269573),
    95: (38, 3761383913446624793718),
    96: (39, 6959281685084000397613),
    97: (40, 10872345145840354577094),
    98: (41, 18088697898461615511276),
    99: (42, 29369793659148960010704),
    100: (43, 48124313239994825980883),
    101: (44, 1157241100859664103129552),
    102: (44, 1168698933541442955635786),
    103: (44, 1180156766223221808142019),
    104: (44, 1191614598905000660648252),
    105: (44, 1203072431586779513154485),
    106: (44, 1214530264268558365660718),
    107: (44, 1225988096950337218166951),
    108: (44, 1237445929632116070673185),
    109: (45, 6115173053636252933425708),
    110: (45, 6171275558715484611714018),
    111: (45, 6227378063794716290002327),
    112: (46, 283122116364863734519878463),
    113: (46, 285649992403835732149520235),
    114: (46, 288177868442807729779162007),
    115: (46, 290705744481779727408803779),
    116: (46, 293233620520751725038445551),
    117: (46, 295761496559723722668087323),
    118: (46, 298289372598695720297729095),
    119: (46, 300817248637667717927370867),
    120: (46, 303345124676639715557012639),
    121: (48, 912181100372271054466985613),
    122: (49, 30874346396635757114204894001),
    123: (49, 31127414809722935451206573460),
    124: (49, 31380483222810113788208252919),
    125: (49, 31633551635897292125209932378),
    126: (49, 31886620048984470462211611837),
    127: (49, 32139688462071648799213291296),
    128: (49, 32392756875158827136214970755),
    129: (49, 32645825288246005473216650214),
    130: (49, 32898893701333183810218329673),
    131: (51, 98799470136194785832505288655),
    132: (52, 165702298601923172949224083966),
    133: (53, 568189055018820846784419535358),
    134: (53, 572461153176857093752723441639),
    135: (53, 576733251334893340721027347920),
    136: (53, 581005349492929587689331254200),
    137: (55, 2823062601547510962150364928010),
    138: (55, 2843668897909171626107666861791),
    139: (55, 2864275194270832290064968795573),
    140: (56, 7458456987647329710941718429413),
}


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


# ------------------------------------------------ firing machinery

def target_iv(m, delta):
    """Interval enclosing target(m) = 1.4784 delta^m."""
    return iv_mul((BAND_CONST, BAND_CONST), iv_pow(delta, m))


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
    """DIRECT mechanism evaluation of Fire(X, m): compute n*(X, m) by
    the pair-sum threshold, then compare the rung q_{n*} against
    target(m). Independent of the closed form below."""
    rung = qs[n_star(x_floor, m, ln2, qs)]
    return not iv_lt(Fraction(rung), target_iv(m, delta))


def n_req(m, delta, qs):
    """Least n with q_n >= target(m), decided by interval comparison."""
    t = target_iv(m, delta)
    for n, q in enumerate(qs):
        if not iv_lt(Fraction(q), t):
            return n
    raise RuntimeError("n_req: certified CF range exhausted")


def x_fire(m, ln2, delta, qs):
    """CLOSED FORM: (n_req(m), X_fire(m)) with
    X_fire(m) = ceil(m s_{n_req(m)-1} / ln 2), the ceil decided by
    endpoint agreement of the interval m s / ln2 (raises otherwise --
    the never-a-tie clause makes agreement the generic case)."""
    nr = n_req(m, delta, qs)
    if nr < 1:
        raise RuntimeError(f"n_req(m={m}) < 1: closed form out of range")
    s = qs[nr - 1] + qs[nr]
    lo, hi = Fraction(m * s) / ln2[1], Fraction(m * s) / ln2[0]
    ceil_lo = -((-lo.numerator) // lo.denominator)
    ceil_hi = -((-hi.numerator) // hi.denominator)
    if ceil_lo != ceil_hi:
        raise Undecided(f"x_fire ceil undecided at m={m}")
    return nr, ceil_lo


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        "Verify L237: certified CF of delta, the closed-form firing "
        "table X_fire(m) against the pinned integers, the both-sides "
        "battery by direct mechanism evaluation, the X_0 endpoint fire "
        "set {91, 92}, and the X* cascade fire set {91..97}."
    ).parse_args()
    quick = arguments.quick
    digits = 60 if quick else 150
    sweep = (list(range(91, 106)) + [108, 121, 140]) if quick \
        else list(range(91, 141))

    checker = Checker()

    # --- leg 1: certified enclosures, the CF ladder, and the anchors
    ln2, delta = log_enclosures(digits)
    t_lo, t_hi = log2_enclosure(3, digits * 3)
    checker.check(
        "delta enclosure overlaps tools.log2_enclosure(3) (independent path)",
        not (delta[1] < t_lo or t_hi < delta[0]))
    quotients = certified_cf(*delta)
    _, qs = convergents(quotients)
    checker.check(
        f"certified quotient count {len(quotients)} covers the table "
        f"(need >= 60)", len(quotients) >= 60)
    checker.check(f"CF head is {DELTA_HEAD}",
                  quotients[:len(DELTA_HEAD)] == DELTA_HEAD)
    checker.check("degenerate head: q_0 = q_1 = 1", qs[0] == 1 and qs[1] == 1)
    checker.check("anchor q_36 = 4242721909926539673", qs[36] == Q36)
    checker.check("anchor q_37 = 4640282259296926456", qs[37] == Q37)
    checker.check("rung coincidence a_37 = 1: s_35 = q_35 + q_36 = q_37",
                  quotients[37] == 1 and qs[35] + qs[36] == Q37)
    checker.check("rung coincidence a_39 = 1: s_37 = q_39 = "
                  "27444133206411171953 (ladder integer IS a convergent)",
                  quotients[39] == 1 and qs[37] + qs[38] == qs[39] == Q39)
    checker.check("plateau pair sum s_43 = q_43 + q_44 = "
                  "7941964418702608664581, NOT a convergent denominator "
                  "(semiconvergent)",
                  qs[43] + qs[44] == SEMI_S43 and SEMI_S43 not in qs)

    # --- leg 2: structure preconditions
    checker.check(
        "s_n strictly increasing over the certified range",
        all(qs[n] + qs[n + 1] < qs[n + 1] + qs[n + 2]
            for n in range(len(qs) - 2)))

    # --- leg 3: closed-form table against the pinned integers
    computed = {m: x_fire(m, ln2, delta, qs) for m in sweep}
    checker.check(
        f"n_req(m) >= 2 for every swept m ({len(sweep)} rows)",
        all(nr >= 2 for nr, _ in computed.values()))
    checker.check(
        f"closed form reproduces the pinned table (n_req and X_fire) "
        f"on all {len(sweep)} swept rows",
        all(computed[m] == TABLE[m] for m in sweep))
    checker.check(
        "X_fire strictly increasing across the sweep",
        all(computed[a][1] < computed[b][1]
            for a, b in zip(sweep, sweep[1:])))

    # --- leg 4: both-sides battery, direct code path
    both_sides = all(
        fires(TABLE[m][1], m, ln2, delta, qs)
        and not fires(TABLE[m][1] - 1, m, ln2, delta, qs)
        for m in sweep)
    checker.check(
        f"both-sides battery on {len(sweep)} rows: Fire(X_fire(m), m) "
        f"and NOT Fire(X_fire(m) - 1, m), direct mechanism", both_sides)

    # --- leg 5: endpoints at X_0
    checker.check("X_fire(92) <= X_0 < X_fire(93)",
                  TABLE[92][1] <= X0 < TABLE[93][1])
    fire_set_x0 = {m for m in sweep if fires(X0, m, ln2, delta, qs)}
    checker.check(
        f"direct fire set at X_0 over the sweep is exactly {{91, 92}}",
        fire_set_x0 == {91, 92})

    # --- leg 6: cascade at X*
    fire_set_star = {m for m in sweep if fires(XSTAR, m, ln2, delta, qs)}
    checker.check(
        "direct fire set at X* over the sweep is exactly {91, ..., 97}",
        fire_set_star == set(range(91, 98)))
    checker.check(
        "closed-form consistency: {m : X_fire(m) <= X*} matches the "
        "direct fire set at X*",
        {m for m in sweep if TABLE[m][1] <= XSTAR} == fire_set_star)
    stop_ratio = Fraction(XSTAR, TABLE[98][1])
    checker.check(
        "cascade stop ratio X*/X_fire(98) inside [0.9526, 0.9528]",
        Fraction(9526, 10 ** 4) < stop_ratio < Fraction(9528, 10 ** 4))
    first_rung_ratio = Fraction(TABLE[93][1], X0)
    checker.check(
        "first cascade rung X_fire(93)/X_0 inside [1.5594, 1.5596]",
        Fraction(15594, 10 ** 4) < first_rung_ratio < Fraction(15596, 10 ** 4))

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
