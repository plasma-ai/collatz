#!/usr/bin/env python3
"""Clause CP as a witness-period condition.

The determinant modulus H_d = gcd(2^d - 1, 3^d - 1) decides cross-conductor
coprimality (identity (9) of the attack's demand-set draft, verified this pass).
Here CP is reduced further, to an explicit divisibility condition on the
INTERMEDIATE CONTINUANTS of the continued fraction:

  H_d > 1  <=>  some "witness period" w divides d,
  where w = lcm(ord_l 2, ord_l 3) over primes l >= 5.

The smallest witness periods are 4, 6, 10, 11, 12, 16, 18, 23, 28, 30, ...
(from l = 5, 7, 11, 23, 13, 17, 19, 47, 29, 31).  Two immediate consequences:

  * d(j-1, j) = 1 for consecutive convergents, and H_1 = 1, so
    gcd(D_{j-1}, D_j) = 1 UNCONDITIONALLY;
  * d(j-2, j) = a_j exactly, so CP at the adjacent depth (m = 2) is automatic
    iff no witness period divides a_j.

Exact integers only.  Control: --control fake_period asserts a period that does
not witness anything and must exit nonzero.
"""

from __future__ import annotations

import json
import math
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

CONTROL = sys.argv[2] if len(sys.argv) > 2 else None
OUT: dict = {}
FAIL: list[str] = []


def bad(m):
    FAIL.append(m)
    print(f"  !! {m}")


getcontext().prec = 400
ALPHA = Fraction(Decimal(3).ln() / Decimal(2).ln())
EPS = Fraction(1, 10**380)


def cf(fr, n):
    num, den = fr.numerator, fr.denominator
    out = []
    for _ in range(n):
        a, r = divmod(num, den)
        out.append(a)
        if r == 0:
            break
        num, den = den, r
    return out


DIGITS = [a for a, b in zip(cf(ALPHA - EPS, 200), cf(ALPHA + EPS, 200)) if a == b][:120]
P, Q = [DIGITS[0]], [1]
_pm, _qm = 1, 0
for _d in DIGITS[1:]:
    P.append(_d * P[-1] + _pm)
    Q.append(_d * Q[-1] + _qm)
    _pm, _qm = P[-2], Q[-2]

CAP = 20000


def H(d):
    return math.gcd((1 << d) - 1, 3**d - 1) if d <= CAP else None


def det(r, j):
    return abs(P[r] * Q[j] - P[j] * Q[r])


def order(a, l):
    o, x = 1, a % l
    while x != 1:
        x = x * a % l
        o += 1
    return o


def is_prime(n):
    return n > 1 and all(n % p for p in range(2, int(n**0.5) + 1))


# ---- witness periods
WIT: dict[int, list[int]] = {}
for l in range(5, 20000):
    if is_prime(l):
        WIT.setdefault(math.lcm(order(2, l), order(3, l)), []).append(l)
periods = sorted(WIT)
print(f"[N4c] witness periods w = lcm(ord_l 2, ord_l 3) <= 60 (primes l < 20000): "
      f"{[w for w in periods if w <= 60]}")
print(f"[N4c] smallest prime per period: "
      f"{[(w, WIT[w][0]) for w in periods if w <= 30]}")
unexplained = [(d, H(d)) for d in range(1, 121)
               if H(d) > 1 and not any(d % w == 0 for w in periods)]
print(f"[N4c] d <= 120 with H_d > 1 unexplained by these periods: {unexplained}")
if unexplained:
    bad(f"witness-period characterization incomplete on d <= 120: {unexplained}")
OUT["N4c_periods_le_60"] = [w for w in periods if w <= 60]

# ---- determinant identities
d1 = all(det(j - 1, j) == 1 for j in range(1, 120))
d2 = all(det(j - 2, j) == DIGITS[j] for j in range(2, 120))
print(f"[N4a] det(j-1,j) == 1 for every j <= 119: {d1}; "
      f"det(j-2,j) == a_j for every j <= 119: {d2}; H_1 = {H(1)}")
if not (d1 and d2 and H(1) == 1):
    bad("determinant identities or H_1 fail")
direct = [math.gcd(abs((1 << P[j - 1]) - 3 ** Q[j - 1]),
                   abs((1 << P[j]) - 3 ** Q[j])) for j in range(4, 12)]
print(f"[N4a] direct big-integer gcd(D_(j-1), D_j) for j = 4..11: {direct} "
      f"=> consecutive conductors are coprime with no hypothesis")
if any(g != 1 for g in direct):
    bad("consecutive conductors are not coprime")
OUT["N4a"] = {"det_consecutive_one": d1, "det_adjacent_is_a_j": d2,
              "direct_consecutive_gcds": direct}

# ---- density of H_d = 1
ones = [d for d in range(1, 201) if H(d) == 1]
print(f"[N4b] d <= 200 with H_d = 1: {len(ones)}/200; first 26: {ones[:26]}")
OUT["N4b_H_one_count_to_200"] = len(ones)

# ---- CP at the adjacent depth on the certified prefix
adj = [(j, DIGITS[j], H(DIGITS[j])) for j in range(8, 118)]
free = [j for j, a, h in adj if h == 1]
exc = sorted({a for j, a, h in adj if h != 1})
print(f"[N4d] levels 8..117 whose adjacent depth (m = 2, d = a_j) has H_(a_j) = 1, "
      f"so CP is automatic there: {len(free)}/110")
print(f"[N4d] exceptional digits a_j = {exc}; each is divisible by a witness "
      f"period: "
      f"{[(a, [w for w in periods if a % w == 0][:2]) for a in exc]}")
if not all(any(a % w == 0 for w in periods) for a in exc):
    bad("an exceptional adjacent digit is not explained by a witness period")
OUT["N4d"] = {"automatic_levels": len(free), "exceptional_digits": exc}

# ---- some depth within small k whose determinant is witness-free
cover = []
for j in range(8, 118):
    k = None
    for kk in range(2, 10):
        d = det(j - kk, j)
        if d <= CAP and H(d) == 1:
            k = kk
            break
    cover.append((j, k))
print(f"[N4e] every level 8..117 has a depth within k <= 9 whose determinant is "
      f"witness-free (H_d = 1): {all(k for _, k in cover)}; max k needed = "
      f"{max(k for _, k in cover if k)}")
print(f"[N4e] NOTE: witness-freeness alone does not give a usable depth -- it must "
      f"also pass (W) and (G). At 10 levels every (W)/(G) survivor has H_d != 1 "
      f"and the modular residue step is what decides CP.")
if not all(k for _, k in cover):
    bad("some level has no witness-free determinant within k <= 9")
OUT["N4e"] = {"all_covered": all(k for _, k in cover),
              "max_k": max(k for _, k in cover if k)}

if CONTROL == "fake_period":
    if 5 not in periods:
        bad("planted control fake_period: asserting 5 is a witness period "
            "(no prime l has lcm(ord_l 2, ord_l 3) = 5, so H_5 = 1)")

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("output") / "cp_witness_output.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(
    json.dumps({"checks": OUT, "failures": FAIL, "control": CONTROL},
               indent=2, sort_keys=True, default=str) + "\n")
print(f"[N4] {'PASS' if not FAIL else 'FAIL'} ({len(FAIL)} failures)")
raise SystemExit(0 if not FAIL else 1)
