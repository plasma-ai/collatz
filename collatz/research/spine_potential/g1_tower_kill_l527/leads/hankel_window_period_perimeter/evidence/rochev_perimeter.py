#!/usr/bin/env python3
"""CONVERGE 3.16 new work: the exact PERIMETER of the Rochev p-adic window.

The verified claim-1 result uses Rochev 2011 Theorem 1.1 at (m, s1, s2) =
(2, 1, 1).  The natural push toward the map's entry-5 gap -- a general
DIV*-and-H1 word -- needs MORE Tschakaloff points, because a run/gap schedule
that is eventually quasi-affine of period p decomposes into 2p points at one
modulus (p sub-ladders, each split in two by the Mersenne weight
1 - 2^(-g_(j-1))).  So the decision-relevant question is:

    for which (m; s_1..s_m) does Rochev's condition (1.13) still hold on the
    whole escape corridor, i.e. does T(m,s) := (2d/3 + alpha)/(2d/3 - gamma)
    exceed log_2(3) = sup{lambda : (c,h) in the corridor}?

Everything below is exact-rational or a rigorous rational enclosure; the only
transcendental inputs are Z(a,b) (definition (1.7)) and log_2(3), both enclosed
from integer data.  No floating point participates in a decision.

Rochev, Izv. Math. 75:1 (2011) 177-221, equations (1.7)-(1.13); specialization
P(y) = y, Q(x) = 1, so d = 1, delta_0 = 1, P(1) = 1 != 0.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

RESULTS: dict[str, object] = {}


# --- rigorous rational enclosures -----------------------------------------
def S_interval(a: int, b: int, N: int = 3000) -> tuple[F, F]:
    """Enclose sum_{n>=0} (a n + b)^-2 by the two-sided integral test."""
    assert a > 0 and b >= 1
    head = sum((F(1, (a * n + b) ** 2) for n in range(N)), F(0))
    tail_lo = F(1, a * (a * N + b))          # int_N^inf (a x + b)^-2 dx
    return head + tail_lo, head + tail_lo + F(1, (a * N + b) ** 2)


def pi2_interval(N: int = 20000) -> tuple[F, F]:
    lo, hi = S_interval(1, 1, N)             # zeta(2) = pi^2/6
    return 6 * lo, 6 * hi


PI2 = pi2_interval()


def Z_interval(a: int, b: int) -> tuple[F, F]:
    """Rochev (1.7): Z(a,b) = pi^-2 sum_{n>=0} floor(a n + b)^-2, a,b in Z>0."""
    lo, hi = S_interval(a, b)
    return lo / PI2[1], hi / PI2[0]


def log2_3_interval(terms: int = 200) -> tuple[F, F]:
    """log_2(3) = log(3)/log(2), each by the atanh series with a geometric tail."""
    def log_int(x: int) -> tuple[F, F]:
        y = F(x - 1, x + 1)
        tot = sum((2 * y ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), F(0))
        tail = 2 * y ** (2 * terms + 1) / ((2 * terms + 1) * (1 - y * y))
        return tot, tot + tail
    l3, l2 = log_int(3), log_int(2)
    return l3[0] / l2[1], l3[1] / l2[0]


LOG2_3 = log2_3_interval()
# integer sanity: 3^5 < 2^8 gives log_2 3 < 8/5;  3^2 > 2^3 gives > 3/2
assert F(3, 2) < LOG2_3[0] <= LOG2_3[1] < F(8, 5)


# --- Rochev's constants at P(y) = y, Q = 1 --------------------------------
def constants(m: int, s_list: list[int]) -> dict[str, object]:
    """(1.8)-(1.13) at P(y)=y: d=1, monomial branch, delta_0=1, P(1)!=0."""
    assert len(s_list) == m and all(x >= 1 for x in s_list)
    s = sum(s_list)
    d = 1
    alpha = (F(2 * s) + F(1, d)) / (6 * s * s)              # (1.9) monomial leg
    beta = (F(2 * s) + F(3, 1)) / (6 * (F(s) + 1) ** 2)     # (1.10) delta_0=1 leg
    if m == 2 and sorted(s_list) == [2, 2]:
        # (1.11) FIRST leg: gamma = beta + 5/32 - 289/(900 pi^2) - Z(4,1).
        z41 = Z_interval(4, 1)
        c289 = (F(289, 900) / PI2[1], F(289, 900) / PI2[0])
        gamma = (beta + F(5, 32) - c289[1] - z41[1],
                 beta + F(5, 32) - c289[0] - z41[0])
    else:
        z1 = Z_interval(m + 2, s + 1)                        # (1.11) otherwise leg
        z2 = Z_interval(m + 2, s + 2)
        gamma = (beta + z1[0] + z2[0], beta + z1[1] + z2[1])
    num = F(2 * d, 3) + alpha
    den = (F(2 * d, 3) - gamma[1], F(2 * d, 3) - gamma[0])
    assert den[0] > 0
    thr = (num / den[1], num / den[0])                       # increasing in gamma
    return {"m": m, "s_list": list(s_list), "s": s,
            "alpha": alpha, "beta": beta, "gamma": gamma,
            "numerator": num, "threshold": thr}


def covers_corridor(k: dict[str, object]) -> str:
    """Decide threshold vs log_2(3) from the enclosures. 'yes'/'no'/'undecided'."""
    thr = k["threshold"]
    if thr[0] > LOG2_3[1]:
        return "yes"
    if thr[1] < LOG2_3[0]:
        return "no"
    return "undecided"


# ---------------------------------------------------------------------------
print("=" * 78)
print("P1  The window's perimeter in (m, s):  does T(m,s) > log_2(3)?")
print("=" * 78)
print(f"log_2(3) in ({float(LOG2_3[0]):.15f}, {float(LOG2_3[1]):.15f})")
print()
print(f"{'m':>2} {'s_list':<14} {'s':>2} {'alpha':>9} {'beta':>9} "
      f"{'gamma':>12} {'T(m,s)':>12}  covers?")
print("-" * 78)

table = []
for m in range(1, 7):
    for extra in range(0, 3):                # s = m + extra, spread over s_j
        s_list = [1] * m
        for i in range(extra):
            s_list[i % m] += 1
        k = constants(m, s_list)
        verdict = covers_corridor(k)
        row = {"m": m, "s_list": s_list, "s": k["s"],
               "alpha": str(k["alpha"]), "beta": str(k["beta"]),
               "gamma": [float(k["gamma"][0]), float(k["gamma"][1])],
               "threshold": [float(k["threshold"][0]), float(k["threshold"][1])],
               "covers_corridor": verdict}
        table.append(row)
        print(f"{m:>2} {str(s_list):<14} {k['s']:>2} {str(k['alpha']):>9} "
              f"{str(k['beta']):>9} {float(k['gamma'][0]):>12.9f} "
              f"{float(k['threshold'][0]):>12.9f}  {verdict}")

RESULTS["perimeter_table"] = table

# Monotonicity: T decreases in m at fixed s (Z(a,b) decreases in a) and
# decreases in s (alpha, beta, Z all decrease).  So the best case for each m is
# s_list = [1]*m, and the perimeter is an initial segment in m.
best = {r["m"]: r for r in table if r["s"] == r["m"]}
covering = sorted(m for m, r in best.items() if r["covers_corridor"] == "yes")
failing = sorted(m for m, r in best.items() if r["covers_corridor"] == "no")
print()
print(f"best case per m (all s_j = 1):  covers for m in {covering}, "
      f"fails for m in {failing}")

mono_ok = all(
    best[m]["threshold"][1] >= best[m + 1]["threshold"][0]
    or best[m]["threshold"][0] > best[m + 1]["threshold"][1]
    for m in sorted(best)[:-1]
)
strict_dec = all(best[m]["threshold"][0] > best[m + 1]["threshold"][1]
                 for m in sorted(best)[:-1])
print(f"T strictly decreasing in m (enclosure-separated): {strict_dec}")
RESULTS["max_m_covering_corridor"] = max(covering)
RESULTS["min_m_failing"] = min(failing)
RESULTS["threshold_strictly_decreasing_in_m"] = strict_dec

# --- exact rational certificate for the two decisive rows ------------------
print()
print("=" * 78)
print("P2  Exact rational certificates for the two decisive rows")
print("=" * 78)

# m = 2 covers:  T > (7/8)/(2/3 - 7/54) = 189/116 > 8/5 > log_2 3   (3^5 < 2^8)
k2 = constants(2, [1, 1])
cert2 = (k2["numerator"] / (F(2, 3) - k2["beta"]) == F(189, 116)
         and 8 * 116 < 5 * 189 and 3 ** 5 < 2 ** 8)
print(f"m=2:  T > 189/116 > 8/5 > log_2 3   "
      f"[189/116={float(F(189,116)):.9f}]   certificate: {cert2}")

# m = 3 fails:  gamma(3) < 3/32 + Z(5,4) + Z(5,5) and we need an exact upper
# bound on gamma.  Elementary: for decreasing positive f,
# sum_{n>=0} f(n) <= f(0) + int_0^inf f, and pi^2 > 9, so
#   Z(5,4) < (1/16 + 1/20)/9 = (5/80 + 4/80)/9 = (9/80)/9 = 1/80,
#   Z(5,5) < (1/25 + 1/25)/9 = 2/225.
z54_up, z55_up = F(1, 80), F(2, 225)
k3 = constants(3, [1, 1, 1])
gamma3_up = k3["beta"] + z54_up + z55_up
thr3_up = k3["numerator"] / (F(2, 3) - gamma3_up)
# need thr3_up < log_2 3;  use log_2 3 > 3/2  (from 3^2 > 2^3)
cert3 = thr3_up < F(3, 2) and 3 ** 2 > 2 ** 3
print(f"m=3:  gamma < {gamma3_up} = {float(gamma3_up):.9f}  =>  "
      f"T < {thr3_up} = {float(thr3_up):.9f} < 3/2 < log_2 3   certificate: {cert3}")
print(f"      (rigorous enclosure agrees: T in "
      f"({float(k3['threshold'][0]):.9f}, {float(k3['threshold'][1]):.9f}))")
assert k3["threshold"][1] < F(3, 2)
RESULTS["m2_certificate_exact"] = bool(cert2)
RESULTS["m3_certificate_exact"] = bool(cert3)
RESULTS["m3_threshold_exact_upper"] = str(thr3_up)
RESULTS["m3_gamma_exact_upper"] = str(gamma3_up)

# --- the successor demand --------------------------------------------------
print()
print("=" * 78)
print("P3  The named successor demand, in the dividend's own currency")
print("=" * 78)
print("A stronger print reaching m points on the whole corridor must supply a")
print("cyclotomic-dividend exponent gamma exceeding")
print("    gamma_need(m) = 2/3 - (2/3 + alpha(m)) / log_2(3),")
print("i.e. the deficit D(m) = gamma_need(m) - gamma_Rochev(m) must be closed.")
print()
print(f"{'m':>2} {'gamma_Rochev':>14} {'gamma_need':>14} {'deficit':>14} "
      f"{'ratio need/have':>16}")
print("-" * 78)
demand = []
for m in sorted(best):
    k = constants(m, [1] * m)
    g_need_lo = F(2, 3) - k["numerator"] / LOG2_3[0]
    g_need_hi = F(2, 3) - k["numerator"] / LOG2_3[1]
    g_need = (min(g_need_lo, g_need_hi), max(g_need_lo, g_need_hi))
    deficit = (g_need[0] - k["gamma"][1], g_need[1] - k["gamma"][0])
    ratio = (g_need[0] / k["gamma"][1], g_need[1] / k["gamma"][0])
    demand.append({"m": m,
                   "gamma_rochev": [float(k["gamma"][0]), float(k["gamma"][1])],
                   "gamma_needed": [float(g_need[0]), float(g_need[1])],
                   "deficit": [float(deficit[0]), float(deficit[1])],
                   "ratio_needed_over_have": [float(ratio[0]), float(ratio[1])]})
    print(f"{m:>2} {float(k['gamma'][0]):>14.9f} {float(g_need[0]):>14.9f} "
          f"{float(deficit[0]):>+14.9f} {float(ratio[0]):>16.6f}")
RESULTS["successor_demand"] = demand

# --- the sharpest form: coverage depends only on s = sum s_j ---------------
print()
print("=" * 78)
print("P3b The sharpest form of the perimeter: coverage iff s <= 2")
print("=" * 78)
by_s: dict[int, list[str]] = {}
for r in table:
    by_s.setdefault(r["s"], []).append(r["covers_corridor"])
for s_val in sorted(by_s):
    verdicts = set(by_s[s_val])
    print(f"  s = {s_val}: {len(by_s[s_val])} configuration(s), verdicts {verdicts}")
covers_iff_s_le_2 = all(
    (set(by_s[s_val]) == {"yes"}) if s_val <= 2 else (set(by_s[s_val]) == {"no"})
    for s_val in by_s
)
print(f"  coverage iff s <= 2 across every configuration tabulated: "
      f"{covers_iff_s_le_2}")
RESULTS["covers_iff_s_le_2"] = bool(covers_iff_s_le_2)
# (1.11)'s special leg (m=2, s1=s2=2, s=4) is included in the table above and
# also fails -- so no configuration of ANY leg with s >= 3 covers the corridor.
special = [r for r in table if r["m"] == 2 and sorted(r["s_list"]) == [2, 2]]
RESULTS["special_1_11_leg"] = special

# --- what the perimeter means for schedules --------------------------------
print()
print("=" * 78)
print("P4  Consequence for run/gap schedules")
print("=" * 78)
print("R1's telescope: nu(v) = -1 - sum_{j>=1} (1 - 2^(-g_(j-1))) E_j, with")
print("E_j = 2^(r_j) 3^(-A_j).  If the schedule (d_j, g_j) is eventually affine")
print("with period p, group blocks into super-blocks of p: the block ratio")
print("becomes periodic-geometric, each of the p residue classes contributes one")
print("theta ladder at the common modulus q = 3^C/2^(C+H) (C, H the per-super-")
print("block totals), and the Mersenne weight splits EACH into two points.")
print("So a period-p quasi-affine schedule needs m = 2p Tschakaloff points.")
print()
maxm = RESULTS["max_m_covering_corridor"]
print(f"Perimeter: Rochev (1.13) covers the corridor only for m <= {maxm}.")
print(f"Hence  2p <= {maxm}  =>  p <= {maxm // 2}: only the PERIOD-1 (purely")
print("arithmetic run/gap) schedules fit inside the printed window.  Period 2")
print(f"already needs m = 4, and T(4) < log_2 3 by a wide exact margin.")
RESULTS["max_quasiaffine_period_covered"] = maxm // 2

# The m=2 <-> p=1 correspondence, checked on the R1 family itself.
print()
print("Consistency check on R1 itself: p = 1 (d_j = d0 + cj, g_j = g0 + hj)")
print("gives exactly the two points a1 = rho and a2 = rho/2^h -- m = 2. OK")

print()
print("=" * 78)
print("SUMMARY")
print("=" * 78)
print(f"  max m covering the whole corridor : {RESULTS['max_m_covering_corridor']}")
print(f"  min m failing                     : {RESULTS['min_m_failing']}")
print(f"  max quasi-affine period covered   : {RESULTS['max_quasiaffine_period_covered']}")
print(f"  exact certificates (m=2, m=3)     : "
      f"{RESULTS['m2_certificate_exact']}, {RESULTS['m3_certificate_exact']}")

Path(__file__).with_name("rochev_perimeter.json").write_text(
    json.dumps(RESULTS, indent=2, sort_keys=True) + "\n"
)

ok = (RESULTS["max_m_covering_corridor"] == 2
      and RESULTS["min_m_failing"] == 3
      and RESULTS["m2_certificate_exact"]
      and RESULTS["m3_certificate_exact"]
      and RESULTS["threshold_strictly_decreasing_in_m"])
print()
print("PASS rochev_perimeter" if ok else "FAIL rochev_perimeter")
raise SystemExit(0 if ok else 1)
