"""The exact two-sheet closed form of the guarded-window floor -- checker.

Statement checked (the page's "Distance to the target, in exponents"
paragraph): with T = floor(log2 D) and the minimal-hypothesis window floors
f_+(t) = ceil((D + 2^t)/D_p), f_-(t) = max(1, ceil((D - 2^t)/D_p)) over
offsets t = 0..T:

  (i)   F_+ := min_t f_+(t) = ceil((D+1)/D_p), attained at t = 0;
  (ii)  F_- := min_t f_-(t) = ceil((D-2^T)/D_p), attained at t = T, the
        max(1, .) guard inert because D odd gives 2^T < D strictly;
  (iii) D <= D_p F_+ <= D + D_p           (the plus-sheet bracket);
  (iv)  D - 2^T <= D_p F_- < D - 2^T + D_p (the minus-sheet bracket);
  (v)   F_sigma * D_p = D is impossible on either sheet whenever D_p > 1,
        since it would force D_p | D against gcd(D_p, D) = 1.

So log_D F_+ = 1 - theta_k + O(D_p/(D log D)) is a plus-sheet asymptotic and
never an identity, and the minus-sheet deficit is exactly the 2^T-truncation
term log_D(D/(D - 2^T)).  Checked in exact integer arithmetic against the
brute-force window minima at all fourteen recorded (pair, sign) cells.

Every check is exit-determining.
"""

from __future__ import annotations

import sys
from math import gcd


FAILURES: list[str] = []
CHECKS = 0


def check(ok: bool, label: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)


SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]
PAIRS = [(SPINE[i - 1], SPINE[i]) for i in range(2, len(SPINE))]


def cond(z):
    return abs((1 << z[0]) - 3 ** z[1])


def ceil_div(a, b):
    return -((-a) // b)


for previous, current in PAIRS:
    dp, d = cond(previous), cond(current)
    T = d.bit_length() - 1
    check(d % 2 == 1 and d - (1 << T) >= 1,
          f"CF(i) guard inert at {previous}->{current}",
          "D odd => 2^T < D strictly, so max(1, .) never binds")
    fplus = [ceil_div(d + (1 << t), dp) for t in range(T + 1)]
    fminus = [max(1, ceil_div(d - (1 << t), dp)) for t in range(T + 1)]
    Fp, Fm = min(fplus), min(fminus)
    check(Fp == ceil_div(d + 1, dp) == fplus[0],
          f"CF(ii) plus-sheet closed form at {previous}->{current}",
          f"F_+ = ceil((D+1)/D_p) = {Fp}, attained at t = 0")
    check(Fm == ceil_div(d - (1 << T), dp) == fminus[T],
          f"CF(iii) minus-sheet closed form at {previous}->{current}",
          f"F_- = ceil((D-2^T)/D_p) = {Fm}, attained at t = T")
    check(d <= dp * Fp <= d + dp,
          f"CF(iv) plus bracket at {previous}->{current}",
          f"D <= D_p F_+ = {dp * Fp} <= D + D_p")
    check(d - (1 << T) <= dp * Fm < d - (1 << T) + dp,
          f"CF(v) minus bracket at {previous}->{current}",
          f"D - 2^T <= D_p F_- = {dp * Fm} < D - 2^T + D_p")
    check(gcd(dp, d) == 1 and dp > 1 and Fp * dp != d and Fm * dp != d,
          f"CF(vi) no exact-exponent identity at {previous}->{current}",
          "F_sigma * D_p = D would force D_p | D against gcd(D_p, D) = 1")

# the recorded witness cell, from the closed form alone
dp, d = 13, 7153
Fm = ceil_div(d - (1 << 12), dp)
check(Fm == 236 and Fm * dp == 3068,
      "CF(vii) the recorded minus witness cell (8,5)->(19,12)",
      "floor 236; 236*13 = 3068 != 7153, so log_D F = 1 - theta_k fails "
      "as an identity exactly as the page states")

print()
print(f"CHECKS={CHECKS} FAILURES={len(FAILURES)}")
if FAILURES:
    print("FAILED: " + "; ".join(FAILURES))
    sys.exit(1)
print("FLOOR_CLOSED_FORM_PASS")
