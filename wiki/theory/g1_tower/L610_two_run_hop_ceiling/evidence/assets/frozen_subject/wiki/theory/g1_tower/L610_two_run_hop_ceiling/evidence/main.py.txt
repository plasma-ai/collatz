#!/usr/bin/env python3
"""Certificates for the DISPLAYED bounded-bank hop ceiling and the kappa=1 floor.

Two statements are certified here, both composed from
L591(A.4)/(C.2)/(C.3), L328 and L379 -- cited, never re-derived:

A. THE DISPLAYED CEILING.  A closed-form Psi_0(M), written out in the claim
   text with no search and no enumeration, bounds d for every L379 anchor hop
   with both endpoint mantissas <= M; a monotone refinement
   Psi_{k+1} = R_M(Psi_k)/log 3 tightens it, every stage a theorem, converging
   in a handful of steps to within a few percent of the envelope's own
   crossover.  This replaces the dovetailed certified search with a printed
   formula.

B. THE kappa = 1 SOURCE FLOOR.  In C(d) = A_2 log2 P(d)^2 + K log(6ed) the
   archimedean term outweighs the 2-adic term by ten orders of magnitude, so
   the low-landing source floor is a kappa = 1 floor -- the exponent the plan
   asked for -- with certified relative error below 2e-8 for every d <= 1e100.
   No import beyond L591 as filed is used.

Every decision is an exact comparison of integers or fractions.Fraction; no
floats enter any certificate (floats appear only in printed diagnostics).

No novelty is claimed (standing embargo pending the scout's prior-art verdict);
the components are classical and named as such.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
from typing import Any


# --------------------------------------------------------------- certified logs

SCALE = 1 << 160          # every bracket is snapped outward to this denominator


def snap(lo: Fraction, hi: Fraction) -> tuple[Fraction, Fraction]:
    """Widen a bracket outward onto the fixed dyadic grid.

    Snapping keeps every certificate valid (the interval only grows) while
    stopping Fraction denominators from compounding through the fixpoint
    iteration, which is what makes the exact chain tractable.
    """

    return (Fraction((lo * SCALE).__floor__(), SCALE),
            Fraction(-((-hi * SCALE).__floor__()), SCALE))


def _atanh_series(x: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Bounds on log x for x in [1,2), snapping every iterate to the grid.

    All series terms are positive (z > 0), so accumulating the low iterates into
    the low sum and the high iterates into the high sum keeps both sides valid,
    and the omitted tail is bounded geometrically by the high iterate.
    """

    if x == 1:
        return Fraction(0), Fraction(0)
    z_lo, z_hi = snap((x - 1) / (x + 1), (x - 1) / (x + 1))
    z2_lo, z2_hi = snap(z_lo * z_lo, z_hi * z_hi)
    sum_lo = sum_hi = Fraction(0)
    p_lo, p_hi = z_lo, z_hi
    for k in range(terms):
        sum_lo += 2 * p_lo / (2 * k + 1)
        sum_hi += 2 * p_hi / (2 * k + 1)
        p_lo, p_hi = snap(p_lo * z2_lo, p_hi * z2_hi)
        sum_lo, sum_hi = snap(sum_lo, sum_hi)
    tail = 2 * p_hi / ((2 * terms + 1) * (1 - z2_hi))
    return snap(sum_lo, sum_hi + tail)


LN2 = _atanh_series(Fraction(2), 200)   # log 2 via z = 1/3


def ln_bounds(x: Fraction | int, terms: int = 200) -> tuple[Fraction, Fraction]:
    """Certified rational bracket on log x, x > 0, by dyadic normalization.

    The argument itself is first widened onto the grid, so the returned bracket
    covers log of the true x even though the series runs on grid points.
    """

    x = Fraction(x)
    if x <= 0:
        raise ValueError("positive argument required")
    x_lo, x_hi = snap(x, x)
    out: list[Fraction] = []
    for side, value in ((0, x_lo), (1, x_hi)):
        shift = 0
        while value >= 2:
            value /= 2
            shift += 1
        while value < 1:
            value *= 2
            shift -= 1
        value = snap(value, value)[side]
        lo, hi = _atanh_series(value, terms)
        if side == 0:
            out.append(lo + shift * (LN2[0] if shift >= 0 else LN2[1]))
        else:
            out.append(hi + shift * (LN2[1] if shift >= 0 else LN2[0]))
    return snap(out[0], out[1])


LN3 = ln_bounds(3)
LN2LO, LN2HI = LN2
LN3LO, LN3HI = LN3
LOG2_3_HI = LN3HI / LN2LO


# ------------------------------------------------------- L591's own constants

# C_A = 24 * (7/5) * 30^6 * 3^(9/2)  (L591:96, C_A log3 log2 = 24 K_3)
SQRT3_LO = Fraction(17320508075688772, 10**16)   # both squares are compared
SQRT3_HI = Fraction(17320508075688773, 10**16)   # with 3 exactly in main()
C_A_LO = 24 * Fraction(7, 5) * 30**6 * 3**4 * SQRT3_LO
C_A_HI = 24 * Fraction(7, 5) * 30**6 * 3**4 * SQRT3_HI
K_LO = C_A_LO * LN3LO * LN2LO
K_HI = C_A_HI * LN3HI * LN2HI

# A_2 = 48 log3 / (log2)^4   (L591:193, the (C.2) prefactor)
A2_LO = 48 * LN3LO / LN2HI**4
A2_HI = 48 * LN3HI / LN2LO**4

# delta = log log 2 + 2/5     (L591:194)
DELTA_LO = ln_bounds(LN2LO)[0] + Fraction(2, 5)
DELTA_HI = ln_bounds(LN2HI)[1] + Fraction(2, 5)

# L328: |A - d log2 3| > 1 / (360 d^(133/10))  (tier 1, read live; EIM(14.3, 360, 1))
L328_KAPPA = 360
L328_EXP = Fraction(133, 10)


def lam_bounds(M: int) -> tuple[Fraction, Fraction]:
    """lambda_M = log max(M,2)."""

    return ln_bounds(max(M, 2))


# --------------------------------------------- the envelope R_M (both faces)

def g_cap_hi(t: Fraction, lam_hi: Fraction) -> Fraction:
    """Upper bound on G_M(t): the (C.2) branch max'd with the (C.3) branch."""

    inner_hi = ln_bounds(t / LN2LO + 1 / LN3LO)[1] + DELTA_HI
    p_hi = max(inner_hi, Fraction(10))
    c2 = A2_HI * lam_hi * p_hi**2
    c3 = 2 + ln_bounds(t + lam_hi / LN3LO)[1] / LN2LO
    return max(c2, c3)


def envelope_hi(t: Fraction, lam_hi: Fraction, k_hi: Fraction = K_HI) -> Fraction:
    """Upper bound on max{R_M^{!=}(t), R_M^{=}(t)} -- the two ratio faces."""

    g = g_cap_hi(t, lam_hi)
    arch_ne = k_hi * lam_hi * (1 + ln_bounds(2 * t + 2 + lam_hi / LN2LO)[1])
    arch_eq = ln_bounds(Fraction(L328_KAPPA) / LN2LO)[1] + L328_EXP * ln_bounds(t)[1]
    return g * LN2HI + max(arch_ne, arch_eq)


def g_cap_lo(t: Fraction, lam_lo: Fraction) -> Fraction:
    """Lower bound on G_M(t): the same two branches with every bracket reversed."""

    inner_lo = ln_bounds(t / LN2HI + 1 / LN3HI)[0] + DELTA_LO
    p_lo = max(inner_lo, Fraction(10))
    c2 = A2_LO * lam_lo * p_lo**2
    c3 = 2 + ln_bounds(t + lam_lo / LN3HI)[0] / LN2HI
    return max(c2, c3)


def envelope_lo(t: Fraction, lam_lo: Fraction) -> Fraction:
    """Lower bound on max{R_M^{!=}(t), R_M^{=}(t)}: a t it exceeds is truly permitted."""

    g = g_cap_lo(t, lam_lo)
    arch_ne = K_LO * lam_lo * (1 + ln_bounds(2 * t + 2 + lam_lo / LN2HI)[0])
    arch_eq = ln_bounds(Fraction(L328_KAPPA) / LN2HI)[0] + L328_EXP * ln_bounds(t)[0]
    return g * LN2LO + max(arch_ne, arch_eq)


def psi0(M: int) -> tuple[Fraction, dict[str, Any]]:
    """The DISPLAYED closed-form seed: Psi_0(M) = 4 c_M (11 + log lam + log c_M)^2."""

    lam_lo, lam_hi = lam_bounds(M)
    w_hi = A2_HI * LN2HI + K_HI                      # W = A_2 log2 + K
    c_hi = 2 * lam_hi * w_hi / LN3LO                 # c_M = 2 lam W / log3
    a_hi = 11 + ln_bounds(lam_hi)[1]                 # A = 11 + log lam_M
    value = 4 * c_hi * (a_hi + ln_bounds(c_hi)[1]) ** 2
    return value, {
        "lambda_M": [str(lam_lo), str(lam_hi)],
        "c_M_upper": float(c_hi),
        "A_upper": float(a_hi),
        "Psi_0": float(value),
    }


def refine(M: int, rounds: int = 8) -> tuple[Fraction, list[Fraction]]:
    """Monotone refinement Psi_{k+1} = envelope(Psi_k)/log3; each stage a theorem."""

    _, lam_hi = lam_bounds(M)
    t, _ = psi0(M)
    trace = [t]
    for _ in range(rounds):
        nxt = envelope_hi(t, lam_hi) / LN3LO
        if nxt >= t:
            break
        t = nxt
        trace.append(t)
    return t, trace


def true_crossover(M: int, k_hi: Fraction = K_HI) -> int:
    """Largest integer t whose envelope still exceeds t log3 (the fixpoint itself)."""

    _, lam_hi = lam_bounds(M)
    lo, hi = 1, 1
    while Fraction(hi) * LN3LO < envelope_hi(Fraction(hi), lam_hi, k_hi):
        lo, hi = hi, hi * 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if Fraction(mid) * LN3LO < envelope_hi(Fraction(mid), lam_hi, k_hi):
            lo = mid
        else:
            hi = mid
    return lo


# ----------------------------------------------- the elementary envelope steps

def elementary_envelope_certificates() -> dict[str, bool]:
    """The four algebraic bounds Psi_0's derivation uses, certified exactly."""

    # (i) 2d + 2 + lam/log2 <= 8 d lam for every d >= 1, lam >= log2.
    #     Suffices: log2*(8d - 1/log2) >= 2d + 2  <=>  d(8 log2 - 2) >= 3,
    #     and 8 log2 - 2 > 3 already at d = 1.
    step_i = 8 * LN2LO - 2 > 3
    # (ii) d/log2 + 1/log3 <= e*d for d >= 1: 1/log2 + 1/log3 < e.
    e_lo = Fraction(271828, 100000)
    step_ii = 1 / LN2LO + 1 / LN3LO < e_lo
    # (iii) 1 + lam/log3 <= 3 lam for lam >= log2.
    step_iii = LN2LO * (3 - 1 / LN3LO) >= 1
    # (iv) log(360/log2) <= 20*(11 - 1) and 133/10 <= 20.
    step_iv = (ln_bounds(Fraction(L328_KAPPA) / LN2LO)[1] <= 200
               and L328_EXP <= 20)
    # (v) A = 11 + log lam >= 10, i.e. lam >= 1/e; and K*lam >= 20; and
    #     c_M >= e^11; and v = A + log c_M >= 21; and v >= log4 + 2 log v at 21.
    step_v_a = 11 + ln_bounds(LN2LO)[0] >= 10
    step_v_b = K_LO * LN2LO >= 20
    c_lo_at_1 = 2 * lam_bounds(1)[0] * (A2_LO * LN2LO + K_LO) / LN3HI
    step_v_c = ln_bounds(c_lo_at_1)[0] >= 11         # c_M is least at M = 1
    v_lo = (11 + ln_bounds(LN2LO)[0]) + ln_bounds(c_lo_at_1)[0]
    step_v_d = v_lo >= 21
    step_v_e = Fraction(21) >= ln_bounds(4)[1] + 2 * ln_bounds(21)[1]
    # (vi) log2 3 < 8/5 (used for max(d,A) < B_M(d)).
    step_vi = LOG2_3_HI < Fraction(8, 5)
    return {
        "envelope_2d_plus_2_plus_lam_over_log2_le_8_d_lam": bool(step_i),
        "inner_log_argument_le_e_times_d": bool(step_ii),
        "one_plus_lam_over_log3_le_3_lam": bool(step_iii),
        "L328_face_dominated_by_20S": bool(step_iv),
        "A_at_least_10": bool(step_v_a),
        "K_lambda_at_least_20": bool(step_v_b),
        "c_M_at_least_e11": bool(step_v_c),
        "v_at_least_21": bool(step_v_d),
        "v_ge_log4_plus_2logv_at_21": bool(step_v_e),
        "log2_3_below_8_over_5": bool(step_vi),
    }


# --------------------------------------------------------- the kappa = 1 floor

def kappa_one_certificates(d_max_pow10: int = 100) -> dict[str, Any]:
    """C(d) <= (1+eps) K log(6ed) with eps tiny, and the tail term negligible."""

    d = Fraction(10) ** d_max_pow10
    p_hi = max(ln_bounds(d / LN2LO + 1 / LN3LO)[1] + DELTA_HI, Fraction(10))
    log6ed_lo = 1 + ln_bounds(6 * d)[0]
    eps_hi = (A2_HI * LN2HI * p_hi**2) / (K_LO * log6ed_lo)
    # the (3 log2 + log d) / (K log(6ed)) tail, at both ends of the range
    tail_hi_big = (3 * LN2HI + ln_bounds(d)[1]) / (K_LO * log6ed_lo)
    tail_hi_small = (3 * LN2HI + 0) / (K_LO * (1 + ln_bounds(6)[0]))
    return {
        "d_max": f"1e{d_max_pow10}",
        "eps_upper_bound": float(eps_hi),
        "eps_below_2e-8": bool(eps_hi < Fraction(2, 10**8)),
        "tail_upper_bound_at_d_max": float(tail_hi_big),
        "tail_upper_bound_at_d_1": float(tail_hi_small),
        "tail_below_1e-12": bool(tail_hi_big < Fraction(1, 10**12)
                                 and tail_hi_small < Fraction(1, 10**12)),
        "kappa_1_coefficient_K_over_log3": float(K_HI / LN3LO),
        "archimedean_to_2adic_ratio": float(K_LO / (A2_HI * LN2HI)),
    }


def c2_constant_branch_certificate() -> dict[str, Any]:
    """theta = exp(10 - log log 2 - 2/5) exceeds 21301: the log-d-free regime.

    This is a specialization of L591(C.2) as filed -- the range on which its own
    max{.,10} bracket equals 10 -- not a new import.
    """

    best = 0
    for cand in (21290, 21300, 21301, 21302, 21310, 21320):
        if ln_bounds(cand)[1] <= 10 - DELTA_LO:
            best = cand
    coefficient_lo = Fraction(best) - 1 / LN3LO
    cap_hi = 100 * A2_HI
    return {
        "largest_certified_rational_below_theta": best,
        "regime_coefficient_lower_bound": float(coefficient_lo),
        "plan_quoted": 21300,
        "regime_coefficient_at_least_21300": bool(coefficient_lo >= 21300),
        "d_free_cap_coefficient_upper": float(cap_hi),
        "sign_of_filed_statement": "v_2(3^d m - 1)  (L591:193, the hop's own sign)",
        "note": ("the regime hypothesis d <= C log H_m is self-referential, so by "
                 "itself it yields only log H_m >= d/C; the kappa = 1 exponent "
                 "comes from A.4's first-power log(eB), not from this branch"),
    }


def linear_ceiling_certificate(gamma: int, lam_cap_pow10: int) -> dict[str, Any]:
    """Certify d <= gamma * lambda_M for EVERY M with lambda_M <= log(10^cap).

    The envelope divided by lambda splits into pieces increasing in lambda and
    pieces decreasing in lambda; bounding each at the endpoint where it is
    largest gives a single sufficient inequality, so one exact comparison covers
    the whole range of conductors -- no per-M search.
    """

    lam_hi = ln_bounds(10**lam_cap_pow10)[1]
    lam_min = LN2LO
    g = Fraction(gamma)

    # increasing-in-lambda pieces, evaluated at lambda = lam_hi
    t_hi = g * lam_hi
    p_hi = max(ln_bounds(t_hi / LN2LO + 1 / LN3LO)[1] + DELTA_HI, Fraction(10))
    inc = A2_HI * LN2HI * p_hi**2 + K_HI * (
        1 + ln_bounds(2 * t_hi + 2 + lam_hi / LN2LO)[1])

    # decreasing-in-lambda pieces, evaluated at lambda = lam_min
    t_lo = g * lam_min
    dec = (LN2HI * (2 + ln_bounds(t_lo + lam_min / LN3LO)[1] / LN2LO)
           + ln_bounds(Fraction(360) / LN2LO)[1]
           + L328_EXP * ln_bounds(t_lo)[1]) / lam_min

    holds = inc + dec <= g * LN3LO
    return {
        "gamma": gamma,
        "lambda_cap": f"log(1e{lam_cap_pow10})",
        "lambda_cap_value": float(lam_hi),
        "increasing_part_at_cap": float(inc),
        "decreasing_part_at_log2": float(dec),
        "gamma_times_log3": float(g * LN3LO),
        "certified": bool(holds),
    }


def least_certified_gamma(lam_cap_pow10: int) -> int:
    """Smallest gamma on a 5e11 grid for which the linear certificate closes."""

    step = 5 * 10**11
    gamma = step
    while not linear_ceiling_certificate(gamma, lam_cap_pow10)["certified"]:
        gamma += step
        if gamma > 10**15:
            raise RuntimeError("no gamma found below 1e15")
    return gamma


def bank_escape_and_share() -> dict[str, Any]:
    """The two corollaries of the ceiling and the floor, certified numerically.

    (a) BANK ESCAPE: an explicit finite cap on the number of bounded-bank hops a
        divergent orbit can ever make -- ceil(M/2) * Psi_0(M).
    (b) MANTISSA SHARE: past an explicit threshold on d, a low landing forces a
        floor on the fraction of the source anchor's bit length carried by the
        mantissa rather than by the bank.
    """

    counts = []
    for M in (3, 31, 10**3, 10**6, 10**12):
        seed, _ = psi0(M)
        counts.append({
            "M": M,
            "odd_mantissas": -(-M // 2),
            "Psi_0": float(seed),
            "hop_cap_ever": float(-(-M // 2) * seed),
        })

    # (b) with d >= 1e15 (lambda' + 1) log(6ed): log2 m >= d / (L * log(6ed))
    rows = []
    ok = True
    for lam_pow in (0, 3, 12):
        lam_hi = ln_bounds(10**lam_pow if lam_pow else 2)[1]
        for d_pow in (20, 40, 100):
            d = Fraction(10) ** d_pow
            log6ed_lo = 1 + ln_bounds(6 * d)[0]
            log6ed_hi = 1 + ln_bounds(6 * d)[1]
            threshold = Fraction(10) ** 15 * (lam_hi + 1) * log6ed_hi
            if d < threshold:
                rows.append({"lambda_pow10": lam_pow, "d": f"1e{d_pow}",
                             "past_threshold": False})
                continue
            # exact floor from (5.3), converted to base 2
            eps = Fraction(2, 10**8)
            main_term = d * LN3LO / ((1 + eps) * K_HI * log6ed_hi * LN2HI)
            deduct = (lam_hi + LN2HI + Fraction(1, 10**12)) / LN2LO
            log2m_lo = main_term - deduct
            share_denom = Fraction(166, 100) * 10**12 * log6ed_hi + 1
            claim = log2m_lo >= d / (Fraction(166, 100) * 10**12 * log6ed_hi)
            ok &= bool(claim)
            rows.append({
                "lambda_pow10": lam_pow, "d": f"1e{d_pow}",
                "past_threshold": True,
                "log2_m_lower_bound": float(log2m_lo),
                "share_lower_bound": float(1 / share_denom),
                "share_form_certified": bool(claim),
            })
    return {
        "bank_escape_caps": counts,
        "mantissa_share_rows": rows,
        "mantissa_share_all_certified": bool(ok),
        "share_coefficient": "1 / (1.66e12 * log(6ed) + 1)",
    }


# ------------------------------------------------- falsifier / mutation controls

def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def ceiling_respected(realized: list[int], ceiling: Fraction) -> bool:
    """Some hop was seen and every realized bank length is at most the ceiling."""

    return bool(realized) and all(Fraction(d) <= ceiling for d in realized)


def realized_hop_control(seed_max: int, bank_cap: int) -> dict[str, Any]:
    """No realized bounded-bank hop may exceed the displayed ceiling.

    Its named failing input is the ceiling one below the largest realized d:
    the same comparison must report that mutated ceiling as violated.
    """

    bound, _ = refine(bank_cap)
    realized: set[int] = set()
    checked = 0
    cache: dict[int, tuple[int, int, int, int, int]] = {}
    for seed in range(1, seed_max):
        x = seed
        while x % 2 == 0:
            x //= 2
        while x != 1:
            row = cache.get(x)
            if row is None:
                d = v2(x + 1)
                m = (x + 1) >> d
                even = 3**d * m - 1
                g = v2(even)
                xp = even >> g
                dp = v2(xp + 1)
                mp = (xp + 1) >> dp
                row = (d, m, xp, mp, g)
                cache[x] = row
            d, m, xp, mp, _ = row
            if m <= bank_cap and mp <= bank_cap:
                checked += 1
                realized.add(d)
            x = xp
    lengths = sorted(realized)
    worst = max(lengths, default=0)
    return {
        "bank_cap_M": bank_cap,
        "bounded_bank_hops_seen": checked,
        "largest_realized_d": worst,
        "displayed_ceiling": float(bound),
        "ceiling_respected": ceiling_respected(lengths, bound),
        "mutated_ceiling": worst - 1,
        "mutated_ceiling_detected": not ceiling_respected(lengths, Fraction(worst - 1)),
    }


def mutation_controls() -> dict[str, Any]:
    """Deliberately wrong ceilings must be detected by the envelope test."""

    out: dict[str, Any] = {}
    # (1) the plan's strict line 7.5e13 * ln M is NOT a ceiling: the envelope
    #     still exceeds t log3 at t just above it, at M = 3 (lower brackets).
    lam_lo, _ = lam_bounds(3)
    plan_line = Fraction(75 * 10**12) * LN3HI
    t = Fraction(int(plan_line) + 1)
    out["plan_line_7_5e13_lnM_is_not_a_ceiling_at_M3"] = bool(
        t * LN3HI < envelope_lo(t, lam_lo)
    )
    out["plan_line_value_at_M3"] = float(plan_line)
    out["envelope_crossover_at_M3"] = true_crossover(3)
    # (2) shrinking K by 10^3 inside the envelope moves its crossover down; the
    #     unmutated lower envelope must still permit the t just above it.  With
    #     K unchanged the same test fails, since that t lies past the crossover.
    shrunk_crossover = true_crossover(3, K_HI / 1000)
    shrunk = Fraction(shrunk_crossover + 1)
    out["mutation_K_over_1000_crossover_at_M3"] = shrunk_crossover
    out["mutation_K_over_1000_ceiling_refuted"] = bool(
        shrunk * LN3HI < envelope_lo(shrunk, lam_lo)
    )
    # (3) the displayed seed must dominate the crossover at every tested M.
    dominates = []
    for M in (1, 3, 31, 10**3, 10**6, 10**12, 10**30):
        seed, _ = psi0(M)
        dominates.append(Fraction(true_crossover(M)) <= seed)
    out["Psi_0_dominates_crossover_at_all_tested_M"] = bool(all(dominates))
    return out


# -------------------------------------------------------------------- driver

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-max", type=int, default=20_000)
    parser.add_argument("--bank-cap", type=int, default=31)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("output") / "main_results.json")
    args = parser.parse_args()

    rows = []
    traces = []
    for M in (1, 3, 31, 10**3, 10**6, 10**12, 10**30, 10**100):
        seed, _ = psi0(M)
        refined, trace = refine(M)
        crossing = true_crossover(M)
        lam_lo, lam_hi = lam_bounds(M)
        traces.append((trace, refined, crossing))
        rows.append({
            "M": f"1e{len(str(M)) - 1}" if M >= 10**6 else M,
            "lambda_M": float(lam_hi),
            "Psi_0_displayed": float(seed),
            "Psi_refined": float(refined),
            "envelope_crossover": crossing,
            "refined_over_crossover": float(Fraction(refined) / crossing),
            "Psi_0_over_crossover": float(Fraction(seed) / crossing),
            "refined_over_lambda": float(Fraction(refined) / lam_lo),
            "refinement_trace": [float(x) for x in trace],
            "valid_upper_bound": bool(Fraction(crossing) <= refined <= seed),
        })

    elementary = elementary_envelope_certificates()
    kappa = kappa_one_certificates()
    c2 = c2_constant_branch_certificate()
    linear_1e100 = linear_ceiling_certificate(95 * 10**12, 100)
    linear_1e12 = linear_ceiling_certificate(90 * 10**12, 12)
    least_gamma = least_certified_gamma(100)
    plan_line_gamma = linear_ceiling_certificate(75 * 10**12, 100)
    corollaries = bank_escape_and_share()
    control = realized_hop_control(args.seed_max, args.bank_cap)
    mutations = mutation_controls()

    checks = {
        "sqrt3_bracket_by_exact_squaring": SQRT3_LO**2 < 3 < SQRT3_HI**2,
        "elementary_envelope_steps_all_certified": all(elementary.values()),
        "displayed_seed_is_a_valid_upper_bound_everywhere":
            all(row["valid_upper_bound"] for row in rows),
        "refinement_is_monotone_and_converges":
            all(len(trace) >= 2 and all(a >= b for a, b in zip(trace, trace[1:]))
                for trace, _, _ in traces),
        "refinement_within_2x_of_crossover":
            all(refined < 2 * crossing for _, refined, crossing in traces),
        "kappa_1_epsilon_below_2e-8": kappa["eps_below_2e-8"],
        "kappa_1_tail_below_1e-12": kappa["tail_below_1e-12"],
        "C2_log_d_free_regime_coefficient_at_least_21300":
            c2["regime_coefficient_at_least_21300"],
        "realized_bounded_bank_hops_respect_ceiling": control["ceiling_respected"],
        "mutation_ceiling_below_realized_d_detected":
            control["mutated_ceiling_detected"],
        "mutation_plan_line_detected":
            mutations["plan_line_7_5e13_lnM_is_not_a_ceiling_at_M3"],
        "mutation_shrunk_K_detected": mutations["mutation_K_over_1000_ceiling_refuted"],
        "mutation_seed_dominance": mutations["Psi_0_dominates_crossover_at_all_tested_M"],
        "linear_ceiling_9_5e13_certified_to_M_1e100": linear_1e100["certified"],
        "linear_ceiling_9e13_certified_to_M_1e12": linear_1e12["certified"],
        "plan_line_7_5e13_fails_the_linear_certificate":
            not plan_line_gamma["certified"],
        "mantissa_share_floor_certified": corollaries["mantissa_share_all_certified"],
    }

    result = {
        "all_pass": all(checks.values()),
        "arithmetic": "exact integers and fractions.Fraction; no floats in any decision",
        "scope": (
            "certificates for a displayed ceiling and a kappa=1 floor composed "
            "from L591(A.4)/(C.2)/(C.3), L328 and L379 as filed; the imported "
            "theorems are consumed, never verified here"
        ),
        "standing": ("No novelty is claimed (standing embargo pending the scout's "
                     "prior-art verdict); the components are classical and named "
                     "as such."),
        "checks": checks,
        "ceiling_table": rows,
        "elementary_envelope_certificates": elementary,
        "kappa_one_floor": kappa,
        "C2_constant_branch": c2,
        "realized_hop_control": control,
        "mutation_controls": mutations,
        "corollaries": corollaries,
        "linear_ceiling_certificates": {
            "gamma_9_5e13_to_M_1e100": linear_1e100,
            "gamma_9e13_to_M_1e12": linear_1e12,
            "least_certified_gamma_to_M_1e100": least_gamma,
            "plan_line_7_5e13_to_M_1e100": plan_line_gamma,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")

    for name, good in sorted(checks.items()):
        print(f"{'PASS' if good else 'FAIL'}  {name}")
    print()
    print(f"{'M':>6}  {'lambda':>8}  {'Psi_0 (displayed)':>20}  "
          f"{'Psi refined':>16}  {'crossover':>16}  {'ratio':>7}")
    for row in rows:
        print(f"{str(row['M']):>6}  {row['lambda_M']:8.3f}  "
              f"{row['Psi_0_displayed']:20.6g}  {row['Psi_refined']:16.6g}  "
              f"{row['envelope_crossover']:16d}  "
              f"{row['refined_over_crossover']:7.4f}")
    print()
    print("kappa=1 floor: eps <=", kappa["eps_upper_bound"],
          "| coefficient K/log3 =", kappa["kappa_1_coefficient_K_over_log3"],
          "| arch/2-adic =", kappa["archimedean_to_2adic_ratio"])
    print("C.2 constant branch: d <=",
          c2["regime_coefficient_lower_bound"], "* log H_m  =>  g <=",
          c2["d_free_cap_coefficient_upper"], "* log H_m (no log d)")
    print("linear ceiling: d <= 9.5e13 * lambda_M certified for all M <= 1e100:",
          linear_1e100["certified"], "| least certified gamma on a 5e11 grid:",
          least_gamma, "| plan's 7.5e13 certified:", plan_line_gamma["certified"])
    print("bank-escape caps:",
          [(r["M"], f"{r['hop_cap_ever']:.4g}") for r in corollaries["bank_escape_caps"]])
    print("mantissa-share floor certified:",
          corollaries["mantissa_share_all_certified"],
          "| form:", corollaries["share_coefficient"])
    print("realized-hop control:", control)
    print(f"wrote {args.output}")
    print("RESULT", "PASS" if result["all_pass"] else "FAIL")
    return 0 if result["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
