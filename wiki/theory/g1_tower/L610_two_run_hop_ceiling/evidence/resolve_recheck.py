"""Third-implementation certificates (independent of the
earlier probe scripts and the independent audit scripts).

Everything is exact: `int` and `fractions.Fraction` only; no float enters any
decision.  My own certified natural-log brackets (atanh series with explicit
rational tail bound, dyadic snapping), my own constant brackets, and the three
NEW certificates that close the gaps the earlier checks found:

  (N1) the linear-ceiling SLOPE step: U_lambda(gamma*lambda) < log 3 uniformly
       over lambda in [log 2, log 1e100] — the extension of the gamma-line
       certificate from t = gamma*lambda to all t >= gamma*lambda;
  (N2) the kappa=1 epsilon BRANCH-MONOTONICITY: eps(d) <= max(eps(1), eps(1e100))
       for every d, via L(t) >= P(t) and dP/du >= 1/2 on the log branch, plus
       tail monotonicity (3log2 < 1 + log6);
  (N3) the share-floor UNIVERSAL threshold: for ALL lambda' >= log2 and ALL
       d >= 1e15*(lambda'+1)*log(6ed), the bits floor log2 m >= d/(1.66e12*log(6ed))
       — reduced symbolically to the single true-real inequality
       1/kappa_b - 1/1.66e12 >= 1/(log2 * 1e15), certified by brackets.

Plus re-certifications with MY brackets (theta >= 21301; 100*A_2 <= 22845;
eps(1e100) <= 1.4e-8; tails < 1e-12; the gamma = 9.4e13 point certificate at
cap 1e100; the 7.5e13 direct refutation witness at M = 3; Psi_0(3) and the
fixpoint side conditions; the elementary envelope steps), the probe's exact
3^n-face law re-derived from scratch, and the C->T transfer lemma's
brute-force sanity leg.

Run:  python3 resolve_recheck.py [RESULTS_JSON]
"""

from fractions import Fraction
import json
from pathlib import Path
import sys

# ------------------------------------------------------------- ln machinery

SNAP = 1 << 200          # dyadic snapping grid for bracket endpoints


def _snap(lo: Fraction, hi: Fraction) -> tuple[Fraction, Fraction]:
    lo2 = Fraction((lo * SNAP).__floor__(), SNAP)
    hi2 = Fraction(-((-hi * SNAP).__floor__()), SNAP)
    return lo2, hi2


def _atanh_brackets(z: Fraction, terms: int = 80) -> tuple[Fraction, Fraction]:
    """atanh(z) for 0 < z <= 1/3, partial sum + geometric tail bound."""
    assert 0 < z <= Fraction(1, 3)
    s = Fraction(0)
    zz = z * z
    p = z
    for k in range(terms):
        s += p / (2 * k + 1)
        p *= zz
    tail = p / ((2 * terms + 1) * (1 - zz))
    return s, s + tail


def ln_bounds(x) -> tuple[Fraction, Fraction]:
    """Certified [lo, hi] with lo <= ln(x) <= hi, for any positive x."""
    x = Fraction(x)
    assert x > 0
    k = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / Fraction(2) ** k
    if y >= 2:
        y /= 2
        k += 1
    if y < 1:
        y *= 2
        k -= 1
    assert 1 <= y < 2
    z = (y - 1) / (y + 1)          # in [0, 1/3)
    if z == 0:
        s_lo, s_hi = Fraction(0), Fraction(0)
    else:
        s_lo, s_hi = _atanh_brackets(z)
    ln2lo, ln2hi = LN2LO, LN2HI
    if k >= 0:
        lo = k * ln2lo + 2 * s_lo
        hi = k * ln2hi + 2 * s_hi
    else:
        lo = k * ln2hi + 2 * s_lo
        hi = k * ln2lo + 2 * s_hi
    return _snap(lo, hi)


# ln 2 = 2*atanh(1/3) exactly
_l2lo, _l2hi = _atanh_brackets(Fraction(1, 3), 120)
LN2LO, LN2HI = _snap(2 * _l2lo, 2 * _l2hi)
# ln 3 = ln 2 + 2*atanh(1/5)
_l32lo, _l32hi = _atanh_brackets(Fraction(1, 5), 120)
LN3LO, LN3HI = _snap(LN2LO + 2 * _l32lo, LN2HI + 2 * _l32hi)

# sqrt(3) brackets, verified by exact squaring
S3LO = Fraction(17320508075688772, 10**16)
S3HI = Fraction(17320508075688773, 10**16)
assert S3LO * S3LO < 3 < S3HI * S3HI

# source-literal constants of L591, bracketed with MY endpoints
CA_LO = 24 * Fraction(7, 5) * 30**6 * 81 * S3LO       # C_A = 24*(7/5)*30^6*3^{9/2}
CA_HI = 24 * Fraction(7, 5) * 30**6 * 81 * S3HI
K_LO = CA_LO * LN3LO * LN2LO                          # K = C_A ln3 ln2
K_HI = CA_HI * LN3HI * LN2HI
A2_LO = 48 * LN3LO / LN2HI**4                         # A_2 = 48 ln3 / (ln2)^4
A2_HI = 48 * LN3HI / LN2LO**4
DLO, DHI = ln_bounds(LN2LO)[0], ln_bounds(LN2HI)[1]   # brackets of ln ln 2
DELTA_LO = DLO + Fraction(2, 5)                       # delta = ln ln 2 + 2/5
DELTA_HI = DHI + Fraction(2, 5)

CHECKS: dict[str, bool] = {}
DATA: dict[str, object] = {}


def check(name: str, ok: bool) -> None:
    CHECKS[name] = bool(ok)
    print(("PASS  " if ok else "FAIL  ") + name)


# ------------------------------------------------- shared envelope pieces


def p_hi(t: Fraction) -> Fraction:
    """Upper bracket of P(t) = max{ln(t/ln2 + 1/ln3) + delta, 10}."""
    return max(ln_bounds(t / LN2LO + 1 / LN3LO)[1] + DELTA_HI, Fraction(10))


def g_hi(t: Fraction, lam: Fraction) -> Fraction:
    c2 = A2_HI * lam * p_hi(t) ** 2
    c3 = 2 + ln_bounds(t + lam / LN3LO)[1] / LN2LO
    return max(c2, c3)


def envelope_hi(t: Fraction, lam: Fraction) -> Fraction:
    arch = K_HI * lam * (1 + ln_bounds(2 * t + 2 + lam / LN2LO)[1])
    l328 = ln_bounds(Fraction(360) / LN2LO)[1] + Fraction(133, 10) * ln_bounds(t)[1]
    return g_hi(t, lam) * LN2HI + max(arch, l328)


def envelope_lo(t: Fraction, lam: Fraction) -> Fraction:
    """Lower bracket of max{R^!=, R^=} — used only for the direct 7.5e13
    refutation witness (needs 'envelope truly exceeds t log3')."""
    p_lo = max(ln_bounds(t / LN2HI + 1 / LN3HI)[0] + DELTA_LO, Fraction(10))
    c2 = A2_LO * lam * p_lo ** 2
    c3 = 2 + ln_bounds(t + lam / LN3HI)[0] / LN2HI
    g_lo = max(c2, c3)
    arch = K_LO * lam * (1 + ln_bounds(2 * t + 2 + lam / LN2HI)[0])
    l328 = ln_bounds(Fraction(360) / LN2HI)[0] + Fraction(133, 10) * ln_bounds(t)[0]
    return g_lo * LN2LO + max(arch, l328)


# ----------------------------------------------------- 1. constant brackets

# sanity of my own brackets against exact dyadic pinches: 2^93530 vs e^64831?
# cheaper and exact: certify ln2, ln3 against integer power comparisons.
#   693147/1000000 < ln2 < 693148/1000000  <=>  e^693147 < 2^1000000 < e^693148
# is not directly computable; instead cross-check via exp-free relations:
#   2^131 < 3^83  <=>  131 ln2 < 83 ln3   (integers: 3^83/2^131 > 1)
check("bracket_sanity_131ln2_lt_83ln3",
      (3**83 > 2**131) and (131 * LN2HI < 83 * LN3LO) or
      (3**83 < 2**131) and (131 * LN2LO > 83 * LN3HI))
# log2(3) < 8/5  <=>  3^5 < 2^8 = 256
check("log2_3_below_8_over_5", 3**5 < 2**8 and LN3HI / LN2LO < Fraction(8, 5))
DATA["ln2"] = [str(LN2LO), str(LN2HI)]
DATA["K"] = [float(K_LO), float(K_HI)]
DATA["A2"] = [float(A2_LO), float(A2_HI)]

# ------------------------------------- 2. C.2 constant branch: theta >= 21301

# theta = exp(10 - delta); certified iff ln(21301) <= 10 - DELTA_HI
check("theta_at_least_21301", ln_bounds(21301)[1] <= 10 - DELTA_HI)
check("regime_coefficient_at_least_21300",
      Fraction(21301) - 1 / LN3LO >= 21300)
check("d_free_cap_100A2_below_22845", 100 * A2_HI < Fraction(22845))
DATA["100*A2_upper"] = float(100 * A2_HI)

# --------------------------------------------- 3. kappa = 1: eps + N2 + tails

D100 = Fraction(10) ** 100
L100_LO = 1 + ln_bounds(6 * D100)[0]
EPS_TOP = (A2_HI * LN2HI * p_hi(D100) ** 2) / (K_LO * L100_LO)
EPS_D1 = (A2_HI * LN2HI * Fraction(100)) / (K_LO * (1 + ln_bounds(6)[0]))
check("eps_at_1e100_below_1_4e-8", EPS_TOP < Fraction(14, 10**9))
check("eps_at_d1_below_1_4e-8", EPS_D1 < Fraction(14, 10**9))
# N2a: log branch monotone: L(t) >= P(t) reduces to 1 + ln6 >= ln(1/ln2+1/ln3)+delta
check("N2_log_branch_L_ge_P",
      1 + ln_bounds(6)[0] >= ln_bounds(1 / LN2LO + 1 / LN3LO)[1] + DELTA_HI)
# N2b: dP/du = t/(t + ln2/ln3) >= 1/2 for t >= 1 reduces to ln2/ln3 <= 1
check("N2_log_branch_dPdu_ge_half", LN2HI / LN3LO <= 1)
# N2c: constant branch decreasing (L increasing) is structural; endpoint d=1 done.
# N2d: tail (3ln2 + ln d)/(K L(d)) increasing in d  <=>  3 ln2 <= 1 + ln 6
check("N2_tail_monotone_3ln2_le_1_plus_ln6", 3 * LN2HI <= 1 + ln_bounds(6)[0])
TAIL_TOP = (3 * LN2HI + ln_bounds(D100)[1]) / (K_LO * L100_LO)
check("tail_at_1e100_below_1e-12", TAIL_TOP < Fraction(1, 10**12))
DATA["eps"] = {"at_1e100": float(EPS_TOP), "at_d1": float(EPS_D1)}
DATA["tail_at_1e100"] = float(TAIL_TOP)

# ------------------------- 4. linear ceiling gamma = 9.4e13: point + N1 slope

GAMMA = Fraction(94 * 10**12)
LAM_HI = ln_bounds(Fraction(10) ** 100)[1]
LAM_LO = LN2LO

# point step (re-certification with my brackets): R_lam(gamma*lam)/lam <= gamma*ln3
T_HI = GAMMA * LAM_HI
inc = A2_HI * LN2HI * p_hi(T_HI) ** 2 + K_HI * (
    1 + ln_bounds(2 * T_HI + 2 + LAM_HI / LN2LO)[1])
T_LO = GAMMA * LAM_LO
dec = (LN2HI * (2 + ln_bounds(T_LO + LAM_LO / LN3LO)[1] / LN2LO)
       + ln_bounds(Fraction(360) / LN2LO)[1]
       + Fraction(133, 10) * ln_bounds(T_LO)[1]) / LAM_LO
check("linear_9_4e13_point_step_cap_1e100", inc + dec <= GAMMA * LN3LO)
# the decreasing-piece certificate c >= 20 (piece = [c + 14.3 ln lam]/lam):
c_dec_lo = (2 * LN2LO + ln_bounds(GAMMA + 1 / LN3HI)[0]
            + ln_bounds(Fraction(360) / LN2HI)[0]
            + Fraction(133, 10) * ln_bounds(GAMMA)[0])
check("linear_dec_piece_monotone_c_ge_20", c_dec_lo >= 20)
# N1 slope step: U(gamma*lam) = 2 A2 ln2 P(gamma*lam)/gamma + 14.3/(gamma*lam)
#                + K/gamma  <  ln 3, uniformly over lam in [ln2, ln 1e100]
u_top = (2 * A2_HI * LN2HI * p_hi(T_HI) / GAMMA
         + Fraction(143, 10) / (GAMMA * LAM_LO) + K_HI / GAMMA)
check("N1_slope_step_U_below_ln3", u_top < LN3LO)
DATA["linear"] = {"inc": float(inc), "dec": float(dec),
                  "gamma_ln3": float(GAMMA * LN3LO), "U_top": float(u_top)}

# mutation: the plan's 7.5e13 line is directly refuted at M = 3 — the true
# envelope still exceeds t ln3 just above the line (sound side: envelope_lo).
lam3_lo, lam3_hi = ln_bounds(3)
t_plan = Fraction(int(Fraction(75 * 10**12) * LN3HI) + 1)
check("mutation_7_5e13_line_refuted_at_M3",
      t_plan * LN3HI < envelope_lo(t_plan, lam3_lo))
# mutation with teeth in the OTHER direction: gamma = 5e11 must FAIL the point step
g_bad = Fraction(5 * 10**11)
tb_hi = g_bad * LAM_HI
inc_b = A2_HI * LN2HI * p_hi(tb_hi) ** 2 + K_HI * (
    1 + ln_bounds(2 * tb_hi + 2 + LAM_HI / LN2LO)[1])
tb_lo = g_bad * LAM_LO
dec_b = (LN2HI * (2 + ln_bounds(tb_lo + LAM_LO / LN3LO)[1] / LN2LO)
         + ln_bounds(Fraction(360) / LN2LO)[1]
         + Fraction(133, 10) * ln_bounds(tb_lo)[1]) / LAM_LO
check("mutation_gamma_5e11_fails_point_step", inc_b + dec_b > g_bad * LN3LO)

# ------------------------------------------- 5. Psi_0(3) + fixpoint conditions

W_HI = A2_HI * LN2HI + K_HI
lam3c_hi = lam3_hi
c3_hi = 2 * lam3c_hi * W_HI / LN3LO
a3_hi = 11 + ln_bounds(lam3c_hi)[1]
psi0_3 = 4 * c3_hi * (a3_hi + ln_bounds(c3_hi)[1]) ** 2
check("psi0_3_consistent_with_printed_3_427e16",
      Fraction(340, 100) * 10**14 < psi0_3 / 100 <= Fraction(3428, 1000) * 10**14)
check("bank_escape_cap_M3_consistent_6_85e16",
      Fraction(680, 100) * 10**15 < 2 * psi0_3 / 10 <= Fraction(6855, 1000) * 10**15)
# fixpoint side conditions on the lower bracket of c_M, worst at M = 1
W_LO = A2_LO * LN2LO + K_LO
c1_lo = 2 * LN2LO * W_LO / LN3HI
v1_lo = (11 + ln_bounds(LN2LO)[0]) + ln_bounds(c1_lo)[0]
check("fixpoint_v_at_least_21", v1_lo >= 21)
check("fixpoint_v_ge_log4_plus_2logv_at_21",
      Fraction(21) >= ln_bounds(4)[1] + 2 * ln_bounds(21)[1])
check("fixpoint_A_at_least_10", 11 + ln_bounds(LN2LO)[0] >= 10)
# elementary envelope steps, my endpoints
check("env_step_8ln2_gt_5", 8 * LN2LO > 5)
check("env_step_inv_ln2_plus_inv_ln3_lt_e",
      1 / LN2LO + 1 / LN3LO < Fraction(271828, 100000))
check("env_step_ln2_times_3_minus_inv_ln3_ge_1", LN2LO * (3 - 1 / LN3LO) >= 1)
check("env_step_ln_360_over_ln2_le_200",
      ln_bounds(Fraction(360) / LN2LO)[1] <= 200)
DATA["psi0_3"] = float(psi0_3)

# ------------------------------------ 6. N3: share floor, universal threshold

# symbolic reduction: in bits, with L = log(6ed), the floor (5.3) reads
#     log2 m >= d/(kappa_b L) - (lambda' + ln2 + 1e-12)/ln2,
# where kappa_b = (1+eps) K ln2 / ln3 and eps <= 1.4e-8 (certified above).
# So log2 m >= d/(1.66e12 L) follows once, with s := 1/kappa_b - 1/1.66e12,
#     s d/L >= (lambda' + ln2 + 1e-12)/ln2.
# For d >= 1e15 (lambda'+1) L the left side is at least 1e15 (lambda'+1) s,
# and the right side is below (lambda'+1)/ln2, because ln2 + 1e-12 < 1.
# Hence, for all lambda' >= log2 and all such d at once, it suffices that
#     s >= 1/(ln2 * 1e15).
KB_HI = (1 + Fraction(14, 10**9)) * K_HI * LN2HI / LN3LO
S_LO = 1 / KB_HI - Fraction(1, 166 * 10**10)
check("N3_share_floor_universal_threshold",
      S_LO >= 1 / (LN2LO * Fraction(10) ** 15))
DATA["share"] = {"kappa_b_hi": float(KB_HI), "s_lo": float(S_LO),
                 "needed": float(1 / (LN2LO * Fraction(10) ** 15))}
# and the coefficient form 2.4e12 in (5.3): (1+eps) K / ln3 <= 2.4e12*ln...
check("floor_5_3_coefficient_2_4e12",
      (1 + Fraction(14, 10**9)) * K_HI / LN3LO <= Fraction(24, 10) * 10**12 * 1)

# ------------------------------------------------- 7. probe 3^n law, my own

ok_ord = True
for n in range(2, 13):
    M = 3 ** n
    o, v = 1, 8 % M
    while v != 1:
        v = v * 8 % M
        o += 1
    ok_ord &= (o == max(1, 2 * 3 ** (n - 2)))
check("probe_ord_8_mod_3n_2x3nm2", ok_ord)

ok_coset = True
for n in range(2, 10):
    M = 3 ** n
    sub = set()
    v = 1
    for _ in range(2 * 3 ** (n - 2)):
        sub.add(v)
        v = v * 8 % M
    want = {r for r in range(1, M) if r % 3 and r % 9 in (1, 8)}
    ok_coset &= (sub == want)
    inv2 = pow(2, -1, M)
    cos = {(inv2 * s) % M for s in sub}
    want2 = {r for r in range(1, M) if r % 3 and r % 9 in (4, 5)}
    ok_coset &= (cos == want2)
check("probe_coset_8_pm1_mod9_and_2inv_coset_45_mod9", ok_coset)

ok_formula = True
for n in range(6, 10):
    M, inv2 = 3 ** n, pow(2, -1, 3 ** n)
    period = 2 * 3 ** (n - 2)
    inv8 = pow(8, -1, M)
    reps = []
    v = inv2
    for _ in range(period):
        reps.append(v)
        v = v * inv8 % M
    hmax = 1
    while 2 ** (hmax + 1) < M:
        hmax += 1
    for H in range(1, hmax + 1):
        bad_walk = sum(1 for r in reps if r <= 2 ** H)
        direct = sum(1 for r in range(1, 2 ** H + 1) if r % 9 in (4, 5))
        formula = (2 ** H + 5) // 9 + (2 ** H + 4) // 9
        ok_formula &= (bad_walk == direct == formula)
    ok_formula &= (min(reps) == 4 and reps.index(4) == period - 1)
check("probe_badset_walk_eq_direct_eq_formula_and_min4_at_period_minus_1",
      ok_formula)

# polynomial break: c0 = 1e6, p = 10 first fails at H = 87, hosted in-range
c0, p = 10**6, 10
first = next(H for H in range(1, 200)
             if (2**H + 5) // 9 + (2**H + 4) // 9 > c0 * H**p)
check("probe_polynomial_break_first_at_H87", first == 87)
check("probe_H87_hosted_in_range_2_87_lt_3_55", 2**87 < 3**55)

# S-unit rung: 7153 = 23*311, |2^19 - 3^12| = 7153, ord_7153(2) = 1705,
# phi = 6820 = 4*1705, pole 2^370 ≡ 13 (mod 7153)
check("probe_sunit_7153_facts",
      23 * 311 == 7153 and abs(2**19 - 3**12) == 7153
      and 22 * 310 == 6820 == 4 * 1705)
o, v = 1, 2 % 7153
while v != 1:
    v = v * 2 % 7153
    o += 1
check("probe_sunit_ord2_is_1705", o == 1705)
check("probe_sunit_pole_2_370_is_13", pow(2, 370, 7153) == 13)

# ------------------------------------------------ 8. C->T seam, brute sanity

def C_step(n: int) -> int:
    return n // 2 if n % 2 == 0 else 3 * n + 1


def T_step(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


ok_seam = True
for seed in list(range(1, 400)) + [27, 703, 26623]:
    # build C-orbit long enough, then check T^k = C^{j(k)} with j strictly
    # increasing per the lemma's construction
    c_orbit = [seed]
    for _ in range(3000):
        c_orbit.append(C_step(c_orbit[-1]))
    x, j = seed, 0
    for _ in range(900):
        ok_seam &= (c_orbit[j] == x)
        j += 1 if x % 2 == 0 else 2
        x = T_step(x)
        if j >= len(c_orbit):
            break
check("seam_T_orbit_is_C_subsequence_with_the_lemma_indexing", ok_seam)

# --------------------------------------------------------------------- close

failed = [k for k, v in CHECKS.items() if not v]
out = {"checks": CHECKS, "data": DATA, "failed": failed}
output = (Path(sys.argv[1]) if len(sys.argv) > 1 else
          Path(__file__).with_name("output") / "resolve_recheck_results.json")
output.parent.mkdir(parents=True, exist_ok=True)
with open(output, "w") as fh:
    json.dump(out, fh, indent=1, default=str)
print(f"{len(CHECKS) - len(failed)}/{len(CHECKS)} certificates hold")
print("RESULT " + ("PASS" if not failed else "FAIL: " + ", ".join(failed)))
sys.exit(0 if not failed else 1)
