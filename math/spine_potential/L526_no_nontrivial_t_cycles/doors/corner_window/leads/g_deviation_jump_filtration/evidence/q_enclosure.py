#!/usr/bin/env python3
"""Exact-Fraction interval certificate for 2^A/Delta at the corner cell.

Proof-carrying elementary series, no floating point, no library logarithm:
ln 2 = 2 atanh(1/3) and ln 3 = 2 ln 2 - 2 atanh(1/7), each atanh enclosed by
its partial sum and an explicit geometric tail.  Certifies

    floor(2^A/Delta) = 11235001691093021257302,
    floor(T) = floor(3^K/Delta) = t_0 = 11235001691093021257301  (= L619),
    theta = A - K log2(3) = 1.2841075422647...e-22,

and EXCLUDES the historic enclosure `2^A/Delta = 11235001691093021491200 +- 1`
(too large by 233,898 — the signature of a ~60-digit Lambda whose 43-digit
cancellation leaves ~17 good digits) together with the historic printed
`delta* = 1.2841079e-22` (wrong at the 7th significant digit).

Independent of the three routes already on record (decimal-300 library ln,
mpmath 120 dps, atanh(1/2)-direct Fraction enclosure): this is a fourth route
with a different range reduction.  Stdlib only; exit 0 iff all checks pass.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F

FAILURES: list[str] = []
CHECKS = 0


def check(cond: bool, name: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))
    if not cond:
        FAILURES.append(name)


def floor_f(x: F) -> int:
    return x.numerator // x.denominator


A = 325_919_355_854_421_968_365
K = 205_632_218_873_398_596_256
T0 = 11_235_001_691_093_021_257_301          # ledger row L619's t_0
Q_HISTORIC = 11_235_001_691_093_021_491_200  # the refuted pin


def atanh_interval(inv: int, terms: int) -> tuple[F, F]:
    """[lo, hi] for atanh(1/inv); tail <= x^(2N+1)/((2N+1)(1-x^2))."""
    x = F(1, inv)
    x2 = x * x
    power = x
    s = F(0)
    for k in range(terms):
        s += power / (2 * k + 1)
        power *= x2
    tail = power / ((2 * terms + 1) * (1 - x2))
    return s, s + tail


def lambda_interval(a_: int, k_: int) -> tuple[F, F]:
    """[lo, hi] for a_*ln2 - k_*ln3 via (a_-2k_)*ln2 + k_*ln(4/3)."""
    ln2 = tuple(2 * v for v in atanh_interval(3, 75))
    ln43 = tuple(2 * v for v in atanh_interval(7, 45))
    m2k = 2 * k_ - a_                        # positive at the corner slope
    return k_ * ln43[0] - m2k * ln2[1], k_ * ln43[1] - m2k * ln2[0]


LN2 = tuple(2 * v for v in atanh_interval(3, 75))
LAM = lambda_interval(A, K)
check(0 < LAM[0] < LAM[1] and LAM[1] - LAM[0] < F(1, 10 ** 45),
      "Lambda = A ln2 - K ln3 enclosed with width < 1e-45",
      f"width={float(LAM[1] - LAM[0]):.3e}")

# D = 1 - e^-Lambda is increasing in Lambda; alternating-series brackets give
# Lambda - Lambda^2/2 < D < Lambda - Lambda^2/2 + Lambda^3/6 at each endpoint.
D_LO = LAM[0] - LAM[0] * LAM[0] / 2
D_HI = LAM[1] - LAM[1] * LAM[1] / 2 + LAM[1] ** 3 / 6
Q_LO, Q_HI = 1 / D_HI, 1 / D_LO
check(floor_f(Q_LO) == floor_f(Q_HI) == T0 + 1,
      "floor(2^A/Delta) = 11235001691093021257302",
      f"enclosure width={float(Q_HI - Q_LO):.3e}")
check(floor_f(Q_LO - 1) == floor_f(Q_HI - 1) == T0,
      "floor(T) = floor(3^K/Delta) = t_0 (ledger row L619) EXACTLY",
      f"t_0={T0}")
# NOTE: do not print float(Q) here — at 1.12e22 the double spacing (~2.1e6)
# exceeds the 233,898 defect, so the WRONG and RIGHT values round to the SAME
# float.  (That is also a compact restatement of why the defect stayed
# invisible to every float-typed surface.)  Exact digits only:
check(Q_HI < Q_HISTORIC - 1 and Q_HISTORIC - (T0 + 1) == 233_898,
      "historic pin ...491200 +- 1 EXCLUDED; defect = 233,898",
      f"Q in ({floor_f(Q_LO * 10**4)}e-4, {floor_f(Q_HI * 10**4) + 1}e-4)")

THETA = (LAM[0] / LN2[1], LAM[1] / LN2[0])
check(floor_f(THETA[0] * 10 ** 35) == floor_f(THETA[1] * 10 ** 35) == 12_841_075_422_647,
      "theta = A - K log2(3) begins 1.2841075422647e-22",
      "13 digits certified")
check(THETA[1] < F(12_841_079, 10 ** 29),
      "historic printed delta* = 1.2841079e-22 EXCLUDED (wrong at digit 7)",
      f"theta_hi={float(THETA[1]):.12e}")

# CONTROL (must fire): the pipeline is sensitive to its inputs — at the
# neighbouring numerator A+1 the same code path must land on a different
# floor (2^(A+1)/Delta' with Delta' = 2^(A+1) - 3^K is nowhere near Q).
LAM_C = lambda_interval(A + 1, K)
D_C = LAM_C[0] - LAM_C[0] * LAM_C[0] / 2
check(floor_f(1 / D_C) != T0 + 1,
      "CONTROL fires: A+1 lands on a different floor through the same path",
      f"floor at A+1 = {floor_f(1 / D_C)}")

print()
print(f"checks={CHECKS} failures={len(FAILURES)}")
print("status=" + ("pass" if not FAILURES else "fail"))
sys.exit(1 if FAILURES else 0)
