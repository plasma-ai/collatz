#!/usr/bin/env python3
"""Verdict-bearing aggregate for the census-horizon findings (A)-(D).

Filed rows are CITED, never re-proved:
  L341(i)   PIN            2^(E+1) > 3^g for every returned down-window.
  L341(ii)  WORD RIGIDITY  per word, exits in B_j are <= 2^max(j-E,0) + 1.
  L341(iii) THEOREM T3     N_j(g,E) <= C(E-1,g-1) (2^max(j-E,0) + 1).
  L341(iv)  E-CONFINEMENT  cheap (excess < 2) => E in {floor(g log2 3),+1,+2}.
  L341(v)   Chernoff       N_j(g,cheap) <= 2^(2.768+j-0.07839g)
                                         + 2^(4.768+1.50658g),  g >= 8.
  L341(vi)  class edge     Theta_eps(j) -> j/1.50658;
                           G_eps(j) ~ 12.76(2+eps) log2 j.
  L341 errata              capacity crossing ~0.6642 j, entropy 1.50563.
  L535 D3 weld             excess >= 2 forces an interior dip, so
                           NON-DIPPING => CHEAP.

D3 + (iv) is what licenses summing only three E values, so every bound here is
the TIGHTEST honest form and each negative verdict is a fortiori.

Stdlib only.  Exit 0 iff every check passes.  The fourteen per-level (A)
self-validation checks decide with floating-point comparisons; every other
check is exact integers / Fractions.
"""
from fractions import Fraction
from math import comb

FAILS = []


def check(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + (f"  [{detail}]" if detail else ""))
    if not cond:
        FAILS.append(name)


def E0(g):
    """exact floor(g log2 3)."""
    return (3**g).bit_length() - 1


def B(g, j):
    """L341(iii) summed over the three cheap E values (L341(iv) + L535 D3)."""
    tot, e0 = 0, E0(g)
    for E in (e0, e0 + 1, e0 + 2):
        tot += comb(E - 1, g - 1) * ((1 << max(j - E, 0)) + 1)
    return tot


def fin(g, j, p):
    return 1 <= g < j and B(g, j) * j**p <= (1 << j)


def g_min(j):
    """interior minimizer of B(.,j): E0(g) ~ j  <=>  g ~ j / log2 3."""
    return max(2, (j * 100000) // 158496)


def edges(j, p):
    """maximal g-interval on which the census finances the j^-p shape."""
    mid = g_min(j)
    if not fin(mid, j, p):
        return None, None
    lo, hi = 1, mid
    while lo < hi:
        m = (lo + hi) // 2
        if fin(m, j, p):
            hi = m
        else:
            lo = m + 1
    low = lo
    lo, hi = mid, j - 1
    while lo < hi:
        m = (lo + hi + 1) // 2
        if fin(m, j, p):
            lo = m
        else:
            hi = m - 1
    return low, lo


def capacity(j):
    """least g with B(g,j) > 2^j -- the census goes worse than trivial."""
    lo, hi = g_min(j), j - 1
    if not B(hi, j) > (1 << j):
        return None
    while lo < hi:
        m = (lo + hi) // 2
        if B(m, j) > (1 << j):
            hi = m
        else:
            lo = m + 1
    return lo


def theta_eps(j):
    """ceil(j / 1.50658), the class's lower gap threshold (L341(vi))."""
    return -((-j * 100000) // 150658)


def T_upper(c_num, c_den, G, terms=4000):
    """tail estimate for sum_{g>=G} g 2^(-c g), c = c_num/c_den: a
    4000-term floor-exponent sum plus a four-term pad, with no derived
    remainder bound -- a computational estimate, not a certified upper
    bound."""
    tot = Fraction(0)
    for k in range(terms):
        g = G + k
        tot += Fraction(g, 1 << ((c_num * g) // c_den))
    g = G + terms
    return tot + Fraction(g * 4, 1 << ((c_num * g) // c_den))


JS = (500, 1000, 2000, 5000, 10000, 20000, 40000)

print("== (A) the census's financing horizon vs the class's own threshold")
for j in JS:
    th = theta_eps(j)
    lo3, hi3 = edges(j, 3)
    lo4, hi4 = edges(j, 4)
    cap = capacity(j)
    l2j = j.bit_length() - 1
    check(f"j={j}: j^-3 horizon does NOT reach Theta_eps "
          f"(leg (i) finances nothing on the class)",
          hi3 is None or hi3 < th,
          f"hi3={hi3} vs Theta={th}"
          + (f" (gap {hi3-th})" if hi3 is not None else " (nothing financed)"))
    check(f"j={j}: j^-4 horizon does NOT reach Theta_eps "
          f"(LOW's count is uncarried too)",
          hi4 is None or hi4 < th,
          f"hi4={hi4} vs Theta={th}"
          + (f" (gap {hi4-th})" if hi4 is not None else " (nothing financed)"))
    # self-validation against two independently filed facts
    check(f"j={j}: low edge reproduces L341(vi)'s G_eps, as 38.3 floor(log2 j)",
          lo3 is not None and abs(lo3 - 38.3 * l2j) <= 0.25 * 38.3 * l2j,
          f"low={lo3} vs 38.3*floor(log2 j)={38.3*l2j:.0f}")
    check(f"j={j}: capacity/j reproduces L341's errata crossing ~0.6642",
          cap is not None and 0.6640 <= cap / j <= 0.6690,
          f"cap/j={cap/j:.5f}" if cap is not None else "cap=None (nothing financed)")

print()
print("== (B) the bound is strictly increasing in g on the class")
for j in (1000, 5000, 20000):
    th = theta_eps(j)
    b0, b1, b2 = B(th, j), B(th + 1, j), B(th + 2, j)
    check(f"j={j}: B(Theta+1) > B(Theta) and B(Theta+2) > B(Theta+1)",
          b1 > b0 and b2 > b1,
          f"ratios {float(Fraction(b1,b0)):.4f}, {float(Fraction(b2,b1)):.4f}")
    check(f"j={j}: growth persists far above the threshold (B(2Theta) > B(Theta))",
          B(2 * th, j) > b0,
          f"log2 ratio ~ {B(2*th,j).bit_length()-b0.bit_length()}")

print()
print("== (C) L341(v)'s own decay exponent closes the class with room to spare")
for j in (1000, 5000, 20000, 100000):
    th = theta_eps(j)
    T = T_upper(7839, 100000, th + 1)   # c = 0.07839, L341(v)'s filed exponent
    # (log2 3 - 1.50658 = 0.07838..., strictly below 0.07839: not an equality)
    check(f"j={j}: T(c,j) * j^3 <= 1 with c=0.07839", T * j**3 <= 1,
          f"T ~ 2^{T.numerator.bit_length()-T.denominator.bit_length()}")

print()
print("== (D) word rigidity is already saturated on the whole class")
for j in (100, 1000, 10000, 100000):
    th = theta_eps(j)
    e = E0(th)
    check(f"j={j}: E0(Theta_eps) >= j, so the exit cap is exactly 2",
          e >= j and (1 << max(j - e, 0)) + 1 == 2, f"E0={e}, E0-j={e-j}")
check("the saturation margin proxy 1.58496/1.50658 (for log2 3 / 1.50658) > 1",
      Fraction(158496, 100000) / Fraction(150658, 100000) > 1,
      f"{Fraction(158496,100000)/Fraction(150658,100000)} = "
      f"{float(Fraction(158496,100000)/Fraction(150658,100000)):.6f}")

print()
print("== red controls (each must be REJECTED, i.e. the negation must fail)")
j = 10000
th = theta_eps(j)
_, hi3 = edges(j, 3)
check("RED: 'the j^-3 horizon reaches Theta_eps' is false",
      not (hi3 is not None and hi3 >= th), f"hi3={hi3}, Theta={th}")
check("RED: 'B is nonincreasing at the threshold' is false",
      not (B(th + 1, j) <= B(th, j)))
check("RED: c=0 (no decay) does NOT close the sum",
      not (T_upper(0, 1, th + 1) * j**3 <= 1),
      "sum_g g diverges, so the bound must exceed 1")

print()
print(f"CENSUS_HORIZON {'PASS' if not FAILS else 'FAIL'} "
      f"checks={4*len(JS)+2*3+4+5+3} fails={len(FAILS)}")
raise SystemExit(1 if FAILS else 0)
