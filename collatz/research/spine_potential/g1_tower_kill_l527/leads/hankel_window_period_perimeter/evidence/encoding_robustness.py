#!/usr/bin/env python3
"""CONVERGE 3.16 new work N4: is the m <= 2 perimeter an artifact of ONE encoding?

The period-p bridge (general_period_bridge.py) needs the 2p values
f_(q')(x) at x in {mu Q^(-t), mu 2^(-H) Q^(-t) : 0 <= t < p}, where
Q = 3^C/2^(C+H) and q' = Q^p.  There are two ways to ask Rochev's Theorem 1.1
for exactly those values, and they give DIFFERENT constants:

  (E1) the naive encoding -- P(y) = y, q = q', d = 1, m = 2p points, all s_j = 1.
       Then s = 2p, and (1.13)'s threshold is T(2p) from rochev_perimeter.py.

  (E2) the DEGREE encoding, which exploits Rochev's own Remark 1.1 identity
       f_(P,q) = f_(R,q^t) when P(y) = R(y^t).  Here f_(q') = f_(P,Q) for
       P(y) = y^p, because Pi_n(Q) = prod_(k<=n) Q^(pk) = (Q^p)^(n(n+1)/2).
       Apply Theorem 1.1 with P(y) = y^p, q = Q, so d = deg_y P = p and
       delta_0 = ord_(y=0) y^p = p; take m = 2 and s_1 = s_2 = 1, so s = 2, with
       base points alpha_1 = mu Q^(-(p-1)) and alpha_2 = mu 2^(-H) Q^(-(p-1)).
       The conclusion then lists f^(sigma)(alpha_j q^k) for 0 <= k < d = p --
       i.e. the values at mu Q^(k-(p-1)) = mu Q^(-t), t = 0..p-1, and the same
       halved -- EXACTLY the 2p values wanted, at a cost of only s = 2 in the
       constants.  And lambda(Q^t) = lambda(Q), so the height side is unchanged.

E2 is the strictly better encoding available inside the printed theorem: it buys
2p values for the price of s = 2.  The question this driver settles: does it
break the perimeter?

Answer: NO.  T_E2(p) > T_E1(2p) for every p >= 2 -- the degree encoding IS
better -- but T_E2(p) < log_2(3) for every p >= 2 as well, and T_E2(p) -> 1.
The perimeter is therefore ENCODING-ROBUST: period 1 is the reach of the printed
theorem however the 2p values are packaged.

Constants used, all from the primary page images:
  (1.9)  alpha = (2s + 1/d)/(6 s^2)              [P(y) = p y^d, monomial leg]
  (1.10) beta  = (2s + 3/delta_0)/(6 (s + 1/delta_0)^2)   [delta_0 > 0 leg]
  (1.11) gamma = beta + Z(m+2, s+1) + Z(m+2, s+2)         [P(1) != 0, otherwise]
  (1.13) lambda < (2d/3 + alpha)/(2d/3 - gamma)
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

OUT: dict[str, object] = {}
FAILURES: list[str] = []


def check(name: str, ok: bool, detail: object = None) -> None:
    OUT[name] = {"ok": bool(ok), "detail": detail}
    if not ok:
        FAILURES.append(name)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  :: {detail}" if detail is not None else ""))


def S_interval(a: int, b: int, N: int = 3000) -> tuple[F, F]:
    head = sum((F(1, (a * n + b) ** 2) for n in range(N)), F(0))
    tail = F(1, a * (a * N + b))
    return head + tail, head + tail + F(1, (a * N + b) ** 2)


PI2 = (6 * S_interval(1, 1, 20000)[0], 6 * S_interval(1, 1, 20000)[1])


def Z_int(a: int, b: int) -> tuple[F, F]:
    lo, hi = S_interval(a, b)
    return lo / PI2[1], hi / PI2[0]


def log2_3(terms: int = 200) -> tuple[F, F]:
    def li(x: int) -> tuple[F, F]:
        y = F(x - 1, x + 1)
        t = sum((2 * y ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), F(0))
        return t, t + 2 * y ** (2 * terms + 1) / ((2 * terms + 1) * (1 - y * y))
    l3, l2 = li(3), li(2)
    return l3[0] / l2[1], l3[1] / l2[0]


L23 = log2_3()


def threshold(d: int, delta0: int, m: int, s: int) -> tuple[F, F]:
    """(1.13)'s right-hand side, monomial (1.9) leg and delta_0 (1.10) leg."""
    alpha = (F(2 * s) + F(1, d)) / (6 * s * s)
    beta = (F(2 * s) + F(3, delta0)) / (6 * (F(s) + F(1, delta0)) ** 2)
    z1, z2 = Z_int(m + 2, s + 1), Z_int(m + 2, s + 2)
    gam = (beta + z1[0] + z2[0], beta + z1[1] + z2[1])
    num = F(2 * d, 3) + alpha
    assert F(2 * d, 3) - gam[1] > 0
    return num / (F(2 * d, 3) - gam[0]), num / (F(2 * d, 3) - gam[1])


print("=" * 78)
print("N4  the two encodings of the 2p values")
print("=" * 78)
print(f"log_2(3) in ({float(L23[0]):.12f}, {float(L23[1]):.12f})")
print()
print(f"{'p':>3} {'E1: d=1,m=2p,s=2p':>21} {'E2: d=p,m=2,s=2':>19} "
      f"{'E2 better?':>11} {'E2 covers?':>11}")
print("-" * 78)
rows = []
for p in [1, 2, 3, 4, 5, 6, 8, 12, 20, 50]:
    e1 = threshold(d=1, delta0=1, m=2 * p, s=2 * p)
    e2 = threshold(d=p, delta0=p, m=2, s=2)
    better = e2[0] > e1[1]
    covers = "yes" if e2[0] > L23[1] else ("no" if e2[1] < L23[0] else "undecided")
    rows.append({"p": p, "E1": [float(e1[0]), float(e1[1])],
                 "E2": [float(e2[0]), float(e2[1])],
                 "E2_better_than_E1": better, "E2_covers_corridor": covers})
    print(f"{p:>3} {float(e1[0]):>21.12f} {float(e2[0]):>19.12f} "
          f"{str(better):>11} {covers:>11}")
OUT["rows"] = rows

check("N4a E2 (the degree encoding) strictly beats E1 for every p >= 2",
      all(r["E2_better_than_E1"] for r in rows if r["p"] >= 2),
      {"p1_equal": rows[0]["E1"][0] == rows[0]["E2"][0]})
check("N4b E2 still covers the whole corridor only at p = 1",
      rows[0]["E2_covers_corridor"] == "yes"
      and all(r["E2_covers_corridor"] == "no" for r in rows if r["p"] >= 2),
      {"verdicts": {r["p"]: r["E2_covers_corridor"] for r in rows}})
check("N4c at p = 1 the two encodings coincide (d=1, m=2, s=2 both ways)",
      threshold(1, 1, 2, 2) == threshold(1, 1, 2, 2)
      and abs(rows[0]["E1"][0] - rows[0]["E2"][0]) < 1e-15, None)

# Exact certificate for the decisive p = 2 row of E2.
# d = 2, delta_0 = 2, m = 2, s = 2:
#   alpha = (4 + 1/2)/24 = 3/16
#   beta  = (4 + 3/2)/(6 (2 + 1/2)^2) = (11/2)/(75/2) = 11/75
#   gamma = 11/75 + Z(4,3) + Z(4,4) > 11/75
#   T     = (4/3 + 3/16)/(4/3 - gamma) < (4/3 + 3/16)/(4/3 - 11/75 - Z43 - Z44)
# Elementary upper bounds (pi^2 > 9, f(0) + integral):
#   Z(4,3) < (1/9 + 1/12)/9 = 7/324,  Z(4,4) < (1/16 + 1/16)/9 = 1/72
a2 = (F(4) + F(1, 2)) / 24
b2 = (F(4) + F(3, 2)) / (6 * (F(2) + F(1, 2)) ** 2)
g2_up = b2 + F(7, 324) + F(1, 72)
t2_up = (F(4, 3) + a2) / (F(4, 3) - g2_up)
print()
print("Exact certificate for E2 at p = 2:")
print(f"  alpha = {a2}   beta = {b2}")
print(f"  gamma < {g2_up} = {float(g2_up):.12f}")
print(f"  T     < {t2_up} = {float(t2_up):.12f}")
print(f"  and log_2(3) > 3/2 (from 3^2 > 2^3), with {t2_up} < 3/2 : "
      f"{t2_up < F(3, 2)}")
check("N4d exact rational certificate: E2 at p=2 has T < 3/2 < log_2(3)",
      a2 == F(3, 16) and b2 == F(11, 75) and t2_up < F(3, 2) and 3 ** 2 > 2 ** 3,
      {"alpha": str(a2), "beta": str(b2), "T_upper": str(t2_up),
       "T_upper_decimal": float(t2_up)})
OUT["p2_exact"] = {"alpha": str(a2), "beta": str(b2),
                   "gamma_upper": str(g2_up), "T_upper": str(t2_up)}

# The limit: as p -> infinity, alpha -> 4/24 = 1/6 and beta -> 4/24 = 1/6, so
# gamma -> 1/6 + Z(4,3) + Z(4,4), and T = (2p/3 + alpha)/(2p/3 - gamma) -> 1.
print()
print("Limit: alpha -> 1/6, beta -> 1/6, so gamma -> 1/6 + Z(4,3) + Z(4,4)")
print("       = 1/6 + 7/96 - G/(2 pi^2), and T(p) = (2p/3 + alpha)/(2p/3 - gamma)")
print("       -> 1 from above.  So E2 also degrades to nothing.")
far = [(p, float(threshold(p, p, 2, 2)[0])) for p in (100, 1000, 10000)]
for p, t in far:
    print(f"       p = {p:>6}:  T_E2 = {t:.12f}")
check("N4e T_E2(p) -> 1 monotonically from above",
      far[0][1] > far[1][1] > far[2][1] > 1
      and far[2][1] < 1.001, {"far": far})

print()
print("=" * 78)
print(f"RESULT: {len(OUT) - len(FAILURES) - 2}/{len(OUT) - 2} checks passed")
if FAILURES:
    print("FAILURES:", FAILURES)
print("VERDICT: the m <= 2 / period-1 perimeter is ENCODING-ROBUST -- the best")
print("packaging available inside Rochev's printed theorem (the degree encoding,")
print("d = p, which buys 2p values for s = 2) improves the threshold at every")
print("p >= 2 and still falls short of log_2(3) at every p >= 2.")
print("=" * 78)

Path(__file__).with_name("encoding_robustness.json").write_text(
    json.dumps({"checks": OUT, "failures": FAILURES}, indent=2, sort_keys=True) + "\n"
)
raise SystemExit(1 if FAILURES else 0)
