#!/usr/bin/env python3
"""Grader's independent certificates for L610's numeric claims and exact displays.

Grader leg for the refutation-charge grade of L610, written in a fresh context
on 2026-11-11 (UTC).  Audited paths, as frozen 2026-11-11 (the files as they
stood at 00:20:14Z), read from the extraction prepared for the review:
  wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index.md (statement field)
  wiki/theory/g1_tower/L591_linear_forms_import_row/_index.md (constants)
  wiki/theory/g1_tower/L328_rhin87_effective_measure/_index.md (EIM constants)

Route, distinct from both earlier implementations:
  * logarithms come from the ALTERNATING Mercator series
    log(1+u) = u - u^2/2 + u^3/3 - ..., whose consecutive partial sums S_n
    (n even) and S_{n+1} bracket the value for 0 < u < 1, evaluated in
    fixed-point integers (scale 2^400) with directed rounding, after an exact
    rational reduction of the argument to u in [0, 1/2].  The author's drivers
    use an atanh series with a geometric tail; the reviewer's leg uses
    correctly rounded Decimal.ln widened by one ulp.
  * every quantity is an interval of fractions.Fraction snapped outward to the
    2^-400 grid; every decision compares exact rationals.
  * (3.2) is certified on 1500 geometric lambda-boxes by MONOTONE PIECES PER
    BOX with the two maxima of R_M kept as maxima (the author bounds each max
    by a sum over one global split; the reviewer uses a plain interval
    extension per box).  The decreasing direction of the two 1/lambda pieces
    is certified, not assumed.
  * the exact displays (0.1)-(0.3), (1.2) and the gcd step are checked on a
    census built BACKWARD from the landing side: for every odd m' <= 255 and
    every split A = d' + g <= 90, N = m' 2^A - (2^g - 1) is odd; it is a hop
    source 3^d m with d >= 1 exactly when 3 | N.  The author's sweep and the
    reviewer's leg both run orbits forward.

Rerun (from this folder):  nice -n 10 python3 -I grader_certificates.py
Inputs: none.  Expected runtime: about 15 seconds.  Exit 1 on any failure.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import gcd

PBITS = 400
SC = 1 << PBITS
CHECKS: list[tuple[str, bool]] = []


def check(name: str, ok: bool, note: str = "") -> None:
    """Record and print one PASS/FAIL line."""
    CHECKS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"   [{note}]" if note else ""))


def floor_sc(x: Fraction) -> Fraction:
    return Fraction((x.numerator * SC) // x.denominator, SC)


def ceil_sc(x: Fraction) -> Fraction:
    return Fraction(-((-x.numerator * SC) // x.denominator), SC)


# ------------------------------------------------- alternating-series logs

def _series(U: int, upper: bool) -> int:
    """SC * (bound on log(1 + U/SC)) for 0 <= U <= SC/2; lower unless upper.

    For 0 < u < 1 the terms u^k/k decrease, so S_n <= log(1+u) <= S_{n+1}
    for even n.  plo/phi are floor/ceil of SC*u^k, so rounding each positive
    term down and each negative term up (in size) keeps the lower bound, and
    the reverse keeps the upper bound.
    """
    if U == 0:
        return 0
    n = PBITS + 8                       # even; u^(n+1) < 2^-(n+1)
    s, plo, phi = 0, U, U
    for k in range(1, n + 2):
        if k <= n:
            if k % 2:
                s += -((-phi) // k) if upper else plo // k
            else:
                s -= plo // k if upper else -((-phi) // k)
        elif upper:
            s += -((-phi) // k)
        plo = plo * U // SC
        phi = -((-phi * U) // SC)
    return s


def log1p_br(u: Fraction) -> tuple[Fraction, Fraction]:
    """Bracket of log(1+u) for exact rational 0 <= u <= 1/2."""
    assert 0 <= u <= Fraction(1, 2)
    ulo, uhi = floor_sc(u), ceil_sc(u)
    return (Fraction(_series(ulo.numerator * (SC // ulo.denominator), False), SC),
            Fraction(_series(uhi.numerator * (SC // uhi.denominator), True), SC))


L32 = log1p_br(Fraction(1, 2))                      # log(3/2)
L43 = log1p_br(Fraction(1, 3))                      # log(4/3)
LN2B = (L43[0] + L32[0], L43[1] + L32[1])           # log 2 = log(4/3) + log(3/2)
LN3B = (LN2B[0] + L32[0], LN2B[1] + L32[1])         # log 3 = log 2 + log(3/2)


def pow2(k: int) -> Fraction:
    return Fraction(1 << k) if k >= 0 else Fraction(1, 1 << -k)


def ln_point(x: Fraction) -> tuple[Fraction, Fraction]:
    """Bracket of log x for exact rational x > 0."""
    x = Fraction(x)
    assert x > 0
    if x == 1:
        return Fraction(0), Fraction(0)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    while x < pow2(k):
        k -= 1
    while x >= pow2(k + 1):
        k += 1
    y = x / pow2(k)                                  # 1 <= y < 2
    if y <= Fraction(3, 2):
        lo, hi = log1p_br(y - 1)
    else:
        lo, hi = log1p_br(2 * y / 3 - 1)             # 2y/3 in (1, 4/3)
        lo, hi = lo + L32[0], hi + L32[1]
    if k >= 0:
        return lo + k * LN2B[0], hi + k * LN2B[1]
    return lo + k * LN2B[1], hi + k * LN2B[0]


# ------------------------------------------------------- interval type

class I:
    """Closed interval of Fractions snapped outward to the 2^-400 grid."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        lo = Fraction(lo)
        hi = lo if hi is None else Fraction(hi)
        assert lo <= hi
        self.lo, self.hi = floor_sc(lo), ceil_sc(hi)

    def __add__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __sub__(self, o):
        o = o if isinstance(o, I) else I(o)
        return I(self.lo - o.hi, self.hi - o.lo)

    def __rsub__(self, o):
        return I(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, I) else I(o)
        ps = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return I(min(ps), max(ps))

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = o if isinstance(o, I) else I(o)
        assert o.lo > 0
        ps = [self.lo / o.lo, self.lo / o.hi, self.hi / o.lo, self.hi / o.hi]
        return I(min(ps), max(ps))

    def __rtruediv__(self, o):
        return I(o) / self


def ln(a: I) -> I:
    return I(ln_point(a.lo)[0], ln_point(a.hi)[1])


def imax(a: I, b: I) -> I:
    return I(max(a.lo, b.lo), max(a.hi, b.hi))


LN2, LN3 = I(*LN2B), I(*LN3B)
# e from below and above: sum_{k<=25} 1/k! < e < that + 2/26!
_e = sum(Fraction(1, __import__("math").factorial(k)) for k in range(26))
E = I(_e, _e + Fraction(2, __import__("math").factorial(26)))

# ---------------------------------------------------------- 1. constants

print("-- 1. brackets and L591's source-literal constants")
# 2^1000 < 3^631 < 2^1001 exactly; the brackets must reproduce both orders
check("ln2_ln3_brackets_vs_exact_powers",
      2 ** 1000 < 3 ** 631 < 2 ** 1001
      and 1000 * LN2.hi < 631 * LN3.lo and 631 * LN3.hi < 1001 * LN2.lo)
check("ln2_bracket_width_below_1e-100", LN2.hi - LN2.lo < Fraction(1, 10 ** 100))
check("ln2_matches_reference_digits",   # log 2 = 0.693147180559945309417232121458176...
      Fraction(693147180559945309417232121458, 10 ** 30) < LN2.lo
      and LN2.hi < Fraction(693147180559945309417232121459, 10 ** 30))
# sqrt 3 enclosure by exact squaring
s3lo, s3hi = Fraction(1732050807568877293527446341505, 10 ** 30), Fraction(1732050807568877293527446341506, 10 ** 30)
check("sqrt3_bracket_by_squaring", s3lo ** 2 < 3 < s3hi ** 2)
C_A = I(24 * Fraction(7, 5) * 30 ** 6 * 81 * s3lo, 24 * Fraction(7, 5) * 30 ** 6 * 81 * s3hi)
K = C_A * LN3 * LN2                              # K = C_A log3 log2
A2 = 48 * LN3 / (LN2 * LN2 * LN2 * LN2)          # A_2 = 48 log3 / (log2)^4
DELTA = ln(LN2) + Fraction(2, 5)                 # delta = log log 2 + 2/5
W = A2 * LN2 + K
print(f"   K in [{float(K.lo):.10e}, {float(K.hi):.10e}],  A_2 ~ {float(A2.lo):.6f},"
      f"  delta ~ {float(DELTA.lo):.8f}")
check("K_over_A2log2_above_1_6e10", (K / (A2 * LN2)).lo > Fraction(16 * 10 ** 9),
      f"ratio ~ {float((K / (A2 * LN2)).lo):.5e}")
check("100_A2_below_22845", (100 * A2).hi < 22845, f"100 A_2 ~ {float((100 * A2).hi):.4f}")
# theta = exp(10 - log log 2 - 2/5) > 21301  <=>  log 21301 < 10 - delta
check("theta_exceeds_21301", ln(I(21301)).hi < (10 - DELTA).lo,
      f"10 - delta - log 21301 ~ {float((10 - DELTA).lo - ln(I(21301)).hi):.3e}")
check("21300_plus_1_over_log3_le_21301", (21300 + 1 / LN3).hi <= 21301)

# ------------------------------------------- 2. sections 1 and 3(a) steps

print("-- 2. elementary steps behind (1.2), (3.1) and the fixpoint lemma")
check("log2_3_below_8_over_5", 3 ** 5 < 2 ** 8)
check("8tlam_step_8log2_minus_2_gt_3", (8 * LN2 - 2).lo > 3)
check("8tlam_step_partial_in_lambda", (8 - 1 / LN2).lo > 0)
check("inner_le_e_t", (1 / LN2 + 1 / LN3).hi < E.lo)
check("one_plus_lam_over_log3_le_3lam_at_log2", (LN2 * (3 - 1 / LN3)).lo >= 1)
check("L328_face_le_20S", (ln(360 / LN2)).hi <= (20 * (11 + ln(LN2))).lo)
check("K_log2_at_least_20", (K * LN2).lo >= 20)
check("lambda_W_at_least_1", (LN2 * W).lo >= 1)
c_min = 2 * LN2 * W / LN3
check("c_M_at_least_e11", ln(c_min).lo >= 11)
check("A_at_least_10", (11 + ln(LN2)).lo >= 10)
check("v_at_least_21", (11 + ln(LN2) + ln(c_min)).lo >= 21)
check("21_ge_log4_plus_2_log21", (ln(I(4)) + 2 * ln(I(21))).hi <= 21)


# --------------------------------------------------------- the envelope

def P(t: I) -> I:
    return imax(ln(t / LN2 + 1 / LN3) + DELTA, I(10))


def G(t: I, lam: I) -> I:
    return imax(A2 * lam * P(t) * P(t), 2 + ln(t + lam / LN3) / LN2)


def R(t: I, lam: I) -> I:
    arch = K * lam * (1 + ln(2 * t + 2 + lam / LN2))
    l328 = ln(360 / LN2) + Fraction(133, 10) * ln(t)
    return G(t, lam) * LN2 + imax(arch, l328)


def permitted(t: int, lam: I) -> bool:
    """t log3 < R_M(t) surely: the envelope cannot exclude t."""
    return (t * LN3).hi < R(I(t), lam).lo


def excluded(t: int, lam: I) -> bool:
    """t log3 >= R_M(t) surely: the pinch excludes t."""
    return (t * LN3).lo >= R(I(t), lam).hi


def crossover(lam: I) -> tuple[int, int]:
    """Integers lo < hi = lo + 1 with lo surely permitted and hi surely excluded."""
    lo, hi = 1, 2
    while not excluded(hi, lam):
        lo, hi = hi, 2 * hi
    if not permitted(lo, lam):
        raise RuntimeError("start not permitted")
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if permitted(mid, lam):
            lo = mid
        elif excluded(mid, lam):
            hi = mid
        else:
            raise RuntimeError(f"undecided at {mid}")
    return lo, hi


def psi0(lam: I) -> I:
    c = 2 * lam * W / LN3
    return 4 * c * (11 + ln(lam) + ln(c)) * (11 + ln(lam) + ln(c))


def lam_of(M: int) -> I:
    return ln(I(max(M, 2)))


# ------------------------------------------------------------- 3. (3.1)

print("-- 3. (3.1): floor(Psi_0) is excluded and the slope beyond it is below log 3")
ok31 = True
for lam in [lam_of(M) for M in (1, 3, 31, 10 ** 6, 10 ** 100)] + \
        [ln(I(10)) * 1000, ln(I(10)) * 10 ** 6]:
    t0 = int(psi0(lam).lo)                     # floor of a lower bound <= Psi_0
    T0 = I(t0)
    slope = 2 * A2 * lam * LN2 * P(T0) / T0 + Fraction(143, 10) / T0 + K * lam / T0
    ok31 &= excluded(t0, lam) and slope.hi < LN3.lo
check("psi0_excludes_M_1_to_1e100_and_lambda_up_to_1e6_log10", ok31)

# ------------------------------------------------------------- 4. (3.2)

print("-- 4. (3.2): gamma = 9.4e13 on [log 2, log 1e100], monotone pieces per box")
GAMMA = 94 * 10 ** 12
LAM_LO, LAM_HI = LN2.lo, ln(I(10 ** 100)).hi
# the two 1/lambda pieces are (c + a log lam)/lam, decreasing where c + a log lam > a
c2 = 2 * LN2 + ln(GAMMA + 1 / LN3)                       # G's second branch, a = 1
c4 = ln(360 / LN2) + Fraction(133, 10) * ln(I(GAMMA))    # L328 face, a = 13.3
check("piece2_decreasing_on_range", (c2 + ln(I(LAM_LO))).lo > 1)
check("piece4_decreasing_on_range",
      (c4 + Fraction(133, 10) * ln(I(LAM_LO))).lo > Fraction(133, 10))
check("card_c_ge_20_suffices", (Fraction(143, 10) * (1 - ln(LN2))).hi < 20)


def ratio_upper_box(gamma: int, la: Fraction, lb: Fraction) -> Fraction:
    """Upper bound of R_M(gamma*lam)/lam over lam in [la, lb]."""
    A, B = I(la), I(lb)
    p1 = A2 * LN2 * P(gamma * B) * P(gamma * B)                   # increasing
    p2 = (2 * LN2 + ln(gamma * A + A / LN3)) / A                   # decreasing
    p3 = K * (1 + ln(2 * gamma * B + 2 + B / LN2))                # increasing
    p4 = (ln(360 / LN2) + Fraction(133, 10) * ln(gamma * A)) / A   # decreasing
    return (imax(p1, p2) + imax(p3, p4)).hi


NBOX = 1500
ratio = LAM_HI / LAM_LO
pts = [LAM_LO]
for k in range(1, NBOX):
    # rational interior points, near-geometric; only monotonicity matters
    pts.append(Fraction(round(float(LAM_LO) * float(ratio) ** (k / NBOX) * 10 ** 12), 10 ** 12))
pts.append(LAM_HI)
check("boxes_increasing_and_cover", all(a < b for a, b in zip(pts, pts[1:])))
worst = max(ratio_upper_box(GAMMA, a, b) for a, b in zip(pts, pts[1:]))
g_log3 = (GAMMA * LN3).lo
check("point_step_9_4e13_all_boxes", worst <= g_log3,
      f"max R/lam <= {float(worst):.7e} vs gamma log3 = {float(g_log3):.7e}")
slope_u = (2 * A2 * LN2 * P(GAMMA * I(LAM_HI)) / GAMMA
           + Fraction(143, 10) / (GAMMA * I(LAM_LO)) + K / GAMMA)
check("slope_step_9_4e13_below_log3", slope_u.hi < LN3.lo, f"U <= {float(slope_u.hi):.6f}")


def author_split_closes(gamma: int) -> bool:
    """The card's single comparison: increasing pieces at log 1e100, decreasing at log 2."""
    lh, l2 = I(LAM_HI), I(LAM_LO)
    inc = A2 * LN2 * P(gamma * lh) * P(gamma * lh) + K * (1 + ln(2 * gamma * lh + 2 + lh / LN2))
    dec = (2 * LN2 + ln(gamma * l2 + l2 / LN3) + ln(360 / LN2)
           + Fraction(133, 10) * ln(gamma * l2)) / l2
    return (inc + dec).hi <= (gamma * LN3).lo


first = next(k for k in range(1, 400) if author_split_closes(k * 5 * 10 ** 11))
check("author_point_comparison_first_closes_at_9_4e13", first * 5 * 10 ** 11 == GAMMA,
      f"first grid point {first} * 5e11")
check("author_point_comparison_fails_at_7_5e13", not author_split_closes(75 * 10 ** 12))

lo_top, hi_top = crossover(lam_of(10 ** 100))
check("envelope_coefficient_at_top_in_9_35e13_to_9_4e13",
      Fraction(lo_top) / LAM_HI > Fraction(935 * 10 ** 11)
      and Fraction(hi_top) / ln(I(10 ** 100)).lo < GAMMA,
      f"t* in [{lo_top}, {hi_top}], t*/lambda ~ {float(Fraction(lo_top) / LAM_HI):.9e}")
lo3, hi3 = crossover(lam_of(3))
check("envelope_permits_t_above_7_5e13_line_at_M3",
      Fraction(lo3) > 75 * 10 ** 12 * lam_of(3).hi, f"permitted t = {lo3}")

# ------------------------------------------------------------ 5. 3(c)

print("-- 5. 3(c): refinement vs a certified LOWER crossover")
worst_r, ok2x, ok_dec = Fraction(0), True, True
for M in (1, 3, 31, 1000, 10 ** 6, 10 ** 12, 10 ** 30, 10 ** 100):
    lam = lam_of(M)
    clo, _ = crossover(lam)
    t = Fraction(int(psi0(lam).hi))
    first2 = None
    for k in range(1, 9):
        nxt = (R(I(t), lam) / LN3).hi
        ok_dec &= nxt < t
        t = nxt
        if first2 is None and t < 2 * clo:
            first2 = k
    ok2x &= first2 is not None
    worst_r = max(worst_r, t / clo)
check("refinement_decreases_every_round", ok_dec)
check("within_factor_2_within_8_rounds", ok2x)
check("ratio_after_8_rounds_below_1_plus_1e-11", worst_r < 1 + Fraction(1, 10 ** 11),
      f"worst ratio - 1 ~ {float(worst_r - 1):.3e}")

# ------------------------------------------------------------ 6. section 5

print("-- 6. section 5: kappa = 1 constants, the eps range and E1/E2")


def eps(d: I) -> I:
    return A2 * LN2 * P(d) * P(d) / (K * (1 + ln(I(6)) + ln(d)))


check("eps_at_1_below_1_4e-8", eps(I(1)).hi < Fraction(14, 10 ** 9), f"{float(eps(I(1)).hi):.6e}")
check("eps_at_1e100_below_1_4e-8", eps(I(10 ** 100)).hi < Fraction(14, 10 ** 9),
      f"{float(eps(I(10 ** 100)).hi):.6e}")
check("eps_quasiconvex_condition_L_ge_P_and_Pu_ge_half",
      (1 + ln(I(6))).lo >= (ln(1 / LN2 + 1 / LN3) + DELTA).hi and LN2.hi <= LN3.lo)
check("E2_eps_1e101_below_and_1e102_above_1_4e-8",
      eps(I(10 ** 101)).hi < Fraction(14, 10 ** 9) < eps(I(10 ** 102)).lo)
check("coefficient_5_3_le_2_4e12", (Fraction(10000001, 10 ** 7) * K / LN3).hi <= 24 * 10 ** 11,
      f"{float((Fraction(10000001, 10 ** 7) * K / LN3).hi):.5e}")
check("tail_and_constants_5_3",
      (3 * LN2).hi < (1 + ln(I(6))).lo and (1 / K).hi < Fraction(1, 10 ** 12)
      and LN2.hi + Fraction(1, 10 ** 12) <= 1
      and 1 + Fraction(14, 10 ** 9) <= Fraction(10000001, 10 ** 7))
# E1: at u = log d = 10^11 log 10, lambda' = log 2, (5.2)'s floor in bits per d is
# at most log3/(C log 2) with C >= A_2 log2 (u + log(1/log2) + delta)^2 + K L,
# below the docstring's share coefficient 1/(1.66e12 L).
u = 10 ** 11 * ln(I(10))
Pl = u - ln(LN2) + DELTA            # P(d) >= log(d/log2) + delta
L = 1 + ln(I(6)) + u
C = A2 * LN2 * Pl * Pl + K * L
check("E1_share_floor_not_implied_by_5_2",
      (LN3 / (C * LN2)).hi < (1 / (Fraction(166, 100) * 10 ** 12 * L)).lo,
      f"{float((LN3 / (C * LN2)).hi):.4e} < {float((1 / (Fraction(166, 100) * 10 ** 12 * L)).lo):.4e}")

# ------------------------------------------- 7. backward hop census (exact)

print("-- 7. backward census: every hop with odd m' <= 255 and A = d' + g <= 90")


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def runs(n: int) -> int:
    return bin(n ^ (n >> 1)).count("1")


hops = bad = bounded = equal_face = three_face = attained = 0
max_d_bounded = 0
for mp in range(1, 256, 2):
    for A in range(2, 91):
        for g in range(1, A):
            dp = A - g
            N = mp * (1 << A) - ((1 << g) - 1)
            d = 0
            while N % 3 == 0:
                N //= 3
                d += 1
            if d == 0:
                continue
            m = N
            hops += 1
            S = 3 ** d * m
            x = (m << d) - 1
            # forward replay of the hop from x on the shortcut map: d odd steps, g halvings
            y, ok = x, True
            for _ in range(d):
                ok &= y % 2 == 1
                y = (3 * y + 1) // 2
            # after d shortcut steps from x = 2^d m - 1 the value is 3^d m - 1
            ok &= y == S - 1
            for _ in range(g):
                ok &= y % 2 == 0
                y //= 2
            ok &= y % 2 == 1 and y == (mp << dp) - 1
            ok &= v2(x + 1) == d and m % 2 == 1 and v2(S - 1) == g
            ok &= mp * (1 << A) == S + (1 << g) - 1                       # (0.1)
            ok &= S < mp * (1 << A) < 2 * S                                # 1 < f < 2
            ok &= bin(S)[2:] == ("" if mp == 1 else bin(mp - 1)[2:]) + "1" * dp + "0" * (g - 1) + "1"
            r = runs(S)
            ok &= r <= mp.bit_length() - 1 + 4                             # run bound
            attained += r == mp.bit_length() - 1 + 4
            # (1.2) source-only: A < 2d + 2 + log2 max(m,2)  <=>  2^(A-2d-2) < max(m,2)
            ok &= A - 2 * d - 2 < 0 or (1 << (A - 2 * d - 2)) < max(m, 2)
            ok &= ((1 << g) - 1) % gcd(m, mp) == 0                         # h | 2^g - 1
            mm, rr = m, 0
            while mm % 3 == 0:
                mm //= 3
                rr += 1
            if mm == 1:
                three_face += 1
                ok &= g == (1 if (d + rr) % 2 else 2 + v2(d + rr))         # (C.3) LTE
            if m == mp:
                equal_face += 1
            if m <= 255:
                bounded += 1
                max_d_bounded = max(max_d_bounded, d)
            bad += not ok
print(f"   hops {hops}, bounded-bank (M = 255) {bounded}, largest such d {max_d_bounded},"
      f" equal face {equal_face}, power-of-3 face {three_face}, run bound attained {attained}")
check("backward_census_all_exact_checks", hops > 0 and bad == 0, f"{bad} failures")
check("backward_census_hits_all_faces", equal_face > 0 and three_face > 0 and attained > 0)
# negative controls with failing inputs:
# (i) the same box test must FAIL at gamma = 9.35e13, below the envelope's own
#     coefficient 9.3618e13 at the top of the range (the top box decides it);
check("negative_control_box_test_rejects_9_35e13",
      ratio_upper_box(935 * 10 ** 11, pts[-2], pts[-1]) > (935 * 10 ** 11 * LN3).lo)
# (ii) a (0.3) string with a zeros-run of length g instead of g - 1 is rejected
#      on every census hop with m' <= 31 and A <= 40.
rejected = total = 0
for mp in range(1, 32, 2):
    for A in range(2, 41):
        for g in range(1, A):
            N = mp * (1 << A) - ((1 << g) - 1)
            if N % 3:
                continue
            total += 1
            wrong = ("" if mp == 1 else bin(mp - 1)[2:]) + "1" * (A - g) + "0" * g + "1"
            rejected += bin(N)[2:] != wrong
check("negative_control_shifted_zero_run_rejected", total > 0 and rejected == total,
      f"{rejected}/{total}")

# --------------------------------------------------------------- close
failed = [n for n, ok in CHECKS if not ok]
print(f"\n{len(CHECKS) - len(failed)}/{len(CHECKS)} checks pass")
print("RESULT", "PASS" if not failed else "FAIL: " + ", ".join(failed))
sys.exit(0 if not failed else 1)
