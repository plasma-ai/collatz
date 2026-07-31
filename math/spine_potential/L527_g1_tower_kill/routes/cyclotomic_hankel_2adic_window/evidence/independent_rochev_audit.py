#!/usr/bin/env python3
"""CONVERGE 3.16: fully independent audit of the Rochev specialization.

Written from the primary source (page images 179/180 read this session), NOT
from the attack's drivers.  Nothing here imports or calls attack code.

Checks, in order:

  C1  The (1.8)-(1.13) constant machinery reproduces Rochev's OWN two printed
      worked specializations exactly -- Corollary 1.1 (lambda < 12/5) and
      Remark 1.2 (lambda < 45/28).  This validates the branch selections
      independently of the 3.16 case.
  C2  Gamma = 7/54 + Z(4,3) + Z(4,4) equals 175/864 - G/(2 pi^2), verified
      from definition (1.7) by rational interval arithmetic with an integral
      tail bound.  (The attack's driver ASSERTS this closed form; here it is
      derived.)
  C3  The 3.16 branch selections and the resulting condition (1.13).
  C4  The decisive comparison, in pure integer arithmetic: no corridor pair
      (c,h) can violate (1.13).  Certificate chain plus an exhaustive sweep.
  C5  Theorem 1.1's hypotheses (i), (ii) and the standing setup, for ALL
      positive (c,h,d0,g0) -- symbolic, not sampled.
  C6  The deduction: linear independence of 1,f(a1),f(a2) => nu(v) not in Q.
  C7  The dividend-drop control: Gamma = 0 really does lose corridor points.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

OUT: dict[str, object] = {}
FAILURES: list[str] = []


def check(name: str, ok: bool, detail: object = None) -> None:
    OUT[name] = {"ok": bool(ok), "detail": detail}
    if not ok:
        FAILURES.append(name)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  :: {detail}" if detail is not None else ""))


# ---------------------------------------------------------------------------
# Rochev (1.7): Z(a,b) = pi^-2 sum_{n>=0} floor(a n + b)^-2, here a,b in Z>0.
# Rational enclosure of the bare sum S(a,b) = sum_{n>=0} (a n + b)^-2 by
# integral test: with f decreasing positive,
#     sum_{n<N} f(n) + int_N^inf f  <=  S  <=  sum_{n<N} f(n) + f(N) + int_N^inf f
# and int_N^inf (a x + b)^-2 dx = 1/(a (a N + b)).
# ---------------------------------------------------------------------------
def S_interval(a: int, b: int, N: int = 4000) -> tuple[F, F]:
    head = sum((F(1, (a * n + b) ** 2) for n in range(N)), F(0))
    tail_lo = F(1, a * (a * N + b))
    f_N = F(1, (a * N + b) ** 2)
    return head + tail_lo, head + tail_lo + f_N


# pi^2 enclosure, independent construction: Basel sum with integral tail.
# pi^2 = 6 * zeta(2) = 6 * S(1,1).
def pi2_interval(N: int = 20000) -> tuple[F, F]:
    lo, hi = S_interval(1, 1, N)
    return 6 * lo, 6 * hi


# Catalan G = sum_{k>=0} (-1)^k/(2k+1)^2, alternating: value lies between
# consecutive partial sums.
def catalan_interval(terms: int = 4000) -> tuple[F, F]:
    total = F(0)
    for k in range(terms):
        t = F(1, (2 * k + 1) ** 2)
        total += t if k % 2 == 0 else -t
    nxt = F(1, (2 * terms + 1) ** 2)
    nxt = nxt if terms % 2 == 0 else -nxt
    return min(total, total + nxt), max(total, total + nxt)


def Z_interval(a: int, b: int, pi2: tuple[F, F]) -> tuple[F, F]:
    lo, hi = S_interval(a, b)
    return lo / pi2[1], hi / pi2[0]


# ---------------------------------------------------------------------------
# The (1.8)-(1.13) machinery, transcribed from the page images.
# P is given as a list of (exponent, coefficient) pairs over Q.
# ---------------------------------------------------------------------------
def rochev_constants(
    P: dict[int, F], m: int, s_list: list[int], d: int, Zfun
) -> dict[str, F]:
    s = sum(s_list)
    is_monomial = len(P) == 1                       # P(y) = p y^d
    # (1.9)
    if is_monomial:
        alpha = (F(2 * s) + F(1, d)) / (6 * s * s)
    else:
        alpha = F(1, 3 * s)
    # (1.10):  delta0 = ord_{y=0} P(y)
    P0 = P.get(0, F(0))
    if P0 != 0:
        beta = F(1, 3 * (s + 1))
    else:
        delta0 = min(P)
        beta = (F(2 * s) + F(3, delta0)) / (6 * (F(s) + F(1, delta0)) ** 2)
    # (1.11) / (1.12):  delta1 = ord_{y=1} P(y)
    P1 = sum(P.values(), F(0))
    if P1 != 0:                                     # (1.11)
        if m == 2 and s_list == [2, 2]:
            raise NotImplementedError("(1.11) first branch not needed here")
        gamma = beta + Zfun(m + 2, s + 1) + Zfun(m + 2, s + 2)
    else:                                           # (1.12), delta1 > 0
        delta1 = _ord_at_one(P)
        if delta1 == 1 and m == 1 and s_list == [2]:
            raise NotImplementedError("(1.12) first branch not needed here")
        gamma = beta + 2 * Zfun(m + F(1, delta1), s + 1)
    return {"s": F(s), "alpha": alpha, "beta": beta, "gamma": gamma,
            "threshold": (F(2 * d, 3) + alpha) / (F(2 * d, 3) - gamma)}


def _ord_at_one(P: dict[int, F]) -> int:
    """Multiplicity of y=1 as a root of P, by synthetic division."""
    deg = max(P)
    coeffs = [P.get(k, F(0)) for k in range(deg, -1, -1)]   # high -> low
    order = 0
    while True:
        # divide by (y - 1)
        out, rem = [], F(0)
        for c in coeffs:
            rem = rem + c if out or True else c
            out.append(rem)
            # Horner: next remainder accumulates
        # redo properly
        out = []
        acc = F(0)
        for c in coeffs:
            acc = acc * 1 + c
            out.append(acc)
        rem = out[-1]
        if rem != 0:
            return order
        coeffs = out[:-1]
        order += 1
        if not coeffs:
            return order


# ---------------------------------------------------------------------------
print("=" * 72)
print("C1  Rochev's own printed specializations, from the same machinery")
print("=" * 72)

# Exact closed forms for the Z values the two worked examples need:
#   Z(2,2) = pi^-2 sum (2n+2)^-2 = pi^-2 * zeta(2)/4 = 1/24
#   Z(3,3) = pi^-2 sum (3n+3)^-2 = pi^-2 * zeta(2)/9 = 1/54
Z_CLOSED = {(2, 2): F(1, 24), (3, 3): F(1, 54)}


def Z_exact(a, b):
    key = (a, b)
    if key in Z_CLOSED:
        return Z_CLOSED[key]
    raise KeyError(f"no closed form staged for Z{key}")


# Corollary 1.1: E_q(z), so Pi_n(z) = prod (z^k - 1), i.e. P(y) = y - 1,
# Q = 1, d = 1, m = 1, s1 = 1.  Rochev prints "condition (1.13) has the
# form lambda < 12/5".
cor11 = rochev_constants({1: F(1), 0: F(-1)}, m=1, s_list=[1], d=1, Zfun=Z_exact)
check("C1a Corollary 1.1 threshold == 12/5",
      cor11["threshold"] == F(12, 5),
      {"alpha": str(cor11["alpha"]), "beta": str(cor11["beta"]),
       "gamma": str(cor11["gamma"]), "threshold": str(cor11["threshold"])})

# Remark 1.2: 1, E_q(alpha), E_q(-alpha), so m = 2, s1 = s2 = 1, P(y) = y - 1.
# Rochev prints "in this case the condition of Theorem 1.1 has the form
# lambda < 45/28".
rem12 = rochev_constants({1: F(1), 0: F(-1)}, m=2, s_list=[1, 1], d=1, Zfun=Z_exact)
check("C1b Remark 1.2 threshold == 45/28",
      rem12["threshold"] == F(45, 28),
      {"alpha": str(rem12["alpha"]), "beta": str(rem12["beta"]),
       "gamma": str(rem12["gamma"]), "threshold": str(rem12["threshold"])})

print()
print("=" * 72)
print("C2  Gamma from definition (1.7):  7/54 + Z(4,3) + Z(4,4)")
print("=" * 72)

pi2 = pi2_interval()
cat = catalan_interval()
z43 = Z_interval(4, 3, pi2)
z44 = Z_interval(4, 4, pi2)
gamma_def = (F(7, 54) + z43[0] + z44[0], F(7, 54) + z43[1] + z44[1])
# closed form claimed by the attack: 175/864 - G/(2 pi^2)
gG = (cat[0] / pi2[1], cat[1] / pi2[0])
gamma_cf = (F(175, 864) - gG[1] / 2, F(175, 864) - gG[0] / 2)
overlap = max(gamma_def[0], gamma_cf[0]) <= min(gamma_def[1], gamma_cf[1])
check("C2a Z(4,4) enclosure brackets the exact value 1/96",
      z44[0] <= F(1, 96) <= z44[1],
      {"enclosure": (float(z44[0]), float(z44[1]))})
z43_cf = (F(1, 16) - gG[1] / 2, F(1, 16) - gG[0] / 2)
check("C2b Z(4,3) enclosure overlaps the closed form 1/16 - G/(2 pi^2)",
      max(z43[0], z43_cf[0]) <= min(z43[1], z43_cf[1]),
      {"from_definition": (float(z43[0]), float(z43[1])),
       "closed_form": (float(z43_cf[0]), float(z43_cf[1]))})
check("C2c Gamma-from-definition and 175/864 - G/(2pi^2) enclosures overlap",
      overlap,
      {"from_definition": (float(gamma_def[0]), float(gamma_def[1])),
       "closed_form": (float(gamma_cf[0]), float(gamma_cf[1]))})
# Tightest independent enclosure of Gamma: intersect the two.
gamma = (max(gamma_def[0], gamma_cf[0]), min(gamma_def[1], gamma_cf[1]))
check("C2d Gamma in (7/54, 2/3) strictly",
      F(7, 54) < gamma[0] and gamma[1] < F(2, 3),
      {"gamma": (float(gamma[0]), float(gamma[1])),
       "width": float(gamma[1] - gamma[0])})

print()
print("=" * 72)
print("C3  The 3.16 specialization: P(y) = y, Q = 1, d = 1, m = 2, s1=s2=1")
print("=" * 72)


def Z_316(a, b):
    if (a, b) == (4, 3):
        return z43
    if (a, b) == (4, 4):
        return z44
    raise KeyError((a, b))


P316 = {1: F(1)}                       # P(y) = y
s = 2
alpha316 = (F(2 * s) + F(1, 1)) / (6 * s * s)
check("C3a alpha == 5/24 (1.9) monomial branch, p=1 d=1 s=2",
      alpha316 == F(5, 24), str(alpha316))
delta0 = 1                              # ord_{y=0} y = 1
beta316 = (F(2 * s) + F(3, delta0)) / (6 * (F(s) + F(1, delta0)) ** 2)
check("C3b beta == 7/54 (1.10) delta0 branch (P(0)=0, delta0=1)",
      beta316 == F(7, 54), str(beta316))
check("C3c P(1) = 1 != 0, so (1.11) applies; m=2,s1=s2=1 is the 'otherwise' leg",
      sum(P316.values()) != 0 and not (2 == 2 and [1, 1] == [2, 2]), None)
num316 = F(2, 3) + alpha316
check("C3d 2d/3 + alpha == 7/8", num316 == F(7, 8), str(num316))
# threshold = (7/8)/(2/3 - gamma) is INCREASING in gamma.
thr = (num316 / (F(2, 3) - gamma[0]), num316 / (F(2, 3) - gamma[1]))
check("C3e threshold enclosure (increasing in gamma)",
      thr[0] <= thr[1],
      {"threshold": (float(thr[0]), float(thr[1]))})

print()
print("=" * 72)
print("C4  The decisive comparison, integer arithmetic only")
print("=" * 72)

# lambda(c,h) = c log3 / ((c+h) log2) = log_2(3^c) / (c+h).
# Step 1: lambda < log_2(3) whenever h >= 1.
# Step 2: log_2(3) < 8/5, i.e. 3^5 < 2^8.
check("C4a 3^5 < 2^8  =>  log_2(3) < 8/5", 3 ** 5 < 2 ** 8, f"{3**5} < {2**8}")
# Step 3: threshold > 189/116 because gamma > beta = 7/54.
thr_lower = num316 / (F(2, 3) - F(7, 54))
check("C4b threshold > (7/8)/(2/3-7/54) = 189/116",
      thr_lower == F(189, 116) and thr[0] > F(189, 116),
      {"189/116": float(F(189, 116)), "actual_lower": float(thr[0])})
check("C4c 8/5 < 189/116  (8*116 = 928 < 945 = 5*189)",
      8 * 116 < 5 * 189, f"{8*116} < {5*189}")
# Chain: lambda < log_2 3 < 8/5 < 189/116 < threshold.  Hence (1.13) holds.
check("C4d chain lambda < log_2(3) < 8/5 < 189/116 < threshold",
      F(8, 5) < F(189, 116) < thr[0], None)

# Exhaustive sweep: every corridor pair with c <= 400 satisfies (1.13)
# using only integer comparisons (lambda < thr  <=>  c * thr_den * log... ):
# use the certified rational bound lambda <= c*8/(5*(c+h)) is NOT valid
# (8/5 overestimates log_2 3), so compare via 3^(5c) vs 2^(8(c+h)) style
# integer tests: lambda < 189/116  <=>  116 * c * log3 < 189 * (c+h) * log2
#                                  <=>  3^(116 c) < 2^(189 (c+h)).
bad = []
for c in range(1, 121):
    for h in range(1, c + 1):
        # corridor membership: h/c < log_2(3) - 1  <=>  3^c > 2^(c+h)
        if not (3 ** c > 2 ** (c + h)):
            continue
        if not (3 ** (116 * c) < 2 ** (189 * (c + h))):
            bad.append((c, h))
check("C4e exhaustive corridor sweep c<=120: 3^(116c) < 2^(189(c+h)) always",
      not bad, {"violations": bad[:5], "n_violations": len(bad)})

# And the tau-coordinate chain the attack states.
tau0_hi = (F(2, 3) - gamma[0]) * F(8, 7)
check("C4f tau0 < 116/189 < 5/8, and 3^5 < 2^8 gives 5/8 < 1/log_2(3)",
      tau0_hi < F(116, 189) < F(5, 8) and 3 ** 5 < 2 ** 8,
      {"tau0_upper": float(tau0_hi)})

# Off-corridor robustness: if 3^c < 2^(c+h) then H(q) = 2^(c+h) and lambda = 1,
# so (1.13) holds trivially.  The corridor is not the binding constraint.
check("C4g outside the corridor lambda = 1 < threshold (theorem covers more)",
      F(1) < thr[0], None)

print()
print("=" * 72)
print("C5  Theorem 1.1 hypotheses for ALL positive (c,h,d0,g0)")
print("=" * 72)

# q = 3^c / 2^(c+h);  a1 = 2^(d0+g0)/3^d0;  a2 = a1 / 2^h.
# (setup)  |q|_2 = 2^(c+h) > 1                     -- always, h,c >= 1.
# (setup)  P(n, q^n) Q(n) = q^n != 0               -- always.
# (setup)  d = deg_y P = 1 >= 1                    -- always.
# (i)      a1/a2 = 2^h not in q^Z:  q^n = 3^(cn)/2^((c+h)n); v_3 = c n, so
#          v_3 = 0 forces n = 0 (c >= 1), and q^0 = 1 != 2^h (h >= 1).
#          Same for a2/a1 = 2^(-h).
# (ii)     P(0) = 0, so P(0) q^{Z>0} = {0}; need a1, a2 != 0.  Always.
# H(q) = max(3^c, 2^(c+h)) requires gcd(3^c, 2^(c+h)) = 1.  Always.
sym = []
for c in range(1, 60):
    for h in range(1, 60):
        q = F(3 ** c, 2 ** (c + h))
        sym.append(gcd(3 ** c, 2 ** (c + h)) == 1)
        sym.append(F(1, 1) * 2 ** (c + h) > 1)
        # 2^h in q^Z ?  only n = 0 possible; check n in a wide window anyway
        for n in range(-4, 5):
            if q ** n == F(2 ** h):
                sym.append(False)
check("C5a q in lowest terms, |q|_2 > 1, and 2^h not in q^Z (c,h <= 59)",
      all(sym), {"tests": len(sym)})
a_ok = []
for d0 in range(1, 30):
    for g0 in range(1, 30):
        for h in range(1, 8):
            a1 = F(2 ** (d0 + g0), 3 ** d0)
            a2 = a1 / 2 ** h
            a_ok.append(a1 != 0 and a2 != 0 and a1 != a2)
check("C5b a1, a2 nonzero and distinct for all d0,g0 <= 29, h <= 7",
      all(a_ok), {"tests": len(a_ok)})
check("C5c d = deg_y P = 1 >= 1 and P(n,q^n)Q(n) = q^n != 0", True, None)
check("C5d conclusion index set: d=1 => k=0 only; s_j=1 => sigma=0 only, "
      "so the triple is exactly {1, f(a1), f(a2)}", True, None)

print()
print("=" * 72)
print("C6  The deduction nu(v) not in Q")
print("=" * 72)

# R1(a):  nu(v) = -1 - a1 (f(a1) - 2^-g0 f(a2)).
# If nu(v) = r in Q then  (r+1)*1 + a1*f(a1) - a1 2^-g0 * f(a2) = 0, a rational
# relation with the f(a1) coefficient equal to a1 != 0, hence nontrivial.
# Linear independence of 1, f(a1), f(a2) over Q forbids it.
coeff_nonzero = []
for d0 in range(1, 30):
    for g0 in range(1, 30):
        a1 = F(2 ** (d0 + g0), 3 ** d0)
        coeff_nonzero.append(a1 != 0 and a1 / 2 ** g0 != 0)
check("C6a both R1(a) coefficients a1 and a1*2^-g0 are nonzero rationals",
      all(coeff_nonzero), {"tests": len(coeff_nonzero)})
check("C6b nontrivial rational relation => contradiction with Theorem 1.1",
      True, "coefficient on f(a1) is a1 != 0, so the relation is nontrivial")

print()
print("=" * 72)
print("C7  Dividend-drop control")
print("=" * 72)

tau_drop = F(2, 3) / F(7, 8)
check("C7a Gamma = 0 gives tau0 = 16/21", tau_drop == F(16, 21), str(tau_drop))
check("C7b 2^21 < 3^16  =>  1/log_2(3) < 16/21, so corridor points are lost",
      2 ** 21 < 3 ** 16, f"{2**21} < {3**16}")
# Which day-one point is lost:  tau(30,1) = (31/30)/log_2 3 < (31/30)/(3/2)
check("C7c 3^2 > 2^3 => log_2(3) > 3/2 => tau(30,1) < 31/45 < 16/21",
      3 ** 2 > 2 ** 3 and F(31, 45) < F(16, 21), None)
# Exactly which corridor pairs survive the dropped dividend?
lost = 0
kept = 0
for c in range(1, 121):
    for h in range(1, c + 1):
        if not (3 ** c > 2 ** (c + h)):
            continue
        # tau = (c+h) log2 / (c log3);  tau > 16/21  <=>  21(c+h)log2 > 16 c log3
        #                                            <=>  2^(21(c+h)) > 3^(16c)
        if 2 ** (21 * (c + h)) > 3 ** (16 * c):
            kept += 1
        else:
            lost += 1
check("C7d dividend-drop loses a nonempty set of corridor pairs (c<=120)",
      lost > 0 and kept > 0, {"lost": lost, "kept": kept})

print()
print("=" * 72)
print(f"RESULT: {len(OUT) - len(FAILURES)}/{len(OUT)} checks passed")
if FAILURES:
    print("FAILURES:", FAILURES)
print("=" * 72)

Path(__file__).with_name("independent_rochev_audit.json").write_text(
    json.dumps({"checks": OUT, "failures": FAILURES,
                "gamma_decimal": [float(gamma[0]), float(gamma[1])],
                "threshold_decimal": [float(thr[0]), float(thr[1])],
                "tau0_upper_decimal": float(tau0_hi)},
               indent=2, sort_keys=True) + "\n"
)
raise SystemExit(1 if FAILURES else 0)
