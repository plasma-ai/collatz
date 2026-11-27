#!/usr/bin/env python3
"""Independent certificates for the numeric claims of L610 sections 3 and 5.

Reviewer leg (refutation charge), written in a fresh context on 2026-11-11 (UTC).
Audited paths, as frozen 2026-11-11 (the files as they stood at 00:20:14Z):
  wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index.md (statement field)
  wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/{main.py,
    resolve_recheck.py, two_run_sweep.py, _index.md}
  wiki/theory/g1_tower/L591_linear_forms_import_row/_index.md (constants only)

Route.  The author's drivers bracket logarithms with atanh series over
fractions.Fraction and certify the linear ceiling (3.2) by splitting the
envelope into pieces monotone in lambda.  This leg uses a different route:
  * interval arithmetic in the `decimal` module (libmpdec) at 100 digits with
    directed rounding for + - * /, and logarithms from Decimal.ln, which is
    correctly rounded, widened outward by one full ulp;
  * the brackets of log 2, log 3 and the threshold of section 5 are
    cross-checked by a second, rational route: exp Taylor series over
    fractions.Fraction (partial sums are lower bounds; a geometric remainder
    gives upper bounds);
  * (3.2) is certified by subdividing [log 2, log 1e100] into geometric boxes
    and enclosing R_M(gamma*lambda)/lambda on each box, which needs no
    monotonicity lemma for the decreasing pieces;
  * the envelope's own least linear coefficient over the range is located by
    sound bisection (lower envelope for "permitted", upper for "excluded").
Every decision compares exact rationals: interval endpoints are Decimals,
converted to fractions.Fraction before each comparison.

Each check prints PASS/FAIL; the program exits 1 if any check fails.
Checks whose expected outcome is a failure of the claim being attacked are
phrased so that PASS means "the stated fact was reproduced".

Rerun:  nice -n 10 python3 envelope_certificates.py
Inputs: none (all constants are computed here).
Expected runtime: under a minute (seconds on a laptop).
"""

from __future__ import annotations

import sys
from decimal import Decimal, Context, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction

PREC = 100
DN = Context(prec=PREC, rounding=ROUND_FLOOR, Emax=999999999, Emin=-999999999)
UP = Context(prec=PREC, rounding=ROUND_CEILING, Emax=999999999, Emin=-999999999)
NEAR = Context(prec=PREC, Emax=999999999, Emin=-999999999)

CHECKS: list[tuple[str, bool]] = []


def check(name: str, ok: bool, note: str = "") -> None:
    CHECKS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"   [{note}]" if note else ""))


def F(x: Decimal) -> Fraction:
    return Fraction(x)


# ------------------------------------------------------------ interval type

class Iv:
    """Closed interval [lo, hi] of Decimals, lo <= hi."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo: Decimal, hi: Decimal):
        if lo > hi:
            raise ValueError("empty interval")
        self.lo, self.hi = lo, hi

    def __repr__(self) -> str:
        return f"[{self.lo:.6e}, {self.hi:.6e}]"


def iv(x) -> Iv:
    """Enclosure of an exact int or Fraction."""
    if isinstance(x, int):
        d = Decimal(x)
        return Iv(DN.plus(d), UP.plus(d))
    x = Fraction(x)
    n, q = Decimal(x.numerator), Decimal(x.denominator)
    return Iv(DN.divide(n, q), UP.divide(n, q))


def add(a: Iv, b: Iv) -> Iv:
    return Iv(DN.add(a.lo, b.lo), UP.add(a.hi, b.hi))


def sub(a: Iv, b: Iv) -> Iv:
    return Iv(DN.subtract(a.lo, b.hi), UP.subtract(a.hi, b.lo))


def mul(a: Iv, b: Iv) -> Iv:
    pairs = [(a.lo, b.lo), (a.lo, b.hi), (a.hi, b.lo), (a.hi, b.hi)]
    return Iv(min(DN.multiply(x, y) for x, y in pairs),
              max(UP.multiply(x, y) for x, y in pairs))


def div(a: Iv, b: Iv) -> Iv:
    if b.lo <= 0:
        raise ValueError("divisor must be positive")
    pairs = [(a.lo, b.lo), (a.lo, b.hi), (a.hi, b.lo), (a.hi, b.hi)]
    return Iv(min(DN.divide(x, y) for x, y in pairs),
              max(UP.divide(x, y) for x, y in pairs))


def _ulp(r: Decimal) -> Decimal:
    return Decimal(1).scaleb(r.adjusted() - PREC + 1)


def _ln_point(x: Decimal) -> tuple[Decimal, Decimal]:
    if x <= 0:
        raise ValueError("log of nonpositive")
    if x == 1:
        return Decimal(0), Decimal(0)
    r = x.ln(NEAR)                    # correctly rounded (half-even)
    u = _ulp(r)
    return DN.subtract(r, u), UP.add(r, u)


def ln(a: Iv) -> Iv:
    return Iv(_ln_point(a.lo)[0], _ln_point(a.hi)[1])


def ivmax(a: Iv, b: Iv) -> Iv:
    return Iv(max(a.lo, b.lo), max(a.hi, b.hi))


def sq(a: Iv) -> Iv:
    if a.lo < 0:
        raise ValueError("sq expects nonnegative")
    return mul(a, a)


ONE, TWO = iv(1), iv(2)

# ------------------------------------------------- rational exp cross-check

def exp_bounds(q: Fraction, terms: int = 400) -> tuple[Fraction, Fraction]:
    """Rational [lo, hi] with lo <= e^q <= hi for 0 <= q < terms + 2."""
    assert 0 <= q < terms + 2
    s, term = Fraction(0), Fraction(1)
    for k in range(terms + 1):
        s += term
        term = term * q / (k + 1)          # term = q^(k+1)/(k+1)!
    # remainder sum_{k>terms} q^k/k! <= term * 1/(1 - q/(terms+2))
    tail = term / (1 - q / (terms + 2))
    return s, s + tail


# ---------------------------------------------------------- the constants

LN2 = ln(TWO)
LN3 = ln(iv(3))
# cross-check by the exp route: e^lo < x < e^hi
for name, val, x in (("ln2", LN2, 2), ("ln3", LN3, 3)):
    lo_e = exp_bounds(F(val.lo), 120)
    hi_e = exp_bounds(F(val.hi), 120)
    check(f"{name}_bracket_confirmed_by_rational_exp_route",
          lo_e[1] < x < hi_e[0])

_s = Decimal(3).sqrt(NEAR)
SQRT3 = Iv(DN.subtract(_s, _ulp(_s)), UP.add(_s, _ulp(_s)))
check("sqrt3_bracket_by_exact_squaring",
      F(SQRT3.lo) ** 2 < 3 < F(SQRT3.hi) ** 2)

C_A = mul(iv(24 * Fraction(7, 5) * 30 ** 6 * 81), SQRT3)   # 24(7/5)30^6 3^(9/2)
K = mul(mul(C_A, LN3), LN2)                                # C_A log3 log2
A2 = div(mul(iv(48), LN3), sq(sq(LN2)))                    # 48 log3/(log2)^4
DELTA = add(ln(LN2), iv(Fraction(2, 5)))                   # log log2 + 2/5
W = add(mul(A2, LN2), K)                                   # A_2 log2 + K
print(f"K = {K}\nA_2 = {A2}\ndelta = {DELTA}")


# ------------------------------------------------------------ the envelope

def P(t: Iv) -> Iv:
    return ivmax(add(ln(add(div(t, LN2), div(ONE, LN3))), DELTA), iv(10))


def G(t: Iv, lam: Iv) -> Iv:
    return ivmax(mul(mul(A2, lam), sq(P(t))),
                 add(TWO, div(ln(add(t, div(lam, LN3))), LN2)))


def R(t: Iv, lam: Iv) -> Iv:
    """Enclosure of R_M(t) per (2.1), as a plain interval extension."""
    arch_ne = mul(mul(K, lam), add(ONE, ln(add(add(mul(TWO, t), TWO), div(lam, LN2)))))
    arch_eq = add(ln(div(iv(360), LN2)), mul(iv(Fraction(133, 10)), ln(t)))
    return add(mul(G(t, lam), LN2), ivmax(arch_ne, arch_eq))


def lam_of(M: int) -> Iv:
    return ln(iv(max(M, 2)))


def pinch_holds_surely(t: Fraction, lam: Iv) -> bool:
    """t log 3 < R_M(t) certainly holds (t is permitted by the envelope)."""
    T = iv(t)
    return F(mul(T, LN3).hi) < F(R(T, lam).lo)


def pinch_fails_surely(t: Fraction, lam: Iv) -> bool:
    """t log 3 >= R_M(t) certainly holds (t is excluded by the envelope)."""
    T = iv(t)
    return F(mul(T, LN3).lo) >= F(R(T, lam).hi)


def crossover_bracket(lam: Iv) -> tuple[int, int]:
    """Integers lo < hi: lo certainly permitted, hi certainly excluded."""
    lo, hi = 1, 2
    while not pinch_fails_surely(Fraction(hi), lam):
        lo, hi = hi, hi * 2
    if not pinch_holds_surely(Fraction(lo), lam):
        raise RuntimeError("lower start not certified")
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if pinch_holds_surely(Fraction(mid), lam):
            lo = mid
        elif pinch_fails_surely(Fraction(mid), lam):
            hi = mid
        else:
            raise RuntimeError("bracket too wide to decide at t=%d" % mid)
    return lo, hi


def psi0(lam: Iv) -> Iv:
    """Enclosure of the unfloored 4 c_M (11 + log lam + log c_M)^2."""
    c = div(mul(mul(TWO, lam), W), LN3)
    return mul(mul(iv(4), c), sq(add(add(iv(11), ln(lam)), ln(c))))


# ================================================ section 1 and 3(a) pieces

print("\n-- elementary steps behind (1.2) and (3.1), re-derived and certified")
check("log2_3_below_8_over_5_exact", 3 ** 5 < 2 ** 8)
# 2t+2+lam/log2 <= 8 t lam on t>=1, lam>=log2: at the corner, then both
# partial derivatives (8 lam - 2 > 0 and 8 t - 1/log2 > 0) are positive.
check("step_8tlam_corner", F(sub(mul(iv(8), LN2), add(iv(4), ONE)).lo) > 0)
check("step_8tlam_partials", F(sub(mul(iv(8), LN2), TWO).lo) > 0
      and F(sub(iv(8), div(ONE, LN2)).lo) > 0)
check("step_inner_le_e_t", F(add(div(ONE, LN2), div(ONE, LN3)).hi)
      < Fraction(271828, 100000))
check("step_one_plus_lam_over_log3_le_3lam",
      F(mul(LN2, sub(iv(3), div(ONE, LN3))).lo) >= 1)
check("step_L328_face_le_20S",
      F(ln(div(iv(360), LN2)).hi) <= 20 * (11 + F(ln(LN2).lo))
      and Fraction(133, 10) <= 20)
check("step_K_lam_ge_20", F(mul(K, LN2).lo) >= 20)
check("step_1_le_lam_W", F(mul(LN2, W).lo) >= 1)
cmin = div(mul(mul(TWO, LN2), W), LN3)
check("fixpoint_c_M_ge_e11_at_M_le_2", F(ln(cmin).lo) >= 11)
check("fixpoint_A_ge_10", F(add(iv(11), ln(LN2)).lo) >= 10)
vmin = add(add(iv(11), ln(LN2)), ln(cmin))
check("fixpoint_v_ge_21", F(vmin.lo) >= 21)
check("fixpoint_21_ge_log4_plus_2log21",
      21 >= F(add(ln(iv(4)), mul(TWO, ln(iv(21)))).hi))

# Psi_0 dominates the crossover: at t = floor(Psi_0) the pinch already fails and
# the envelope slope beyond it is below log 3 (finite sample over M; the
# analytic fixpoint argument is re-derived in the report).
print("\n-- (3.1): Psi_0(M) excludes, at sampled M (pinch fails at Psi_0, slope < log3)")
SAMPLE_M = [1, 2, 3, 5, 7, 9, 15, 31, 63, 127, 255, 1000, 10 ** 4, 10 ** 6,
            10 ** 9, 10 ** 12, 10 ** 20, 10 ** 30, 10 ** 50, 10 ** 75,
            10 ** 100, 10 ** 200, 10 ** 300]
ok_all = True
for M in SAMPLE_M:
    lam = lam_of(M)
    p0 = psi0(lam)
    t0 = Fraction(int(F(p0.lo)))            # floor of a lower bound of Psi_0
    fails = pinch_fails_surely(t0, lam)
    T0 = iv(t0)
    # upper right derivative bound at t >= t0 (each term decreasing in t)
    slope = add(add(div(mul(mul(mul(TWO, A2), mul(lam, LN2)), P(T0)), T0),
                    div(iv(Fraction(143, 10)), T0)),
                div(mul(K, lam), T0))
    ok = fails and F(slope.hi) < F(LN3.lo)
    ok_all &= ok
check("psi0_excludes_at_all_sampled_M", ok_all)

# ========================================================= section 3(b)

print("\n-- (3.2): gamma = 9.4e13 on lambda in [log2, log 1e100], box subdivision")
LAM_MIN = LN2
LAM_MAX = ln(iv(10 ** 100))


def boxes(n: int) -> list[Iv]:
    """n geometric boxes covering [log2, log 1e100] (outward-rounded ends)."""
    # end points are the certified range ends themselves; interior points are
    # any increasing Decimals (here near-geometric), shared by adjacent boxes
    la, lb = LAM_MIN.lo, LAM_MAX.hi
    lr = NEAR.divide((NEAR.divide(lb, la)).ln(NEAR), Decimal(n))
    pts = [la]
    for k in range(1, n):
        pts.append(NEAR.multiply(la, NEAR.exp(NEAR.multiply(lr, Decimal(k)))))
    pts.append(lb)
    if any(pts[k] >= pts[k + 1] for k in range(n)):
        raise RuntimeError("box points not increasing")
    out = []
    for k in range(n):
        out.append(Iv(pts[k], pts[k + 1]))
    return out


def ratio_upper_on_box(gamma: Fraction, box: Iv) -> Fraction:
    """Upper bound of R_M(gamma*lam)/lam over lam in the box (plain enclosure)."""
    t = mul(iv(gamma), box)
    r = R(t, box)
    return F(r.hi) / F(box.lo)


def ratio_lower_at(gamma: Fraction, lam: Iv) -> Fraction:
    t = mul(iv(gamma), lam)
    return F(R(t, lam).lo) / F(lam.hi)


BOXES = boxes(6000)
covered = (F(BOXES[0].lo) <= F(LAM_MIN.lo) and F(BOXES[-1].hi) >= F(LAM_MAX.hi)
           and all(BOXES[k].hi == BOXES[k + 1].lo for k in range(len(BOXES) - 1)))
check("boxes_tile_the_lambda_range", covered)

GAMMA = Fraction(94 * 10 ** 12)
g_log3_lo = F(mul(iv(GAMMA), LN3).lo)
worst = max(ratio_upper_on_box(GAMMA, bx) for bx in BOXES)
check("point_step_gamma_9_4e13_all_boxes", worst <= g_log3_lo,
      f"max R/lam = {float(worst):.6e} vs gamma log3 = {float(g_log3_lo):.6e}")

# slope step: for t >= gamma*lam the upper right derivative of R_M is at most
# 2 A_2 lam log2 P(t)/t + 1/t + 2 K lam/(2t+2+lam/log2) + 13.3/t, and each term
# is at most its value with t = gamma*lam (P(t)/t decreasing since t P' <= 1 < P);
# bound per box.
worst_slope = Fraction(0)
for bx in BOXES:
    t = mul(iv(GAMMA), bx)
    tlo = Iv(t.lo, t.lo)
    s = add(add(div(mul(mul(mul(TWO, A2), mul(bx, LN2)), P(t)), tlo),
                div(iv(Fraction(143, 10)), tlo)),
            div(mul(mul(TWO, K), bx), add(add(mul(TWO, tlo), TWO), div(Iv(bx.lo, bx.lo), LN2))))
    worst_slope = max(worst_slope, F(s.hi))
check("slope_step_gamma_9_4e13_below_log3", worst_slope < F(LN3.lo),
      f"max slope bound = {float(worst_slope):.6e}")

# The envelope's own least linear coefficient over the range, located at the
# top of the range (t*/lam grows with lam), by sound bisection.
print("\n-- the envelope's own linear coefficient (where (3.2)'s constant comes from)")
lo_t, hi_t = crossover_bracket(LAM_MAX)
coef_lo = Fraction(lo_t) / F(LAM_MAX.hi)
coef_hi = Fraction(hi_t) / F(LAM_MAX.lo)
print(f"   crossover at lambda = log 1e100: t* in [{lo_t}, {hi_t}];"
      f" t*/lambda in [{float(coef_lo):.10e}, {float(coef_hi):.10e}]")
check("true_coefficient_at_top_below_9_4e13", coef_hi < GAMMA)
check("true_coefficient_at_top_above_9_35e13",
      coef_lo > Fraction(935 * 10 ** 11),
      "so no 5e11-grid point below 9.4e13 can be a valid line for this envelope")
lo3, hi3 = crossover_bracket(lam_of(3))
check("envelope_permits_t_above_7_5e13_line_at_M3",
      Fraction(lo3) > Fraction(75 * 10 ** 12) * F(lam_of(3).hi),
      f"certified permitted t = {lo3} > 7.5e13*log3")
# the point comparison (any valid form of it) fails at 7.5e13: the plain
# R/lam at lambda=log 1e100 exceeds gamma*log3 already on the lower envelope
check("point_comparison_fails_at_7_5e13",
      ratio_lower_at(Fraction(75 * 10 ** 12), LAM_MAX)
      > F(mul(iv(Fraction(75 * 10 ** 12)), LN3).hi))
# and at the grid point just below the stated one
check("point_comparison_fails_at_9_35e13",
      ratio_lower_at(Fraction(935 * 10 ** 11), LAM_MAX)
      > F(mul(iv(Fraction(935 * 10 ** 11)), LN3).hi))

# ========================================================= section 3(c)

print("\n-- (3c): refinement Psi_{k+1} = R(Psi_k)/log3, 8 rounds, vs a CERTIFIED lower crossover")
ok_factor2, ok_ratio, worst_ratio = True, True, Fraction(0)
for M in SAMPLE_M[:21]:                          # M = 1 ... 1e100
    lam = lam_of(M)
    t = Fraction(int(F(psi0(lam).hi)))            # Psi_0 = floor(...) <= this
    rounds = 0
    first_below_2 = None
    lo_c, _ = crossover_bracket(lam)
    for k in range(8):
        nxt = F(div(R(iv(t), lam), LN3).hi)
        if nxt >= t:
            break
        t = nxt
        rounds += 1
        if first_below_2 is None and t < 2 * lo_c:
            first_below_2 = rounds
    ratio = t / lo_c
    worst_ratio = max(worst_ratio, ratio)
    ok_factor2 &= first_below_2 is not None and first_below_2 <= 8
    ok_ratio &= ratio < 1 + Fraction(1, 10 ** 11)
    print(f"   M={M if M < 10**6 else '1e%d' % (len(str(M)) - 1):>6}"
          f"  rounds={rounds}  first<2x at round {first_below_2}"
          f"  Psi_8/t*_lower - 1 = {float(ratio - 1):.3e}")
check("refinement_within_factor_2_by_round_8_all_sampled_M", ok_factor2)
check("refinement_ratio_below_1_plus_1e-11_all_sampled_M", ok_ratio,
      f"worst ratio - 1 = {float(worst_ratio - 1):.3e}")

# ============================================================ section 5

print("\n-- section 5: kappa = 1 constants")


def Ld(d: Iv) -> Iv:
    return add(add(ONE, ln(iv(6))), ln(d))         # log(6 e d)


def eps(d: Iv) -> Iv:
    return div(mul(mul(A2, LN2), sq(P(d))), mul(K, Ld(d)))


check("K_over_A2log2_above_1_6e10",
      F(div(K, mul(A2, LN2)).lo) > Fraction(16 * 10 ** 9))
e1, e100 = eps(ONE), eps(iv(10 ** 100))
check("eps_at_d1_below_1_4e-8", F(e1.hi) < Fraction(14, 10 ** 9), f"{e1}")
check("eps_at_1e100_below_1_4e-8", F(e100.hi) < Fraction(14, 10 ** 9), f"{e100}")
# monotone shape: constant branch -> eps = 100 a/(K L) decreasing; log branch ->
# d/du (P^2/L) = P (2 P_u L - P)/L^2 with P_u >= 1/2 (log2 <= log3) and L >= P,
# which reduces to 1 + log 6 >= log(1/log2 + 1/log3) + delta.
check("eps_log_branch_increasing_condition",
      F(add(ONE, ln(iv(6))).lo) >= F(add(ln(add(div(ONE, LN2), div(ONE, LN3))), DELTA).hi)
      and F(LN2.hi) <= F(LN3.lo))
check("one_plus_1_4e-8_le_1_0000001", 1 + Fraction(14, 10 ** 9) <= Fraction(10000001, 10 ** 7))
check("coefficient_2_4e12",
      F(div(mul(iv(Fraction(10000001, 10 ** 7)), K), LN3).hi) <= 24 * 10 ** 11)
check("tail_below_1e-12_all_d", F(mul(iv(3), LN2).hi) < F(add(ONE, ln(iv(6))).lo)
      and F(div(ONE, K).hi) < Fraction(1, 10 ** 12))
check("log2_plus_1e-12_le_1", F(LN2.hi) + Fraction(1, 10 ** 12) <= 1)
# theta = exp(10 - log log 2 - 2/5) = e^(48/5)/log 2 > 21301, by the exp route
e96_lo, _ = exp_bounds(Fraction(48, 5), 400)
check("theta_exceeds_21301_exp_route", 21301 * F(LN2.hi) < e96_lo,
      f"theta ~ {float(e96_lo / F(LN2.hi)):.4f}")
check("regime_21300_plus_1_over_log3_le_21301", F(div(ONE, LN3).hi) <= 1)
check("cap_100_A2_below_22845", F(mul(iv(100), A2).hi) < 22845,
      f"100 A_2 <= {float(F(mul(iv(100), A2).hi)):.4f}")

# Beyond the stated range: eps grows like log d, so the 1.4e-8 bound is a real
# range restriction.  Locate the first decade past 1e100 where it fails
# (eps(1e101) is still below 1.4e-8; the statement claims only d <= 1e100).
k_fail = 100
while F(eps(iv(10 ** k_fail)).lo) <= Fraction(14, 10 ** 9):
    k_fail += 1
    if k_fail > 200:
        raise RuntimeError("no crossing decade found below 1e200")
check("eps_exceeds_1_4e-8_from_decade_1e102",
      k_fail == 102 and F(eps(iv(10 ** 101)).hi) < Fraction(14, 10 ** 9),
      f"first decade with eps > 1.4e-8: 1e{k_fail}")

# Docstring attack (resolve_recheck.py N3 claims a share floor for ALL d past
# 1e15 (lambda'+1) log(6ed)).  At d = 10^(10^11), lambda' = log 2, the floor
# (5.2) in bits is at most d log3/(C log2), and that is BELOW
# d/(1.66e12 log(6ed)): the universal share floor does not follow from (5.2).
U = mul(iv(10 ** 11), ln(iv(10)))                  # u = log d
P_lo_big = add(sub(U, ln(LN2)), DELTA)             # P(d) >= u - log log2 + delta
L_big = add(add(ONE, ln(iv(6))), U)
C_lo_big = add(mul(mul(A2, LN2), sq(P_lo_big)), mul(K, L_big))
lhs = F(div(LN3, mul(C_lo_big, LN2)).hi)           # >= (5.2)-floor_bits / d
rhs = F(div(ONE, mul(iv(166 * 10 ** 10), L_big)).lo)
past_threshold = F(U.lo) > F(ln(mul(mul(iv(10 ** 15), add(LN2, ONE)), L_big)).hi)
check("share_floor_not_implied_by_5_2_at_d_10_pow_1e11",
      past_threshold and lhs < rhs,
      f"(5.2) bits/d <= {float(lhs):.3e} < share coefficient {float(rhs):.3e}")

# ---------------------------------------------------------------- close
failed = [n for n, ok in CHECKS if not ok]
print(f"\n{len(CHECKS) - len(failed)}/{len(CHECKS)} checks pass")
print("RESULT", "PASS" if not failed else "FAIL: " + ", ".join(failed))
sys.exit(0 if not failed else 1)
